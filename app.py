import os
import time
import json
import random
from datetime import datetime, timezone

# Configuration via environment variables
DEVICE_ID = os.getenv("DEVICE_ID", "coldchain-truck-01")
INTERVAL = int(os.getenv("TELEMETRY_INTERVAL", "5"))

def generate_telemetry():
    # Cold chain vaccine threshold: 2°C to 8°C
    temp = round(random.uniform(1.5, 9.0), 2)
    humidity = round(random.uniform(45.0, 70.0), 2)
    door_status = random.choice(["CLOSED", "CLOSED", "CLOSED", "OPEN"])
    
    # Simulating GPS movement
    lat = round(13.0827 + random.uniform(-0.01, 0.01), 6)
    lon = round(80.2707 + random.uniform(-0.01, 0.01), 6)
    
    payload = {
        "deviceId": DEVICE_ID,
        "timestamp": datetime.now(timezone.utc).isoformat().replace("+00:00", "Z"),
        "temperature": temp,
        "humidity": humidity,
        "doorStatus": door_status,
        "location": {
            "latitude": lat,
            "longitude": lon
        },
        "alarm": temp < 2.0 or temp > 8.0 or door_status == "OPEN"
    }
    return payload

if __name__ == "__main__":
    print(f"Starting Cold Chain IoT Telemetry for {DEVICE_ID}...")
    while True:
        data = generate_telemetry()
        print(f"[TELEMETRY EMITTED] {json.dumps(data)}")
        time.sleep(INTERVAL)