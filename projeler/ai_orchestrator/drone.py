
import sys
import os
import time
import random
import uuid

# Lightweight implementation without full class overhead for speed
import requests
import json

DASHBOARD_URL = "http://localhost:8000/api/log"
ROLE = "DRONE"
ID = str(uuid.uuid4())[:6]
NAME = f"Unit-{ID}"

def log(payload, level="INFO"):
    try:
        data = {
            "source": f"{ROLE}_{NAME}",
            "type": "METRIC",
            "payload": payload,
            "level": level
        }
        requests.post(DASHBOARD_URL, json=data, timeout=0.1)
    except:
        pass

def monitor_sector():
    log(f"Swarm Link Established. Sector {random.randint(100,999)}", "INFO")
    while True:
        time.sleep(random.uniform(2, 5))
        # Send random telemetry
        status = random.choice(["Scanning...", "Data Uplink...", "Awaiting Orders", "Syncing..."])
        log(status, "DEBUG")

if __name__ == "__main__":
    monitor_sector()
