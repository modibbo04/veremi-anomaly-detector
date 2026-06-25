"""FastAPI service for VeReMi-style anomaly detection."""

from fastapi import FastAPI
from pydantic import BaseModel

from src.detector import V2XMessage, ZeroShotDetector

app = FastAPI(title="VeReMi Anomaly Detector", version="1.0.0")
detector = ZeroShotDetector()


class MessageIn(BaseModel):
    vehicle_id: str
    timestamp: float
    position: list[float]
    speed: float
    heading: float


@app.get("/health")
def health():
    return {"status": "ok", "service": "veremi-anomaly-detector"}


@app.post("/v1/detect")
def detect(msg: MessageIn):
    result = detector.score(
        V2XMessage(
            vehicle_id=msg.vehicle_id,
            timestamp=msg.timestamp,
            position=(msg.position[0], msg.position[1]),
            speed=msg.speed,
            heading=msg.heading,
        )
    )
    return {
        "vehicle_id": result.vehicle_id,
        "score": result.score,
        "label": result.label,
        "reasons": result.reasons,
    }
