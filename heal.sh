#!/bin/bash
cd "$(dirname "$0")"
log() { echo "$(date "+%F %T") $1" | tee -a heal.log; }
check() { curl -fs --max-time 3 http://localhost:8080 > /dev/null; }
log "Bash monitoring started"
while true; do
  if ! check; then
    log "ALERT: web is down, restarting"
    docker compose up -d --force-recreate web
    sleep 5
    if check; then log "Recovered"; else log "ALERT: recovery failed"; fi
  fi
  sleep 10
done
