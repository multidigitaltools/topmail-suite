# TopMail Suite — User Guide

A tour of the platform. All screenshots use test data.

## Signing in

![Login](screenshots/01-login.png)

Create your admin account on first run, then sign in at `https://<your-domain>/login`. New accounts are
guided through a short onboarding before reaching the dashboard.

## Navigation

The left sidebar is grouped into:

- **Overview** — Dashboard
- **Sending** — Campaigns, Templates, SMTP
- **Audience** — Lists, Contacts, Forms
- **Automation** — Automations, CRM
- **Deliverability** — Bounces, Warmup, Deliverability
- **Developer** — Transactional, AI Tools, MCP Server
- **Account** — Account, Team

## Contacts & Lists (CRM)

![Contacts](screenshots/10-contacts.png)

Import or add contacts, organise them into **Lists**, and build segments. Every contact and list is
scoped to your tenant.

![Lists](screenshots/11-lists.png)

## Campaigns

![Campaigns](screenshots/12-campaigns.png)

Campaigns move through **draft → scheduled → sending → sent**. Create one with the 3-step wizard
(**Setup → Content → Review**):

![New campaign](screenshots/19-campaign-new.png)

1. **Setup** — name, mailing list, and SMTP server.
2. **Content** — design the email (drag-and-drop builder + MJML), with AI subject-line and copy help.
3. **Review** — preview, run a spam/readability check, then send or schedule.

Reusable designs live under **Templates**:

![Templates](screenshots/13-templates.png)

## Automations

![Automations](screenshots/14-automations.png)

Build event-driven workflows (e.g. welcome series, re-engagement) on a visual canvas. Triggers and
actions are processed via Redis Streams.

## Deliverability

![Deliverability](screenshots/18-deliverability.png)

Run **SPF / DKIM / DMARC** checks and RBL lookups for a 0–100 score and A–F grade, and schedule
**IP / domain warm-up** to ramp sending reputation safely.

## SMTP & settings

![SMTP](screenshots/17-smtp.png)

Connect one or more SMTP servers under **Sending → SMTP**; manage account, team and tenant settings
under **Account**.

## Developer & AI

- **Transactional** — send transactional email via API.
- **AI Tools** — copywriting, subject A/B, send-time, spam/readability, segmentation.
- **MCP Server** — a built-in MCP server (13 tools, JSON-RPC 2.0) so AI agents can run your campaigns.

See **[TUTORIALS.md](TUTORIALS.md)** for step-by-step walkthroughs.
