"""Certificate management placeholder module."""

from __future__ import annotations


class CertificateManager:
    """Placeholder class for certificate-related operations."""

    def __init__(self) -> None:
        self.certificates: list[dict[str, object]] = []

    def issue_certificate(self, subject_id: str) -> dict[str, object]:
        """Create a placeholder certificate entry."""
        certificate = {
            "subject_id": subject_id,
            "status": "issued",
        }
        self.certificates.append(certificate)
        return certificate
