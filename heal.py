import subprocess, time, urllib.request
from datetime import datetime

URL = "http://localhost:8080"

def log(msg):
    line = f"{datetime.now():%Y-%m-%d %H:%M:%S} {msg}"
    print(line, flush=True)
    with open("heal.log", "a") as f:
        f.write(line + "\n")

def healthy():
    try:
        with urllib.request.urlopen(URL, timeout=3) as r:
            return r.status == 200
    except Exception:
        return False

log("Monitoring started")
while True:
    if not healthy():
        log("ALERT: web is down, restarting")
        subprocess.run(["docker", "compose", "up", "-d", "--force-recreate", "web"])
        time.sleep(5)
        log("Recovered" if healthy() else "ALERT: recovery failed")
    time.sleep(10)
