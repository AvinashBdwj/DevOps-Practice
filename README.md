# Month 1 DevOps Project

This project demonstrates a fully configured Linuxserver environment featuring:
1. **Nginx Web Server:** Serving a custom static HTML site.
2. **Automated Backups:** A Bash script('backup_site.sh') that creates compressed archives of web and config files with 7-day retention.
3. **Self-Healing Monotoring:** A Python health-check script ('health_check.py') that monitors HTTP 200 uptime and automatically restarys Nginx if it goes down.
