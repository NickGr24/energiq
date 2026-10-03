#!/bin/bash
# ENERGIQ Server Setup Script
# Run this on the VPS as root: bash server-setup.sh
# Before running: 1) export DB_PASSWORD=... (must match .env)
#                 2) Ensure DNS is pointing to this server

set -e  # Exit on any error

# === CONFIGURATION ===
APP_NAME="energiq"
APP_DIR="/var/www/energiq"
DB_NAME="energiq_db"
DB_USER="energiq_user"
DB_PASSWORD="${DB_PASSWORD:?export DB_PASSWORD first}"
DOMAIN="energiq.md"

# Colors for output
RED='\033[0;31m'
GREEN='\033[0;32m'
YELLOW='\033[1;33m'
NC='\033[0m' # No Color

echo_step() {
    echo -e "${GREEN}[STEP]${NC} $1"
}

echo_warn() {
    echo -e "${YELLOW}[WARN]${NC} $1"
}

echo_error() {
    echo -e "${RED}[ERROR]${NC} $1"
}

# === CHECK ROOT ===
if [ "$EUID" -ne 0 ]; then
    echo_error "Please run as root"
    exit 1
fi

# === STEP 1: System Update ===
echo_step "Updating system packages..."
apt update && apt upgrade -y

# === STEP 2: Install Required Packages ===
echo_step "Installing required packages..."
apt install -y \
    python3 python3-pip python3-venv python3-dev \
    postgresql postgresql-contrib libpq-dev \
    nginx certbot python3-certbot-nginx \
    git curl ufw

# === STEP 3: Configure Firewall ===
echo_step "Configuring firewall..."
ufw allow OpenSSH
ufw allow 'Nginx Full'
ufw --force enable

# === STEP 4: Setup PostgreSQL ===
echo_step "Setting up PostgreSQL..."
sudo -u postgres psql <<EOF
-- Drop existing if exists (for re-runs)
DROP DATABASE IF EXISTS ${DB_NAME};
DROP USER IF EXISTS ${DB_USER};

-- Create new database and user
CREATE DATABASE ${DB_NAME};
CREATE USER ${DB_USER} WITH PASSWORD '${DB_PASSWORD}';

-- Configure user
ALTER ROLE ${DB_USER} SET client_encoding TO 'utf8';
ALTER ROLE ${DB_USER} SET default_transaction_isolation TO 'read committed';
ALTER ROLE ${DB_USER} SET timezone TO 'Europe/Bucharest';

-- Grant privileges
GRANT ALL PRIVILEGES ON DATABASE ${DB_NAME} TO ${DB_USER};
\c ${DB_NAME}
GRANT ALL ON SCHEMA public TO ${DB_USER};
EOF

# === STEP 5: Create Directory Structure ===
echo_step "Creating directory structure..."
mkdir -p ${APP_DIR}/{logs,staticfiles,media}
mkdir -p /var/www/certbot

# === STEP 6: Setup Python Virtual Environment ===
echo_step "Setting up Python virtual environment..."
cd ${APP_DIR}

if [ ! -d "venv" ]; then
    python3 -m venv venv
fi

source venv/bin/activate
pip install --upgrade pip
pip install -r requirements.txt

# === STEP 7: Django Setup ===
echo_step "Running Django setup..."
python manage.py migrate
python manage.py collectstatic --noinput

# Load data if datadump.json exists
if [ -f "datadump.json" ]; then
    echo_step "Loading data from datadump.json..."
    python manage.py loaddata datadump.json
fi

deactivate

# === STEP 8: Set Permissions ===
echo_step "Setting file permissions..."
chown -R www-data:www-data ${APP_DIR}
chmod -R 755 ${APP_DIR}

# === STEP 9: Install Systemd Services ===
echo_step "Installing systemd services..."
cp ${APP_DIR}/deploy/energiq.socket /etc/systemd/system/
cp ${APP_DIR}/deploy/energiq.service /etc/systemd/system/

systemctl daemon-reload
systemctl start energiq.socket energiq.service
systemctl enable energiq.socket energiq.service

# === STEP 10: Configure Nginx ===
echo_step "Configuring Nginx..."

# Create temporary HTTP-only config for certbot
cat > /etc/nginx/sites-available/energiq-temp <<EOF
server {
    listen 80;
    listen [::]:80;
    server_name ${DOMAIN} www.${DOMAIN};

    location /.well-known/acme-challenge/ {
        root /var/www/certbot;
    }

    location / {
        return 200 'Server is being configured...';
        add_header Content-Type text/plain;
    }
}
EOF

# Enable temporary config
ln -sf /etc/nginx/sites-available/energiq-temp /etc/nginx/sites-enabled/energiq
rm -f /etc/nginx/sites-enabled/default
nginx -t && systemctl restart nginx

# === STEP 11: Get SSL Certificate ===
echo_step "Obtaining SSL certificate..."
echo_warn "Make sure DNS A records point to this server!"
echo "  - ${DOMAIN} -> $(curl -s ifconfig.me)"
echo "  - www.${DOMAIN} -> $(curl -s ifconfig.me)"
read -p "Press Enter when DNS is configured, or Ctrl+C to skip SSL..."

certbot --nginx -d ${DOMAIN} -d www.${DOMAIN} --non-interactive --agree-tos --email admin@${DOMAIN} || {
    echo_warn "Certbot failed. You can run it manually later:"
    echo "  certbot --nginx -d ${DOMAIN} -d www.${DOMAIN}"
}

# === STEP 12: Install Final Nginx Config ===
echo_step "Installing final Nginx configuration..."
cp ${APP_DIR}/deploy/nginx-energiq.conf /etc/nginx/sites-available/energiq
ln -sf /etc/nginx/sites-available/energiq /etc/nginx/sites-enabled/energiq
rm -f /etc/nginx/sites-available/energiq-temp
nginx -t && systemctl restart nginx

# === STEP 13: Setup Auto-renewal ===
echo_step "Setting up SSL auto-renewal..."
(crontab -l 2>/dev/null; echo "0 3 * * * certbot renew --quiet --post-hook 'systemctl reload nginx'") | crontab -

# === FINAL STATUS ===
echo ""
echo -e "${GREEN}========================================${NC}"
echo -e "${GREEN}  ENERGIQ Deployment Complete!${NC}"
echo -e "${GREEN}========================================${NC}"
echo ""
echo "Service status:"
systemctl status energiq.service --no-pager | head -5
echo ""
echo "Nginx status:"
systemctl status nginx --no-pager | head -5
echo ""
echo "Next steps:"
echo "  1. Visit https://${DOMAIN} to verify"
echo "  2. Visit https://${DOMAIN}/admin/ for admin panel"
echo "  3. Check logs: tail -f ${APP_DIR}/logs/*.log"
echo ""
echo "Useful commands:"
echo "  - Restart app: systemctl restart energiq.service"
echo "  - View app logs: journalctl -u energiq.service -f"
echo "  - View nginx logs: tail -f /var/log/nginx/error.log"
