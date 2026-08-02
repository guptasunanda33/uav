"""UAV simulator placeholder module."""

from __future__ import annotations

from src.common.logger import get_logger


class UAVSimulator:
    """Placeholder class for orchestrating UAV behavior."""

    def __init__(self) -> None:
        self.logger = get_logger(self.__class__.__name__)

    def run(self) -> None:
        """Run the simulator placeholder."""
        self.logger.info("UAV simulator initialized")
