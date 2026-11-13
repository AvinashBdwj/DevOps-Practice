#!/bin/bash
TIMESTAMP=$(date +"%Y-%m-%d_%H-%M-%S")
BACKUP_DIR="/var/backups/myproject"

# Archive web root and nginx config
tar -czf "$BACKUP_DIR/site_backup_$TIMESTAMP.tar.gz" /var/www/myproject /etc/nginx/sites-available/myproject

# Delete backups older than 7 days to save disk space 
find "$BACKUP_DIR" -type f -name "*.tar.gz" -mtime +7 -delete
