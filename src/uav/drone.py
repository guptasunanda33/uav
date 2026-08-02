"""UAV module for Phase 3 simulation."""

from __future__ import annotations

from src.common.logger import get_logger

from .mission import Mission
from .movement import Movement
from .sender import Sender
from .telemetry import TelemetryGenerator


class UAV:
    """Represents one UAV in the simulation."""

    def __init__(self, drone_id: str, mission_id: str = "mission-1") -> None:
        self.drone_id = drone_id
        self.logger = get_logger(self.__class__.__name__)
        self.mission = Mission(mission_id)
        self.movement = Movement()
        self.sender = Sender()
        self.telemetry_generator = TelemetryGenerator()
        self.telemetry_history: list[object] = []

    def initialize(self) -> None:
        """Initialize the UAV state."""
        self.logger.info("UAV %s initialized", self.drone_id)

    def update_position(self, new_position: tuple[float, float]) -> None:
        """Update the UAV position."""
        self.movement.update(new_position)

    def generate_telemetry(self, previous_hash: str = "") -> object:
        """Create telemetry data and store it in history."""
        telemetry = self.telemetry_generator.generate(
            drone_id=self.drone_id,
            mission_id=self.mission.mission_id,
            gps=self.movement.position,
            velocity=10.0,
            previous_hash=previous_hash,
            digital_signature="",
        )
        self.telemetry_history.append(telemetry)
        return telemetry

    def send_telemetry(self, payload: object) -> None:
        """Send the telemetry payload to the cluster head."""
        self.sender.send(payload)
