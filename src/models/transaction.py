"""Transaction data model."""

from __future__ import annotations

from dataclasses import dataclass
from typing import Any


@dataclass(slots=True)
class Transaction:
    """Represents a blockchain transaction placeholder for later phases."""

    transaction_id: str
    leader_id: str
    timestamp: str
    merkle_root: str
    ipfs_cid: str
    leader_signature: str

    def to_dict(self) -> dict[str, Any]:
        """Convert the transaction object into a dictionary."""
        return {
            "transaction_id": self.transaction_id,
            "leader_id": self.leader_id,
            "timestamp": self.timestamp,
            "merkle_root": self.merkle_root,
            "ipfs_cid": self.ipfs_cid,
            "leader_signature": self.leader_signature,
        }
