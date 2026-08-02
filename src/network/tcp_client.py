"""TCP client for UAV-to-cluster-head communication."""

from __future__ import annotations

import json
import socket
import time
from typing import Any

from src.common.logger import get_logger


class TCPClient:
    """Simple TCP client used by UAVs to connect to a cluster head."""

    def __init__(self, host: str = "127.0.0.1", port: int = 9001) -> None:
        self.host = host
        self.port = port
        self.logger = get_logger(self.__class__.__name__)
        self.socket: socket.socket | None = None
        self.connected = False

    def connect(self) -> bool:
        """Connect to the cluster head server."""
        try:
            self.socket = socket.create_connection((self.host, self.port), timeout=2)
            self.connected = True
            self.logger.info("Connected to %s:%s", self.host, self.port)
            return True
        except OSError as error:
            self.connected = False
            self.logger.warning("Connection failed to %s:%s - %s", self.host, self.port, error)
            return False

    def reconnect(self) -> bool:
        """Try to reconnect if the server is not available yet."""
        self.close()
        for _ in range(5):
            if self.connect():
                return True
            time.sleep(1)
        return False

    def send_json(self, payload: dict[str, Any]) -> bool:
        """Send a JSON payload to the connected server."""
        if not self.connected or self.socket is None:
            if not self.reconnect():
                return False

        try:
            data = (json.dumps(payload) + "\n").encode("utf-8")
            self.socket.sendall(data)
            return True
        except OSError as error:
            self.logger.warning("Send failed: %s", error)
            self.close()
            return False

    def close(self) -> None:
        """Close the socket connection."""
        if self.socket is not None:
            try:
                self.socket.close()
            except OSError:
                pass
        self.socket = None
        self.connected = False
