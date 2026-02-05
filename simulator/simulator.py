import time
import json
from datetime import datetime, timezone
import random

DEVICE_ID = "sim-001"

while True:
    data = {
        "device_id": DEVICE_ID,
        "temperature": round(random.uniform(25, 35), 2),
        "humidity": round(random.uniform(40, 70), 2),
        "timestamp": datetime.now(timezone.utc).isoformat()
    }

    print(json.dumps(data))
    time.sleep(2)
