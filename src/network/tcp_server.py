"""TCP server for Cluster Head telemetry receiving."""

from __future__ import annotations

import json
import socket
import threading
from typing import Any

from src.common.logger import get_logger


class TCPServer:
    """A simple threaded TCP server for one cluster head."""

    def __init__(self, host: str = "127.0.0.1", port: int = 9001, cluster_id: str = "cluster1") -> None:
        self.host = host
        self.port = port
        self.cluster_id = cluster_id
        self.logger = get_logger(self.__class__.__name__)
        self.running = False
        self.server_socket: socket.socket | None = None
        self.thread: threading.Thread | None = None
        self.received_packets: list[dict[str, Any]] = []

    def start(self) -> None:
        """Start the TCP server in a background thread."""
        self.server_socket = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
        self.server_socket.setsockopt(socket.SOL_SOCKET, socket.SO_REUSEADDR, 1)
        self.server_socket.bind((self.host, self.port))
        self.server_socket.listen(10)
        self.running = True
        self.logger.info("[%s] Listening on port %s", self.cluster_id, self.port)

        self.thread = threading.Thread(target=self._accept_loop, daemon=True)
        self.thread.start()

    def _accept_loop(self) -> None:
        """Accept incoming connections and receive payloads."""
        while self.running:
            try:
                client_socket, address = self.server_socket.accept()
                self.logger.info("[%s] Accepted connection from %s", self.cluster_id, address)
                client_thread = threading.Thread(
                    target=self._handle_client,
                    args=(client_socket,),
                    daemon=True,
                )
                client_thread.start()
            except OSError:
                break

    def _handle_client(self, client_socket: socket.socket) -> None:
        """Receive telemetry data from one client."""
        with client_socket:
            while self.running:
                try:
                    data = client_socket.recv(4096)
                    if not data:
                        break
                    message = data.decode("utf-8").strip()
                    if not message:
                        continue
                    packet = json.loads(message)
                    self.received_packets.append(packet)
                    self.logger.info("[%s] Received %s", self.cluster_id, packet.get("drone_id", "unknown"))
                except (json.JSONDecodeError, OSError) as error:
                    self.logger.warning("[%s] Receive error: %s", self.cluster_id, error)
                    break

    def stop(self) -> None:
        """Stop the server."""
        self.running = False
        if self.server_socket is not None:
            try:
                self.server_socket.close()
            except OSError:
                pass
        self.server_socket = None
