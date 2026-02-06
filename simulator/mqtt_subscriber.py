import paho.mqtt.client as mqtt

BROKER = "broker.hivemq.com"
PORT = 1883
TOPIC = "vit/iot/sim-001"

def on_message(client, userdata, msg):
    print("Received:", msg.payload.decode())

client = client = mqtt.Client(mqtt.CallbackAPIVersion.VERSION2)

client.on_message = on_message

client.connect(BROKER, PORT, 60)
client.subscribe(TOPIC)

print("Subscriber listening...")
client.loop_forever()
