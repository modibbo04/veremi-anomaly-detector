"""VeReMi-inspired zero-shot anomaly detector for vehicular network messages."""

from __future__ import annotations

import math
from dataclasses import dataclass, field
from typing import Any


@dataclass
class V2XMessage:
    vehicle_id: str
    timestamp: float
    position: tuple[float, float]
    speed: float
    heading: float


@dataclass
class AnomalyScore:
    vehicle_id: str
    score: float
    label: str
    reasons: list[str] = field(default_factory=list)


class ZeroShotDetector:
    """Detect position/speed anomalies without labeled attack data."""

    def __init__(self, speed_threshold: float = 55.0, jump_threshold: float = 100.0):
        self.speed_threshold = speed_threshold
        self.jump_threshold = jump_threshold
        self._history: dict[str, V2XMessage] = {}

    def score(self, msg: V2XMessage) -> AnomalyScore:
        reasons: list[str] = []
        score = 0.0

        if msg.speed > self.speed_threshold:
            reasons.append(f"speed {msg.speed:.1f} exceeds threshold")
            score += 0.5

        prev = self._history.get(msg.vehicle_id)
        if prev:
            dist = math.dist(prev.position, msg.position)
            dt = max(msg.timestamp - prev.timestamp, 0.001)
            implied_speed = dist / dt
            if implied_speed > self.speed_threshold:
                reasons.append(f"implied speed {implied_speed:.1f} m/s from position jump")
                score += 0.4
            if dist > self.jump_threshold:
                reasons.append(f"position jump {dist:.1f}m")
                score += 0.3

        self._history[msg.vehicle_id] = msg
        label = "anomaly" if score >= 0.5 else "normal"
        return AnomalyScore(vehicle_id=msg.vehicle_id, score=min(score, 1.0), label=label, reasons=reasons)

    def batch(self, messages: list[V2XMessage]) -> list[AnomalyScore]:
        return [self.score(m) for m in messages]
