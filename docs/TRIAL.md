# TopMail Suite — 14-Day Free Trial & License Activation

## How the trial works

- **Anyone can test for 14 days, free, with full functionality.**
- You request a trial **by email** — a license key is emailed to you.
- The trial runs on **one server** (hardware-bound, one activation).
- When the 14 days elapse, the stack stops serving. **Your data and configuration are preserved** —
  enter a full key to reactivate instantly.

## Get a trial key

1. Visit **https://multidigitaltools.com/get/topmail-suite**

   ![Signup](screenshots/02-signup.png)

2. Enter your email and click **Send code**. You receive a **6-digit verification code** by email.
3. Enter the code. Your **14-day license key** appears on screen and is emailed to you, e.g.
   `XXXX-XXXX-XXXX-XXXX`.
4. Use that key during install (or paste it into `.env` as `TOPMAIL_LICENSE_KEY`).

## How activation is enforced (RSA license gate)

The bundle includes a **license-gate** container that the API depends on:

1. Computes a one-way **hardware fingerprint** (SHA-256) of the server — no hardware identifiers leave the box.
2. **Activates** your key against MultiDigitalTools → receives an **RSA-signed (RS256/JWS) entitlement**.
3. **Verifies the signature offline** using the product's public key and enforces the expiry.
4. Serves `/healthz`: **200** while valid, **503** once the trial lapses → the API stops being healthy
   and the stack cleanly stops serving.
5. Honors a **7-day offline grace** period if the server temporarily can't reach the license server.

Check status any time:

```bash
docker compose logs -f license-gate
# license VALID — key=XXXX-XXXX-XXXX-XXXX expires=2026-06-16 12:00 UTC
```

## Upgrade trial → full (lifetime + 1 year of updates)

Buy at **https://multidigitaltools.com/products/topmail-suite** ($149.99, one-time). Then:

```bash
nano /opt/topmail/.env      # set TOPMAIL_LICENSE_KEY=<your full key>
cd /opt/topmail && docker compose up -d
```

No reinstall, no data loss. A full key is **perpetual** (runs forever) and includes **1 year of version
updates**; after a year the software keeps working — renewing updates is optional.
