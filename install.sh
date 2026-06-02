#!/usr/bin/env bash
# ─────────────────────────────────────────────────────────────────────────────
# TopMail Suite — one-line self-hosted installer
#
#   curl -fsSL https://raw.githubusercontent.com/multidigitaltools/topmail-suite/main/install.sh | sudo bash
#
# Or, from inside an unpacked bundle:  sudo ./install.sh
# Bundle + installer are hosted on GitHub Releases (not on the website).
# ─────────────────────────────────────────────────────────────────────────────
set -euo pipefail

BLUE='\033[0;34m'; GREEN='\033[0;32m'; YELL='\033[0;33m'; NC='\033[0m'
say(){ echo -e "${BLUE}→${NC} $*"; }
ok(){ echo -e "${GREEN}✓${NC} $*"; }
warn(){ echo -e "${YELL}!${NC} $*"; }

echo "================================================"
echo "   TopMail Suite — Self-Hosted Installer 1.0.0"
echo "================================================"

[ "$(id -u)" -eq 0 ] || { echo "Run as root:  sudo $0"; exit 1; }

# Bundle is hosted on GitHub Releases (override with TOPMAIL_BUNDLE_URL if mirroring).
BUNDLE_URL="${TOPMAIL_BUNDLE_URL:-https://github.com/multidigitaltools/topmail-suite/releases/download/v1.0.0/topmail-suite-selfhosted-1.0.0.tar.gz}"
INSTALL_DIR="${TOPMAIL_DIR:-/opt/topmail}"

# ── 1. Docker ────────────────────────────────────────────────────────────────
if ! command -v docker >/dev/null 2>&1; then
  say "Installing Docker..."
  curl -fsSL https://get.docker.com | sh
fi
docker compose version >/dev/null 2>&1 || { echo "Docker Compose v2 is required."; exit 1; }
ok "Docker ready"

# ── 2. Fetch the bundle (if we're running the piped one-liner) ───────────────
mkdir -p "$INSTALL_DIR"
if [ ! -f "./docker-compose.yml" ]; then
  say "Downloading TopMail Suite bundle..."
  curl -fsSL "$BUNDLE_URL" | tar -xz -C "$INSTALL_DIR" --strip-components=1
  cd "$INSTALL_DIR"
else
  cp -r ./* "$INSTALL_DIR"/ 2>/dev/null || true
  cd "$INSTALL_DIR"
fi
ok "Installed to $INSTALL_DIR"

# ── 3. Collect settings ──────────────────────────────────────────────────────
if [ ! -f .env ]; then
  cp .env.example .env
  read -rp "Domain (e.g. mail.example.com): " DOMAIN
  read -rp "Admin / ACME email: "            ADMIN_EMAIL
  read -rp "License key (14-day trial or full): " LIC

  gen(){ openssl rand -hex 24; }
  PG_PW=$(gen); CH_PW=$(gen); MINIO_PW=$(gen)
  JWT=$(openssl rand -hex 32); SESS=$(openssl rand -hex 32); ENC=$(openssl rand -hex 32)

  sed -i \
    -e "s|^APP_DOMAIN=.*|APP_DOMAIN=${DOMAIN}|" \
    -e "s|^APP_BASE_URL=.*|APP_BASE_URL=https://${DOMAIN}|" \
    -e "s|^CADDY_ACME_EMAIL=.*|CADDY_ACME_EMAIL=${ADMIN_EMAIL}|" \
    -e "s|^CORS_ALLOWED_ORIGINS=.*|CORS_ALLOWED_ORIGINS=https://${DOMAIN}|" \
    -e "s|^TOPMAIL_LICENSE_KEY=.*|TOPMAIL_LICENSE_KEY=${LIC}|" \
    -e "s|^POSTGRES_PASSWORD=.*|POSTGRES_PASSWORD=${PG_PW}|" \
    -e "s|^DATABASE_URL=.*|DATABASE_URL=postgres://topmail:${PG_PW}@postgres:5432/topmail?sslmode=disable|" \
    -e "s|^CLICKHOUSE_PASSWORD=.*|CLICKHOUSE_PASSWORD=${CH_PW}|" \
    -e "s|^MINIO_ROOT_PASSWORD=.*|MINIO_ROOT_PASSWORD=${MINIO_PW}|" \
    -e "s|^JWT_SECRET=.*|JWT_SECRET=${JWT}|" \
    -e "s|^SESSION_SECRET=.*|SESSION_SECRET=${SESS}|" \
    -e "s|^TOPMAIL_ENC_KEY=.*|TOPMAIL_ENC_KEY=${ENC}|" \
    .env
  ok ".env created with generated secrets"
else
  warn ".env already exists — leaving it untouched"
fi

# ── 4. Build the license gate + pull app images ──────────────────────────────
say "Building license gate..."
docker compose build license-gate
say "Pulling TopMail Suite images..."
docker compose pull postgres clickhouse redis minio caddy api workers ai web || \
  warn "Some images could not be pulled — check IMAGE_REGISTRY in .env"

# ── 5. Start ─────────────────────────────────────────────────────────────────
say "Starting services (the API waits for the license to validate)..."
docker compose up -d

echo ""
echo "================================================"
ok "TopMail Suite is starting."
echo "   App:        https://$(grep '^APP_DOMAIN=' .env | cut -d= -f2)"
echo "   License:    docker compose logs -f license-gate"
echo "   Status:     docker compose ps"
echo "================================================"
echo "If the license is a 14-day trial, the stack stops serving when it expires."
echo "Buy a lifetime license anytime: https://multidigitaltools.com/products/topmail-suite"
