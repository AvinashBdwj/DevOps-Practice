import requests
import subprocess
from datetime import datetime

URL = "http://localhost"
LOG_FILE = "/var/log/nginx_health.log"

def log_message(msg):
    timestamp = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    with open(LOG_FILE, "a") as f:
        f.write(F"[{timestamp}] {msg}/n")

try:
    response = requests.get(URL, timeout=5)
    if response.status_code == 200:
        log_message("OK: Website is up (Status 200).")
    else:
         log_message(f"WARNING: Unexpected status code {response.status_code}. Restarting Nginx...")
         subprocess.run(["systemctl", "restart", "nginx"], check=True)
except requests.RequestException as e:
    log_message(f"ERROR: Site unreachable ({e}). Restarting Nginx...")
    subprocess.run(["systemctl", "restart", "nginx"], check=True)
