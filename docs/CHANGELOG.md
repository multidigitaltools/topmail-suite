# Changelog

All notable changes to TopMail Suite are documented here.

## [1.0.0] — 2026-06-02

First public self-hosted release.

### Added
- **Campaigns** — 3-step builder (Setup → Content → Review), drag-and-drop email design (GrapesJS + MJML),
  draft/scheduled/sending/sent lifecycle, A/B testing.
- **CRM** — contacts, lists, segmentation, custom fields; multi-tenant (`tenant_id` on every table).
- **Automations** — visual, event-driven workflows powered by Redis Streams.
- **Deliverability** — SPF/DKIM/DMARC + 5 RBL checks (0–100 score, A–F grade); IP/domain warm-up.
- **AI service** — copywriting, subject A/B, send-time, spam/readability, segmentation
  (OpenAI / Anthropic / Ollama) with an offline heuristic fallback.
- **MCP server** — 13 tools over JSON-RPC 2.0 for AI-agent control.
- **Transactional API** and a generated TypeScript client SDK (OpenAPI 3.1 source of truth).
- **Self-host bundle** — one-line Docker installer, Caddy auto-HTTPS, Postgres / ClickHouse / Redis / MinIO.
- **Licensing** — RSA (RS256/JWS) license gate with hardware-bound activation, offline verification,
  7-day offline grace; **14-day free trial** (email → key) and **perpetual full** license (lifetime + 1yr updates).

### Security
- No application source or secrets ship in the public bundle.
- Per-server secrets are generated locally at install time.
- RBAC / tenant-isolation audit passed; webhook signatures verified; sessions revoked on password reset.

[1.0.0]: https://github.com/multidigitaltools/topmail-suite/releases/tag/v1.0.0
