"""Certificate management for the Trusted Authority Phase 2."""

from __future__ import annotations

from datetime import datetime, timedelta, timezone
from typing import Any

from src.common.utils import current_timestamp


class CertificateManager:
    """Issue simple certificates for UAVs."""

    def __init__(self) -> None:
        self.certificates: list[dict[str, Any]] = []

    def issue_certificate(
        self,
        subject_id: str,
        public_key: str,
        private_key: Any | None = None,
    ) -> dict[str, Any]:
        """Create a certificate entry for one UAV."""
        issued_at = current_timestamp()
        expires_at = (datetime.now(timezone.utc) + timedelta(days=365)).isoformat()

        signature = ""
        if private_key is not None:
            signature = private_key.sign(subject_id.encode("utf-8")).hex()

        certificate = {
            "subject_id": subject_id,
            "public_key": public_key,
            "issued_at": issued_at,
            "expires_at": expires_at,
            "signature": signature,
        }
        self.certificates.append(certificate)
        return certificate
