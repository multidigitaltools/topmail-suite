# TopMail Suite — Self-Hosted Bundle 1.0.0

AI-native email marketing, CRM, deliverability and automation — running entirely
on your own server.

```
curl -fsSL https://raw.githubusercontent.com/multidigitaltools/topmail-suite/main/install.sh | sudo bash
```

## What's in this bundle

```
topmail-suite-selfhosted-1.0.0/
├── install.sh            One-line installer (Docker + secrets + start)
├── docker-compose.yml    Full stack: api, workers, ai, web, postgres,
│                         clickhouse, redis, minio, caddy, license-gate
├── .env.example          Configuration template (copy to .env)
├── caddy/Caddyfile       TLS reverse proxy (auto HTTPS via Let's Encrypt)
├── license/
│   ├── gate.py           License enforcement (activate + verify RSA entitlement)
│   └── Dockerfile        License-gate image
├── QUICKSTART.md         5-minute setup guide
├── LICENSE.txt           Trial (14-day) + full (lifetime + 1yr updates) terms
└── README.md            This file
```

App images are pulled from the TopMail registry — **no application source ships
in this bundle**. The `license-gate` enforces your trial or full license.

## Trial vs full

| | Trial | Full |
|---|---|---|
| Duration | 14 days | Lifetime (perpetual) |
| Updates | during trial | 1 year of new releases |
| Get it | https://multidigitaltools.com/get/topmail-suite | https://multidigitaltools.com/products/topmail-suite |

Switching from trial to full = paste the full key into `.env`, then
`docker compose up -d`. No reinstall, no data loss.

Bundle + installer are distributed via **GitHub Releases**:
**https://github.com/multidigitaltools/topmail-suite/releases**

See **QUICKSTART.md** for full instructions, or the online docs at
**https://multidigitaltools.com/docs/topmail-suite/**.
