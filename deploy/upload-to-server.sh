#!/bin/bash
# Upload ENERGIQ to VPS
# Run this locally: bash deploy/upload-to-server.sh

set -e

SERVER="root@72.61.136.129"
APP_DIR="/var/www/energiq"

echo "=== Uploading ENERGIQ to VPS ==="

# Create directory on server
ssh ${SERVER} "mkdir -p ${APP_DIR}"

# Upload code (excluding unnecessary files)
rsync -avz --progress \
    --exclude='node_modules' \
    --exclude='db.sqlite3' \
    --exclude='venv' \
    --exclude='staticfiles' \
    --exclude='.playwright-mcp' \
    --exclude='__pycache__' \
    --exclude='*.pyc' \
    --exclude='.git' \
    /home/nikita/Desktop/energiq/ ${SERVER}:${APP_DIR}/

echo ""
echo "=== Upload Complete ==="
echo ""
echo "Next steps on the server:"
echo "  1. SSH to server: ssh ${SERVER}"
echo "  2. Run setup: cd ${APP_DIR} && bash deploy/server-setup.sh"
