"""Aggregate log data model."""

from __future__ import annotations

from dataclasses import dataclass, field
from typing import Any

from .telemetry import Telemetry


@dataclass(slots=True)
class AggregateLog:
    """Represents a cluster head aggregate log."""

    leader_id: str
    timestamp: str
    telemetry_list: list[Telemetry] = field(default_factory=list)
    merkle_root: str = ""
    leader_signature: str = ""

    def to_dict(self) -> dict[str, Any]:
        """Convert the aggregate log to a dictionary."""
        return {
            "leader_id": self.leader_id,
            "timestamp": self.timestamp,
            "telemetry_list": [item.to_dict() for item in self.telemetry_list],
            "merkle_root": self.merkle_root,
            "leader_signature": self.leader_signature,
        }
