from fastapi import FastAPI
import paho.mqtt.client as mqtt
import json

app = FastAPI()

# in-memory storage (temporary)
latest_data = {}

BROKER = "broker.hivemq.com"
PORT = 1883
TOPIC = "vit/iot/sim-001"


def on_message(client, userdata, msg):
    global latest_data
    payload = msg.payload.decode()
    data = json.loads(payload)
    latest_data = data
    print("Backend received:", data)


client = mqtt.Client()
client.on_message = on_message
client.connect(BROKER, PORT, 60)
client.subscribe(TOPIC)
client.loop_start()


@app.get("/")
def root():
    return {"status": "Backend running"}


@app.get("/latest")
def get_latest():
    return latest_data
