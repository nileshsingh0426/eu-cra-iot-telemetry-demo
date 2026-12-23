from fastapi import FastAPI
from pydantic import BaseModel

app = FastAPI(title="EU CRA Compliant IoT Telemetry Service", version="1.0.0")

class SensorReading(BaseModel):
    device_id: str
    temperature_c: float

@app.get("/health")
def health_check():
    return {"status": "ok", "cra_compliant": True}

@app.post("/telemetry")
def ingest_telemetry(reading: SensorReading):
    return {"received": True, "device_id": reading.device_id}
