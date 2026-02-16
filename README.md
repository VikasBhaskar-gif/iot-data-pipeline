# IoT Data Pipeline (Simulator → MQTT → Backend → Database)

This project demonstrates an end-to-end IoT data pipeline built using Python.
It simulates an IoT device that generates sensor data, publishes it via MQTT,
and a backend service consumes, stores, and exposes the data through REST APIs.

The project is built step by step to reflect how real-world IoT systems are designed.

---

## Problem Statement

In real IoT systems, hardware devices often do not exist during early development.
However, backend systems, data pipelines, and APIs still need to be built and tested.

This project solves that by:
- Simulating an IoT device in software
- Streaming data using MQTT
- Persisting data in a database
- Exposing the data via APIs

---

## High-Level Architecture

IoT Simulator (Python)
        ↓
     MQTT Broker
        ↓
 Backend Service (FastAPI)
        ↓
   SQLite Database
        ↓
   REST API

---

## Technologies Used

- Python
- MQTT (HiveMQ public broker)
- FastAPI (backend & APIs)
- SQLite (persistent storage)
- SQLAlchemy (ORM)
- Git (version control)

---

## Project Structure

iot-cloud-backend/
├── simulator/
│   └── mqtt_publisher.py
├── backend/
│   └── app.py
├── iot_data.db
├── .gitignore
└── README.md

---

## How the System Works

### 1. IoT Simulator
- Runs continuously
- Generates realistic temperature and humidity values
- Adds device ID and UTC timestamp
- Publishes data as JSON via MQTT

### 2. MQTT Messaging
- Simulator publishes data to a topic
- Backend subscribes to the same topic
- Broker handles message delivery (decoupled communication)

### 3. Backend Service
- Subscribes to MQTT topic
- Parses incoming JSON data
- Stores each reading in a SQLite database
- Exposes REST APIs to access stored data

### 4. Persistence
- Data is stored in `iot_data.db`
- Data survives backend restarts
- `/latest` returns the most recent reading
- `/history?limit=10` returns the most recent N readings from the database

---

## API Endpoints

### GET /
Returns backend status.

### GET /latest
Returns the most recent sensor reading.

### GET /history?limit=10
Returns the latest N readings.
- Default: 10
- Minimum: 1
- Maximum: 100

---

## How to Run the Project

### 1. Install dependencies
```bash
pip install fastapi uvicorn paho-mqtt sqlalchemy
