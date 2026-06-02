#!/usr/bin/env python3
"""
TopMail Suite — License Gate
============================

Enforces the MDT-issued license (trial or full) for a self-hosted TopMail
Suite deployment. Runs as its own container that the `api` service depends on:

    api:
      depends_on:
        license-gate:
          condition: service_healthy

The gate:
  1. Computes a stable hardware fingerprint (SHA-256, 64 hex).
  2. Fetches the product's RSA public keys from MDT and caches them.
  3. Activates the license key against MDT (idempotent) -> signed JWS entitlement.
  4. Verifies the JWS signature locally (RS256) and enforces is_active + expires_at.
  5. Serves /healthz: 200 while the license is valid, 503 once it lapses.
  6. Re-validates on an interval; honours an offline grace period.

A 14-day trial key simply has expires_at = issued_at + 14 days, so when the
trial ends the gate flips to 503, `api` stops being healthy, and the stack
refuses to keep serving — no separate trial logic needed here.

Pure stdlib + `cryptography`. No app source, no secrets baked in.
"""

import base64
import hashlib
import http.server
import json
import os
import socket
import sys
import threading
import time
import urllib.error
import urllib.request
from pathlib import Path

from cryptography.hazmat.primitives import hashes
from cryptography.hazmat.primitives.asymmetric import padding
from cryptography.hazmat.primitives.serialization import load_pem_public_key

# ── Config (all overridable via env) ─────────────────────────────────────────
API_BASE      = os.environ.get("LICENSE_API_BASE", "https://multidigitaltools.com/api/license").rstrip("/")
PRODUCT_SLUG  = os.environ.get("LICENSE_PRODUCT_SLUG", "topmail-suite")
LICENSE_KEY   = os.environ.get("TOPMAIL_LICENSE_KEY", "").strip()
APP_VERSION   = os.environ.get("APP_VERSION", "1.0.0")
STATE_DIR     = Path(os.environ.get("LICENSE_STATE_DIR", "/var/lib/topmail-license"))
HEALTH_PORT   = int(os.environ.get("LICENSE_HEALTH_PORT", "8787"))
RECHECK_HOURS = float(os.environ.get("LICENSE_RECHECK_HOURS", "12"))
GRACE_DAYS    = float(os.environ.get("LICENSE_OFFLINE_GRACE_DAYS", "7"))
HW_OVERRIDE   = os.environ.get("LICENSE_HW_OVERRIDE", "").strip()  # advanced: pin the fingerprint
HTTP_TIMEOUT  = 15
# A descriptive UA is required — the edge WAF blocks the default "Python-urllib".
USER_AGENT    = f"TopMail-License-Gate/{APP_VERSION}"

STATE_DIR.mkdir(parents=True, exist_ok=True)
KEYS_CACHE  = STATE_DIR / "public_keys.json"
TOKEN_CACHE = STATE_DIR / "entitlement.jws"

# Shared state read by the health server. {"valid": bool, "reason": str, "expires_at": str}
_state = {"valid": False, "reason": "starting", "expires_at": None}
_lock = threading.Lock()


def log(msg: str) -> None:
    print(f"[license-gate] {msg}", flush=True)


def b64url_decode(s: str) -> bytes:
    s += "=" * ((4 - len(s) % 4) % 4)
    return base64.urlsafe_b64decode(s.encode())


def hardware_hash() -> str:
    """sha256_hex(cpu + ':' + machine_id + ':' + primary_mac) — 64 lowercase hex."""
    if HW_OVERRIDE:
        return HW_OVERRIDE
    try:
        machine_id = Path("/etc/machine-id").read_text().strip()
    except Exception:
        machine_id = socket.gethostname()
    cpu = ""
    try:
        for line in Path("/proc/cpuinfo").read_text().splitlines():
            if line.lower().startswith("model name"):
                cpu = line.split(":", 1)[1].strip()
                break
    except Exception:
        pass
    mac = ""
    try:
        for nic in sorted(Path("/sys/class/net").iterdir()):
            if nic.name == "lo":
                continue
            addr = (nic / "address").read_text().strip()
            if addr and addr != "00:00:00:00:00:00":
                mac = addr
                break
    except Exception:
        pass
    return hashlib.sha256(f"{cpu}:{machine_id}:{mac}".encode()).hexdigest()


def http_json(method: str, url: str, body: dict | None = None) -> tuple[int, dict]:
    data = json.dumps(body).encode() if body is not None else None
    req = urllib.request.Request(url, data=data, method=method)
    req.add_header("Content-Type", "application/json")
    req.add_header("Accept", "application/json")
    req.add_header("User-Agent", USER_AGENT)
    try:
        with urllib.request.urlopen(req, timeout=HTTP_TIMEOUT) as r:
            return r.status, json.loads(r.read().decode() or "{}")
    except urllib.error.HTTPError as e:
        try:
            return e.code, json.loads(e.read().decode() or "{}")
        except Exception:
            return e.code, {}


def fetch_public_keys() -> dict:
    """Return {kid(str): pem(str)}. Uses the singular /public-key/{slug} endpoint,
    which returns the key that actually signs entitlement tokens. Cache to disk;
    fall back to cache on network failure."""
    try:
        status, payload = http_json("GET", f"{API_BASE}/public-key/{PRODUCT_SLUG}")
        if status == 200 and payload.get("success"):
            data = payload.get("data") or {}
            pem = data.get("public_key") if isinstance(data, dict) else (data if isinstance(data, str) else None)
            if pem:
                keys = {str(data.get("kid", "0")) if isinstance(data, dict) else "0": pem}
                KEYS_CACHE.write_text(json.dumps(keys))
                return keys
    except Exception as e:
        log(f"public-key fetch failed: {e}")
    if KEYS_CACHE.exists():
        log("using cached public keys")
        return json.loads(KEYS_CACHE.read_text())
    return {}


