# ENERGIQ Deployment

## Prerequisites

1. VPS with Ubuntu 22.04+ at `72.61.136.129`
2. Domain `energiq.md` with DNS A records pointing to the VPS:
   - `energiq.md` → `72.61.136.129`
   - `www.energiq.md` → `72.61.136.129`

## Initial Deployment

### Step 1: Upload code to server

```bash
bash deploy/upload-to-server.sh
```

### Step 2: SSH to server and run setup

```bash
ssh root@72.61.136.129
cd /var/www/energiq
bash deploy/server-setup.sh
```

### Step 3: Create superuser (if needed)

```bash
cd /var/www/energiq
source venv/bin/activate
python manage.py createsuperuser
```

## Subsequent Deployments

For code updates after initial setup:

```bash
bash deploy/quick-deploy.sh
```

## Server Files

| File | Location on Server |
|------|-------------------|
| `energiq.socket` | `/etc/systemd/system/` |
| `energiq.service` | `/etc/systemd/system/` |
| `nginx-energiq.conf` | `/etc/nginx/sites-available/energiq` |

## Useful Commands (on server)

```bash
# Check service status
systemctl status energiq.service

# Restart Django app
systemctl restart energiq.service

# View application logs
journalctl -u energiq.service -f
tail -f /var/www/energiq/logs/*.log

# View Nginx logs
tail -f /var/log/nginx/error.log

# Django shell
cd /var/www/energiq && source venv/bin/activate && python manage.py shell

# Renew SSL certificate
certbot renew
```

## Database Credentials

- Database: `energiq_db`
- User: `energiq_user`
- Password: See `.env` file

## Troubleshooting

### 502 Bad Gateway
- Check if Gunicorn is running: `systemctl status energiq.service`
- Check socket file: `ls -la /run/energiq.sock`
- Restart: `systemctl restart energiq.socket energiq.service`

### Static files not loading
- Run collectstatic: `python manage.py collectstatic --noinput`
- Check permissions: `chown -R www-data:www-data /var/www/energiq`

### SSL certificate issues
- Check expiry: `certbot certificates`
- Renew: `certbot renew`
