"""Receiver for Phase 4 cluster-head telemetry intake."""

from __future__ import annotations

from src.common.logger import get_logger
from src.network.tcp_server import TCPServer


class Receiver:
    """Receive telemetry from UAVs over TCP and store it."""

    def __init__(self, host: str = "127.0.0.1", port: int = 9001, cluster_id: str = "cluster1") -> None:
        self.host = host
        self.port = port
        self.cluster_id = cluster_id
        self.logger = get_logger(self.__class__.__name__)
        self.server = TCPServer(host=host, port=port, cluster_id=cluster_id)
        self.buffer: list[object] = []

    def start(self) -> None:
        """Start the TCP server for this cluster head."""
        self.server.start()

    def stop(self) -> None:
        """Stop the TCP server."""
        self.server.stop()

    def receive(self, payload: object) -> None:
        """Store a received payload in the buffer."""
        self.buffer.append(payload)