def verify_jws(token: str, keys: dict) -> dict | None:
    """Verify an RS256 JWS. The token header may omit `kid` (single active key),
    so try the named key first, then fall back to every known key."""
    parts = token.split(".")
    if len(parts) != 3:
        return None
    try:
        header = json.loads(b64url_decode(parts[0]))
    except Exception as e:
        log(f"bad JWS header: {e}")
        return None
    kid = str(header.get("kid", "")) if header.get("kid") is not None else ""
    candidates = [keys[kid]] if kid and kid in keys else list(keys.values())
    if not candidates:
        log("no public keys available to verify token")
        return None
    signing_input = f"{parts[0]}.{parts[1]}".encode()
    try:
        sig = b64url_decode(parts[2])
    except Exception:
        return None
    for pem in candidates:
        try:
            load_pem_public_key(pem.encode()).verify(
                sig, signing_input, padding.PKCS1v15(), hashes.SHA256())  # raises on bad sig
            return json.loads(b64url_decode(parts[1]))
        except Exception:
            continue
    log("JWS signature did not verify against any known key")
    return None


def activate(hw: str) -> str | None:
    """POST /activate (idempotent). Returns the signed JWS token, or None."""
    status, payload = http_json("POST", f"{API_BASE}/activate", {
        "license_key": LICENSE_KEY,
        "hardware_hash": hw,
        "platform": "linux",
        "hostname": socket.gethostname(),
        "app_version": APP_VERSION,
    })
    if status in (200, 201) and payload.get("success"):
        # The API returns the signed token under `data.token`.
        return (payload.get("data") or {}).get("token") or payload.get("token")
    log(f"activate -> HTTP {status} {payload.get('error') or payload.get('message') or ''}")
    return None


def claims_ok(claims: dict) -> tuple[bool, str]:
    """A signed token from MDT is itself the proof of activeness. Enforce expiry
    via `exp` (epoch, standard JWT) — for a trial this is issued_at + 14 days;
    a perpetual licence has a far-future / refreshed exp, or none at all."""
    if not claims:
        return False, "no_claims"
    if claims.get("is_active") is False:          # explicit revoke, if ever present
        return False, "license_inactive"
    exp = claims.get("exp", claims.get("expires_at"))  # prefer epoch `exp`
    if exp:
        try:
            exp_ts = float(exp)
        except (TypeError, ValueError):
            import datetime
            exp_ts = datetime.datetime.fromisoformat(str(exp).replace("Z", "+00:00")).timestamp()
        if exp_ts <= time.time():
            return False, "license_expired"
    return True, "ok"


def set_state(valid: bool, reason: str, expires_at=None) -> None:
    with _lock:
        _state.update(valid=valid, reason=reason, expires_at=expires_at)


def check_once() -> None:
    if not LICENSE_KEY:
        set_state(False, "no_license_key")
        log("TOPMAIL_LICENSE_KEY is empty — set it in .env (trial or full key).")
        return
    hw = hardware_hash()
    keys = fetch_public_keys()
    token = activate(hw)
    if token is None and TOKEN_CACHE.exists():
        age_days = (time.time() - TOKEN_CACHE.stat().st_mtime) / 86400
        if age_days <= GRACE_DAYS:
            log(f"offline — using cached entitlement (age {age_days:.1f}d, grace {GRACE_DAYS}d)")
            token = TOKEN_CACHE.read_text().strip()
        else:
            set_state(False, "offline_grace_exceeded")
            return
    if not token:
        set_state(False, "activation_failed")
        return
    claims = verify_jws(token, keys)
    ok, reason = claims_ok(claims)
    if ok:
        TOKEN_CACHE.write_text(token)
        raw_exp = claims.get("exp", claims.get("expires_at"))
        exp_str = "never"
        if raw_exp:
            try:
                import datetime
                exp_str = datetime.datetime.fromtimestamp(float(raw_exp), datetime.timezone.utc).strftime("%Y-%m-%d %H:%M UTC")
            except (TypeError, ValueError):
                exp_str = str(raw_exp)
        set_state(True, "ok", exp_str)
        log(f"license VALID — key={claims.get('lic','?')} expires={exp_str}")
    else:
        set_state(False, reason)
        log(f"license INVALID — {reason}")


class HealthHandler(http.server.BaseHTTPRequestHandler):
    def do_GET(self):
        with _lock:
            valid = _state["valid"]
            body = json.dumps(_state).encode()
        self.send_response(200 if valid else 503)
        self.send_header("Content-Type", "application/json")
        self.send_header("Content-Length", str(len(body)))
        self.end_headers()
        self.wfile.write(body)

    def log_message(self, *_):  # silence access logs
        pass


def serve_health():
    http.server.HTTPServer(("0.0.0.0", HEALTH_PORT), HealthHandler).serve_forever()


def main():
    log(f"product={PRODUCT_SLUG} api={API_BASE} recheck={RECHECK_HOURS}h grace={GRACE_DAYS}d")
    threading.Thread(target=serve_health, daemon=True).start()
    once = "--once" in sys.argv
    while True:
        try:
            check_once()
        except Exception as e:
            log(f"check error: {e}")
            set_state(False, "check_error")
        if once:
            with _lock:
                sys.exit(0 if _state["valid"] else 1)
        time.sleep(RECHECK_HOURS * 3600)


if __name__ == "__main__":
    main()
