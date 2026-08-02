"""UAV simulator for Phase 4."""

from __future__ import annotations

import time
from typing import Any

from src.common.logger import get_logger

from .drone import UAV


class UAVSimulator:
    """Create UAVs, start cluster heads, and connect UAVs to their assigned clusters."""

    def __init__(self) -> None:
        self.logger = get_logger(self.__class__.__name__)
        self.uavs: list[UAV] = []
        self.cluster_servers: list[dict[str, Any]] = []

    def create_uavs(self, drone_ids: list[str]) -> list[UAV]:
        """Create UAV objects for the given drone IDs."""
        self.uavs = [UAV(drone_id=drone_id) for drone_id in drone_ids]
        for drone in self.uavs:
            drone.initialize()
        return self.uavs

    def start_cluster_servers(self, cluster_heads: list[dict[str, Any]]) -> None:
        """Start all cluster head servers before UAV connections."""
        self.cluster_servers = cluster_heads
        for cluster_head in cluster_heads:
            receiver = cluster_head["receiver"]
            receiver.start()
            self.logger.info("[%s] Listening on port %s", receiver.cluster_id, receiver.port)

    def connect_uavs_to_clusters(self, assigned_clusters: dict[str, str], ports: dict[str, int]) -> None:
        """Connect each UAV to its assigned cluster head using the provided ports."""
        for drone in self.uavs:
            cluster_id = assigned_clusters.get(drone.drone_id, "cluster1")
            port = ports.get(cluster_id, 9001)
            drone.sender.client.port = port
            drone.sender.client.host = "127.0.0.1"
            if drone.sender.connect():
                self.logger.info("[%s] Connected to %s", drone.drone_id, cluster_id)
            else:
                self.logger.warning("[%s] Could not connect to %s", drone.drone_id, cluster_id)

    def run(self, drone_ids: list[str], assigned_clusters: dict[str, str], ports: dict[str, int]) -> list[UAV]:
        """Initialize UAVs and connect them to cluster heads after servers start."""
        self.logger.info("UAV simulator initialized")
        self.create_uavs(drone_ids)
        self.connect_uavs_to_clusters(assigned_clusters, ports)
        return self.uavs

    def send_periodic_telemetry(self, interval_seconds: float = 1.0) -> None:
        """Send one telemetry packet per second from each UAV."""
        for drone in self.uavs:
            telemetry = drone.generate_telemetry()
            drone.send_telemetry(telemetry.to_dict())
            self.logger.info("[%s] Sent Telemetry seq=%s", drone.drone_id, len(drone.telemetry_history))
            time.sleep(interval_seconds)
