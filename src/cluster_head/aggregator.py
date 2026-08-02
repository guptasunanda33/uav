"""Aggregation placeholder module."""

from __future__ import annotations

from src.models.aggregate_log import AggregateLog


class Aggregator:
    """Placeholder class for creating aggregate logs."""

    def aggregate(self, leader_id: str, telemetry_items: list[object]) -> AggregateLog:
        """Create an aggregate log placeholder."""
        return AggregateLog(
            leader_id=leader_id,
            timestamp="",
            telemetry_list=list(telemetry_items),
        )
