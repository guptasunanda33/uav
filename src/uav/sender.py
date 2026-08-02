"""Sender placeholder module."""

from __future__ import annotations


class Sender:
    """Placeholder class for sending telemetry to a cluster head."""

    def send(self, payload: object) -> None:
        """Accept payload without performing transport logic yet."""
        _ = payload
