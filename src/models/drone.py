"""Drone data model."""

from __future__ import annotations

from dataclasses import dataclass
from typing import Any


@dataclass(slots=True)
class Drone:
    """Represents a UAV in the simulation."""

    drone_id: str
    cluster_id: str
    mission_id: str
    certificate_path: str | None = None
    private_key_path: str | None = None

    def to_dict(self) -> dict[str, Any]:
        """Convert the drone object into a dictionary."""
        return {
            "drone_id": self.drone_id,
            "cluster_id": self.cluster_id,
            "mission_id": self.mission_id,
            "certificate_path": self.certificate_path,
            "private_key_path": self.private_key_path,
        }
