"""Movement model for Phase 3 UAV simulation."""

from __future__ import annotations


class Movement:
    """Store the UAV movement position."""

    def __init__(self, position: tuple[float, float] | None = None) -> None:
        self.position: tuple[float, float] = position or (0.0, 0.0)

    def update(self, new_position: tuple[float, float]) -> None:
        """Update the current position."""
        self.position = new_position
