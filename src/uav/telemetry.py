"""Telemetry generation placeholder module."""

from __future__ import annotations

from src.models.telemetry import Telemetry


class TelemetryGenerator:
    """Placeholder class for telemetry generation."""

    def generate(self, drone_id: str) -> Telemetry:
        """Create a placeholder telemetry object."""
        return Telemetry(
            drone_id=drone_id,
            timestamp="",
            gps=(0.0, 0.0),
            velocity=0.0,
            mission_id="",
            previous_hash="",
            digital_signature="",
        )
