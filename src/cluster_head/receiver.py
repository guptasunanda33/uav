"""Receiver placeholder module."""

from __future__ import annotations


class Receiver:
    """Placeholder class for receiving telemetry from UAVs."""

    def __init__(self) -> None:
        self.buffer: list[object] = []

    def receive(self, payload: object) -> None:
        """Store payload in the buffer."""
        self.buffer.append(payload)
