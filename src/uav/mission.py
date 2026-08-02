"""Mission model for Phase 3 UAV simulation."""

from __future__ import annotations


class Mission:
    """Store the mission details for a UAV."""

    def __init__(self, mission_id: str, description: str = "default") -> None:
        self.mission_id = mission_id
        self.description = description
