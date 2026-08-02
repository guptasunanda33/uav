"""Telemetry data model for UAV simulation."""

from __future__ import annotations

from dataclasses import dataclass
from typing import Any


@dataclass(slots=True)
class Telemetry:
    """Represents telemetry data collected from a UAV."""

    drone_id: str
    timestamp: str
    gps: tuple[float, float]
    velocity: float
    mission_id: str
    previous_hash: str
    digital_signature: str

    def to_dict(self) -> dict[str, Any]:
        """Convert the telemetry object into a dictionary."""
        return {
            "drone_id": self.drone_id,
            "timestamp": self.timestamp,
            "gps": list(self.gps),
            "velocity": self.velocity,
            "mission_id": self.mission_id,
            "previous_hash": self.previous_hash,
            "digital_signature": self.digital_signature,
        }
