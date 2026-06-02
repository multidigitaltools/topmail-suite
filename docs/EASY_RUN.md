# TopMail Suite — Easy Run (Minimum Commands)

The shortest path from a bare Linux server to a running TopMail Suite.

## The one command

```bash
curl -fsSL https://raw.githubusercontent.com/multidigitaltools/topmail-suite/main/install.sh | sudo bash
```

Answer three prompts:

| Prompt | Example |
|---|---|
| Domain | `mail.yourcompany.com` |
| Admin / ACME email | `you@yourcompany.com` |
| License key | your 14-day trial key (or full key) |

That's it — the installer does everything else and prints your app URL when it's up.

## The only commands you need afterwards

```bash
cd /opt/topmail

docker compose ps                      # is everything running?
docker compose logs -f license-gate    # license status (VALID / expired)
docker compose logs -f api             # app logs
docker compose pull && docker compose up -d   # update to latest
docker compose restart                 # restart everything
docker compose down                    # stop (keeps data)
```

## Get a trial key first

1. Go to **https://multidigitaltools.com/get/topmail-suite**
2. Enter your email → you receive a **6-digit code**.
3. Enter the code → your **14-day license key** is shown and emailed to you.
4. Paste that key when the installer asks.

When the 14 days end, the stack stops serving and your data is preserved. Paste a full key into
`/opt/topmail/.env` and run `docker compose up -d` to convert to lifetime — no reinstall.
