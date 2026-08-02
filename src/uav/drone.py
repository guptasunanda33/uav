"""UAV placeholder module."""

from __future__ import annotations

from src.common.logger import get_logger


class UAV:
    """Placeholder class for a UAV simulation entity."""

    def __init__(self, drone_id: str) -> None:
        self.drone_id = drone_id
        self.logger = get_logger(self.__class__.__name__)

    def initialize(self) -> None:
        """Initialize the UAV state."""
        self.logger.info("UAV %s initialized", self.drone_id)
