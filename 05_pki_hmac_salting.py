"""PKI, X.509v3, CRL, HMAC, and password-salting skeleton."""

from pathlib import Path
from typing import Any


def generate_x509_certificate(
    subject: str,
    issuer_key: Any,
    issuer_certificate: Any | None = None,
) -> Any:
    """Generate a self-signed or CA-issued X.509v3 certificate."""
    raise NotImplementedError


def create_crl(issuer_key: Any, issuer_certificate: Any) -> Any:
    """Create a certificate revocation list."""
    raise NotImplementedError


def revoke_certificate(
    crl_builder: Any,
    certificate: Any,
    reason: str,
) -> Any:
    """Add a revoked certificate entry to a CRL builder."""
    raise NotImplementedError


def hmac_sign(key: bytes, message: bytes) -> bytes:
    """Create an HMAC authentication tag."""
    raise NotImplementedError


def hmac_verify(key: bytes, message: bytes, tag: bytes) -> bool:
    """Verify an HMAC authentication tag."""
    raise NotImplementedError


def salt_password(password: str) -> tuple[bytes, bytes]:
    """Generate a salt and password hash."""
    raise NotImplementedError


def verify_password(password: str, salt: bytes, password_hash: bytes) -> bool:
    """Verify a password against a salt and stored hash."""
    raise NotImplementedError


def export_certificate(certificate: Any, output_path: Path) -> Path:
    """Export an X.509 certificate."""
    raise NotImplementedError
