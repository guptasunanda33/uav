"""Trusted Authority implementation for Phase 2."""

from __future__ import annotations

from typing import Any

from src.common.constants import CLUSTER_COUNT, UAVS_PER_CLUSTER, UAV_COUNT
from src.common.logger import get_logger

from .certificate_manager import CertificateManager
from .cluster_manager import ClusterManager
from .key_manager import KeyManager
from .registry import Registry


class TrustedAuthority:
    """Create UAV IDs, keys, certificates, cluster assignments, and registry."""

    def __init__(self, name: str = "TrustedAuthority") -> None:
        self.name = name
        self.logger = get_logger(self.__class__.__name__)
        self.key_manager = KeyManager()
        self.certificate_manager = CertificateManager()
        self.cluster_manager = ClusterManager()
        self.registry = Registry()
        self.uav_ids: list[str] = []
        self.certificates: list[dict[str, Any]] = []
        self.assignments: dict[str, str] = {}

    def initialize(self) -> dict[str, Any]:
        """Run the full Trusted Authority setup flow."""
        self.logger.info("Trusted authority starting")

        self.uav_ids = self.generate_uav_ids(UAV_COUNT)
        self._create_keys_and_certificates()
        self.assignments = self.cluster_manager.assign_clusters(
            self.uav_ids,
            CLUSTER_COUNT,
            UAVS_PER_CLUSTER,
        )
        self.create_registry()

        self.logger.info("Trusted authority setup complete")
        return self.get_state()

    def generate_uav_ids(self, count: int) -> list[str]:
        """Create simple UAV IDs such as UAV001, UAV002, and so on."""
        drone_ids: list[str] = []
        for index in range(1, count + 1):
            drone_ids.append(f"UAV{index:03d}")
        return drone_ids

    def _create_keys_and_certificates(self) -> None:
        """Create a key pair and a certificate for every UAV."""
        self.certificates = []
        for drone_id in self.uav_ids:
            public_key, private_key_pem = self.key_manager.create_key_pair(drone_id)
            private_key = self.key_manager.get_private_key(drone_id)
            certificate = self.certificate_manager.issue_certificate(
                drone_id,
                public_key,
                private_key,
            )
            self.certificates.append(certificate)

    def create_registry(self) -> Registry:
        """Build the registry using UAV IDs, cluster assignments, and certificates."""
        self.registry.clear()
        for drone_id in self.uav_ids:
            certificate = self._get_certificate_for_drone(drone_id)
            entry = {
                "drone_id": drone_id,
                "cluster_id": self.assignments[drone_id],
                "certificate": certificate,
            }
            self.registry.add_entry(entry)
        return self.registry

    def _get_certificate_for_drone(self, drone_id: str) -> dict[str, Any]:
        """Find the certificate for a UAV."""
        for certificate in self.certificates:
            if certificate["subject_id"] == drone_id:
                return certificate
        raise ValueError(f"Certificate not found for {drone_id}")

    def get_state(self) -> dict[str, Any]:
        """Return the current Trusted Authority state."""
        return {
            "name": self.name,
            "uav_ids": self.uav_ids,
            "assignments": self.assignments,
            "certificates": self.certificates,
            "registry": self.registry.entries,
        }
