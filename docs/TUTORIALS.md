# TopMail Suite — Tutorials

Short, task-focused walkthroughs. Screenshots use test data.

## Tutorial 1 — Install and activate your trial

1. Get a trial key at https://multidigitaltools.com/get/topmail-suite (email → 6-digit code → key).
2. On your server:
   ```bash
   curl -fsSL https://raw.githubusercontent.com/multidigitaltools/topmail-suite/main/install.sh | sudo bash
   ```
3. Enter your **domain**, **admin email**, and the **trial key**.
4. Wait for `license VALID` in `docker compose logs -f license-gate`, then open `https://<your-domain>`.

## Tutorial 2 — Create your admin account

![Signup](screenshots/02-signup.png)

On first visit you'll create an account (company, email, password) and complete a short onboarding.

## Tutorial 3 — Add contacts and a list

1. **Audience → Lists → New list** (e.g. "Newsletter Subscribers").

   ![Lists](screenshots/11-lists.png)

2. **Audience → Contacts → Add / Import**, assign them to the list.

   ![Contacts](screenshots/10-contacts.png)

## Tutorial 4 — Connect an SMTP server

![SMTP](screenshots/17-smtp.png)

**Sending → SMTP → Add server** — host, port, username, password, from-address. Send a test to verify.

## Tutorial 5 — Send your first campaign

![New campaign](screenshots/19-campaign-new.png)

1. **Sending → Campaigns → New Campaign**.
2. **Setup** — name it, pick the mailing list and SMTP server.
3. **Content** — design the email; use AI for subject lines and copy.
4. **Review** — run the spam/readability check, then **Send** or **Schedule**.

![Campaigns](screenshots/12-campaigns.png)

## Tutorial 6 — Build an automation

![Automations](screenshots/14-automations.png)

**Automation → Automations → New** — choose a trigger (e.g. "contact joins list"), add actions
(send email, wait, branch), then activate.

## Tutorial 7 — Check deliverability and warm up

![Deliverability](screenshots/18-deliverability.png)

**Deliverability → Deliverability** — run SPF/DKIM/DMARC + RBL checks for your sending domain.
Use **Warmup** to ramp volume on a new IP/domain gradually.

## Tutorial 8 — Upgrade to a lifetime license

When you're ready, buy at https://multidigitaltools.com/products/topmail-suite, then:
```bash
nano /opt/topmail/.env      # TOPMAIL_LICENSE_KEY=<full key>
cd /opt/topmail && docker compose up -d
```
Your data is preserved — the trial simply becomes perpetual.
