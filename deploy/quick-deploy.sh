#!/bin/bash
# Quick deployment for code updates (after initial setup)
# Run locally: bash deploy/quick-deploy.sh

set -e

SERVER="root@72.61.136.129"
APP_DIR="/var/www/energiq"

echo "=== Quick Deploy ENERGIQ ==="

# Upload code changes
rsync -avz --progress \
    --exclude='node_modules' \
    --exclude='db.sqlite3' \
    --exclude='venv' \
    --exclude='staticfiles' \
    --exclude='.playwright-mcp' \
    --exclude='__pycache__' \
    --exclude='*.pyc' \
    --exclude='.git' \
    --exclude='logs' \
    --exclude='media' \
    --exclude='.env' \
    --exclude='datadump.json' \
    /home/nikita/Desktop/energiq/ ${SERVER}:${APP_DIR}/

# Run migrations and collect static
ssh ${SERVER} << 'EOF'
cd /var/www/energiq
source venv/bin/activate
python manage.py migrate
python manage.py collectstatic --noinput
deactivate

# Restart services
systemctl restart energiq.service
systemctl reload nginx
EOF

echo ""
echo "=== Deployment Complete ==="
echo "Visit: https://energiq.md"
