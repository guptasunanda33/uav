"""Telemetry generation for Phase 3 UAV simulation."""

from __future__ import annotations

from src.common.utils import current_timestamp
from src.models.telemetry import Telemetry


class TelemetryGenerator:
    """Create simple telemetry objects for each UAV."""

    def generate(
        self,
        drone_id: str,
        mission_id: str,
        gps: tuple[float, float],
        velocity: float,
        previous_hash: str = "",
        digital_signature: str = "",
    ) -> Telemetry:
        """Create a telemetry object with basic values."""
        return Telemetry(
            drone_id=drone_id,
            timestamp=current_timestamp(),
            gps=gps,
            velocity=velocity,
            mission_id=mission_id,
            previous_hash=previous_hash,
            digital_signature=digital_signature,
        )
