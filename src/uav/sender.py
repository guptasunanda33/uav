"""Sender for Phase 4 UAV-to-cluster-head communication."""

from __future__ import annotations

from src.common.logger import get_logger
from src.network.tcp_client import TCPClient


class Sender:
    """Send telemetry to a cluster head over TCP."""

    def __init__(self, host: str = "127.0.0.1", port: int = 9001) -> None:
        self.host = host
        self.port = port
        self.logger = get_logger(self.__class__.__name__)
        self.client = TCPClient(host=host, port=port)
        self.sent_payloads: list[object] = []

    def connect(self) -> bool:
        """Connect to the cluster head."""
        return self.client.connect()

    def send(self, payload: object) -> None:
        """Send a payload to the cluster head using JSON."""
        if isinstance(payload, dict):
            self.client.send_json(payload)
        else:
            self.client.send_json({"payload": payload})
        self.sent_payloads.append(payload)
