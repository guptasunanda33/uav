"""Cluster assignment logic for the Trusted Authority Phase 2."""

from __future__ import annotations


class ClusterManager:
    """Assign UAVs to clusters in a simple round-robin pattern."""

    def __init__(self) -> None:
        self.assignments: dict[str, str] = {}

    def assign_cluster(self, drone_id: str, cluster_id: str) -> None:
        """Assign one UAV to one cluster."""
        self.assignments[drone_id] = cluster_id

    def assign_clusters(
        self,
        drone_ids: list[str],
        cluster_count: int,
        uavs_per_cluster: int,
    ) -> dict[str, str]:
        """Assign UAVs evenly across the cluster heads."""
        if cluster_count <= 0 or uavs_per_cluster <= 0:
            raise ValueError("Cluster count and UAVs per cluster must be positive")

        expected_count = cluster_count * uavs_per_cluster
        if len(drone_ids) != expected_count:
            raise ValueError("Drone count must match cluster_count * uavs_per_cluster")

        self.assignments.clear()
        for index, drone_id in enumerate(drone_ids):
            cluster_index = index // uavs_per_cluster
            cluster_id = f"cluster{cluster_index + 1}"
            self.assign_cluster(drone_id, cluster_id)

        return self.assignments
