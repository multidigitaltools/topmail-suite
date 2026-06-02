# TopMail Suite — Installation Guide

TopMail Suite is **self-hosted Linux server software** delivered as a Docker bundle. There is no
desktop `.exe`; you run it on a server and use it from any browser.

## Requirements

- Linux **x86_64** with **Docker Engine 24+** and **Compose v2** (the installer adds Docker if missing)
- **4 GB RAM** minimum (8 GB recommended), 2 vCPU, 20 GB disk
- Ports **80/443** open
- A **domain** with its A-record pointed at the server (for automatic HTTPS)
- A **license key** — a free 14-day trial key or a full lifetime key

## 1. One-line install (recommended)

```bash
curl -fsSL https://raw.githubusercontent.com/multidigitaltools/topmail-suite/main/install.sh | sudo bash
```

The installer:
1. Installs Docker + Compose if they're missing.
2. Downloads the bundle from the GitHub release.
3. Asks for your **domain**, **admin/ACME email**, and **license key**.
4. Generates all database/app secrets locally (nothing is sent anywhere).
5. Builds the license gate, pulls the app images, and starts the stack.

## 2. Manual install (from the release tarball)

```bash
# download + unpack
curl -fsSLO https://github.com/multidigitaltools/topmail-suite/releases/download/v1.0.0/topmail-suite-selfhosted-1.0.0.tar.gz
tar -xzf topmail-suite-selfhosted-1.0.0.tar.gz
cd topmail-suite-selfhosted-1.0.0

# configure
cp .env.example .env
nano .env          # set APP_DOMAIN, CADDY_ACME_EMAIL, TOPMAIL_LICENSE_KEY, and secrets

# start
docker compose build license-gate
docker compose pull
docker compose up -d
```

## 3. Verify

```bash
docker compose ps                     # all services Up/healthy
docker compose logs -f license-gate   # should print: license VALID — expires=...
```

Open `https://<your-domain>` and create your admin account.

## Updating

```bash
cd /opt/topmail
docker compose pull && docker compose up -d
```

## Uninstall

```bash
cd /opt/topmail
docker compose down -v   # -v also removes data volumes
```

See also: **[EASY_RUN.md](EASY_RUN.md)** (the absolute minimum commands) and **[TRIAL.md](TRIAL.md)**.
