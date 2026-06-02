<div align="center">

# TopMail Suite

### AI-native email marketing · CRM · automation · deliverability — self-hosted on your own server

[![Version](https://img.shields.io/badge/version-1.0.0-7c3aed)](https://github.com/multidigitaltools/topmail-suite/releases)
[![License](https://img.shields.io/badge/license-Commercial%20%2B%2014--day%20trial-3A0CA3)](LICENSE.txt)
[![Install](https://img.shields.io/badge/install-one--line%20Docker-4361EE)](#-quick-install)
[![Platform](https://img.shields.io/badge/platform-Linux%20x86__64-555)](#requirements)

**[🆓 Start a free 14-day trial](https://multidigitaltools.com/get/topmail-suite)** ·
**[💳 Buy lifetime ($149.99)](https://multidigitaltools.com/products/topmail-suite)** ·
**[📥 Download bundle](https://github.com/multidigitaltools/topmail-suite/releases/latest)** ·
**[📖 Docs](docs/)**

</div>

---

TopMail Suite fuses **campaign sending, a built-in CRM, and event-driven automation** into one
multi-tenant, self-hostable stack. A plugin-first core (web, API, AI and worker services) keeps the
engine lean while letting you extend everything through an OpenAPI-driven SDK. Built for agencies and
SaaS resellers — multi-tenancy, deliverability tooling, and AI copy/segmentation out of the box.

## ✨ Features

- **AI-native** — copywriting, subject-line A/B, send-time optimisation, spam/readability scoring and
  segmentation via a dedicated AI service (OpenAI / Anthropic / Ollama) with a full offline heuristic fallback.
- **Built-in CRM** — contacts, lists, segmentation, custom fields.
- **Campaigns** — drag-and-drop email builder (GrapesJS + MJML), A/B testing, scheduling.
- **Automation** — visual, event-driven workflows powered by Redis Streams.
- **Deliverability** — native SPF / DKIM / DMARC checks + 5 RBLs, 0-100 score and A–F grade; automated
  IP & domain warm-up.
- **Multi-tenant & white-label** — `tenant_id` on every table; agency/reseller-ready from day one.
- **AI-agent controllable** — built-in MCP server (13 tools, JSON-RPC 2.0) so AI agents can run campaigns.
- **Self-hosted** — one-line Docker install; your data never leaves your server.

## 📸 Screenshots

| Campaigns | Campaign builder | Contacts (CRM) |
|---|---|---|
| ![Campaigns](docs/screenshots/12-campaigns.png) | ![New campaign](docs/screenshots/19-campaign-new.png) | ![Contacts](docs/screenshots/10-contacts.png) |

| Automations | Lists | Deliverability |
|---|---|---|
| ![Automations](docs/screenshots/14-automations.png) | ![Lists](docs/screenshots/11-lists.png) | ![Deliverability](docs/screenshots/18-deliverability.png) |

> Screenshots use test data only.

## 🚀 Quick install

On any Linux x86_64 server with Docker (the installer adds Docker if missing):

```bash
curl -fsSL https://raw.githubusercontent.com/multidigitaltools/topmail-suite/main/install.sh | sudo bash
```

The installer asks for three things — your **domain**, an **admin/ACME email**, and your **license key**
(14-day trial or full) — then generates all secrets, builds the license gate, pulls the app images and
starts the stack. Full walkthrough: **[docs/INSTALL.md](docs/INSTALL.md)** and **[docs/EASY_RUN.md](docs/EASY_RUN.md)**.

## 🔑 Trial vs full license

| | **Free trial** | **Full (default purchase)** |
|---|---|---|
| Duration | **14 days**, full functionality | **Lifetime** (perpetual) |
| Updates | during the trial | **1 year** of new releases, then keep running forever |
| Activation | 1 server (hardware-bound) | 1 server (hardware-bound) |
| Get it | [Enter email → key by email](https://multidigitaltools.com/get/topmail-suite) | [$149.99 one-time](https://multidigitaltools.com/products/topmail-suite) |

Anyone can test for 14 days: enter your email, receive a license key by email, paste it into the installer.
When the trial ends the stack stops serving — your data is preserved. **Upgrading to full is just swapping
the key** in `.env` and `docker compose up -d` — no reinstall, no data loss.

How it works: the bundled **`license-gate`** activates your key against MultiDigitalTools, verifies an
RSA-signed (RS256/JWS) entitlement **offline**, binds it to a one-way hardware fingerprint, and gates the
API's health — so a lapsed trial cleanly stops the stack. No app source or secrets ship in this repo.

## 📦 What's in this repo

```
topmail-suite/
├── install.sh              One-line installer (Docker + secrets + start)
├── LICENSE.txt             Trial (14-day) + full (lifetime + 1yr updates) terms
├── bundle/                 The self-host bundle (also shipped as the release tarball)
│   ├── docker-compose.yml  Full stack: api, workers, ai, web, postgres, clickhouse,
│   │                       redis, minio, caddy, license-gate
│   ├── .env.example        Configuration template
│   ├── caddy/Caddyfile     TLS reverse proxy (auto-HTTPS via Let's Encrypt)
│   ├── license/gate.py     License enforcement (activate + verify RSA entitlement)
│   └── QUICKSTART.md
└── docs/                   Install guide, user guide, trial guide, tutorials
```

App images are pulled from the TopMail registry — **no application source ships here**.

## Requirements

- Linux x86_64, Docker Engine 24+ and Compose v2
- 4 GB RAM minimum (8 GB recommended), 2 vCPU, 20 GB disk
- Ports 80/443 open, a domain pointed at the server

## 📖 Documentation

- [Install guide](docs/INSTALL.md) · [Easy-run (minimum commands)](docs/EASY_RUN.md)
- [User guide](docs/USER_GUIDE.md) · [Trial activation](docs/TRIAL.md) · [Tutorials](docs/TUTORIALS.md)
- [Changelog](docs/CHANGELOG.md)

## Support

- 🛒 Product page: https://multidigitaltools.com/products/topmail-suite
- 🆓 Free trial: https://multidigitaltools.com/get/topmail-suite
- ✉️ support@multidigitaltools.com

---

© 2026 MultiDigitalTools.com — TopMail Suite. Commercial software; see [LICENSE.txt](LICENSE.txt).
