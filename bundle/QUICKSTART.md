# TopMail Suite — Quick Start (Self-Hosted)

Get a production TopMail Suite running in ~5 minutes on any Linux server with Docker.

## 1. One-line install

```bash
curl -fsSL https://multidigitaltools.com/downloads/topmail-suite/install.sh | sudo bash
```

The installer asks for three things:

| Prompt | Example |
|---|---|
| **Domain** | `mail.yourcompany.com` (point its A record at this server first) |
| **Admin / ACME email** | `you@yourcompany.com` |
| **License key** | your 14-day trial key, or your full lifetime key |

It generates all secrets, builds the license gate, pulls the images, and starts the stack.

## 2. Get a license key

- **Free 14-day trial** — enter your email at
  **https://multidigitaltools.com/get/topmail-suite** and the key is sent to your inbox.
- **Full / lifetime** — buy at
  **https://multidigitaltools.com/products/topmail-suite** ($149.99, lifetime + 1 year of updates).

Paste the key when the installer asks, or set `TOPMAIL_LICENSE_KEY=` in `.env`.

## 3. How the trial works

The `license-gate` container activates your key against MDT, verifies the RSA
signature locally, and reports health to the `api` service:

- ✅ Valid key → `api` starts, full stack serves traffic.
- ⏳ 14-day trial → works fully for 14 days; when it expires the gate flips to
  unhealthy and the stack stops serving. Your data is untouched.
- ♻️ Enter a full key in `.env` and `docker compose up -d` to convert — no reinstall.

Upgrading a trial to full is just swapping the key; nothing is wiped.

## 4. Everyday commands

```bash
cd /opt/topmail
docker compose ps                      # status
docker compose logs -f license-gate    # license state
docker compose logs -f api             # app logs
docker compose pull && docker compose up -d   # update to the latest images
```

## 5. Requirements

- Linux x86_64 with Docker Engine 24+ and Compose v2
- 4 GB RAM minimum (8 GB recommended), 2 vCPU, 20 GB disk
- Ports 80/443 open, a domain pointing at the server

Full operations guide: **https://multidigitaltools.com/docs/topmail-suite/**
