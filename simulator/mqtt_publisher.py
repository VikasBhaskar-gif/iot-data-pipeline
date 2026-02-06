import time
import json
import random
from datetime import datetime, timezone
import paho.mqtt.client as mqtt

BROKER = "broker.hivemq.com"
PORT = 1883
TOPIC = "vit/iot/sim-001"

client = client = mqtt.Client(mqtt.CallbackAPIVersion.VERSION2)
client.connect(BROKER, PORT, 60)

DEVICE_ID = "sim-001"

while True:
    data = {
        "device_id": DEVICE_ID,
        "temperature": round(random.uniform(25, 35), 2),
        "humidity": round(random.uniform(40, 70), 2),
        "timestamp": datetime.now(timezone.utc).isoformat()
    }

    payload = json.dumps(data)
    client.publish(TOPIC, payload)
    print("Published:", payload)

    time.sleep(2)
