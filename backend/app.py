from fastapi import FastAPI, Query
import paho.mqtt.client as mqtt
import json
from sqlalchemy import create_engine, Column, Integer, String, Float
from sqlalchemy.orm import declarative_base, sessionmaker

# --------------------
# DATABASE SETUP
# --------------------
DATABASE_URL = "sqlite:///./iot_data.db"

engine = create_engine(
    DATABASE_URL,
    connect_args={"check_same_thread": False}
)

SessionLocal = sessionmaker(bind=engine)
Base = declarative_base()


class SensorData(Base):
    __tablename__ = "sensor_data"

    id = Column(Integer, primary_key=True, index=True)
    device_id = Column(String)
    temperature = Column(Float)
    humidity = Column(Float)
    timestamp = Column(String)


Base.metadata.create_all(bind=engine)

# --------------------
# FASTAPI SETUP
# --------------------
app = FastAPI()

BROKER = "broker.hivemq.com"
PORT = 1883
TOPIC = "vit/iot/sim-001"

# --------------------
# MQTT HANDLER
# --------------------
def on_message(client, userdata, msg):
    data = json.loads(msg.payload.decode())

    db = SessionLocal()

    record = SensorData(
        device_id=data["device_id"],
        temperature=data["temperature"],
        humidity=data["humidity"],
        timestamp=data["timestamp"]
    )

    db.add(record)
    db.commit()
    db.close()

    print("Stored in DB:", data)


client = mqtt.Client(mqtt.CallbackAPIVersion.VERSION2)
client.on_message = on_message
client.connect(BROKER, PORT, 60)
client.subscribe(TOPIC)
client.loop_start()

# --------------------
# API ENDPOINTS
# --------------------

@app.get("/")
def root():
    return {"status": "Backend running with database"}


@app.get("/latest")
def get_latest():
    db = SessionLocal()

    record = (
        db.query(SensorData)
        .order_by(SensorData.id.desc())
        .first()
    )

    db.close()

    if record:
        return {
            "device_id": record.device_id,
            "temperature": record.temperature,
            "humidity": record.humidity,
            "timestamp": record.timestamp
        }

    return {}


@app.get("/history")
def get_history(limit: int = Query(10, ge=1, le=100)):
    db = SessionLocal()

    records = (
        db.query(SensorData)
        .order_by(SensorData.id.desc())
        .limit(limit)
        .all()
    )

    db.close()

    result = []

    for record in records:
        result.append({
            "device_id": record.device_id,
            "temperature": record.temperature,
            "humidity": record.humidity,
            "timestamp": record.timestamp
        })

    return result
