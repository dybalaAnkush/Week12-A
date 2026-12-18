"""RSA verification and cryptographic service skeleton."""

from pathlib import Path
from typing import Any


def generate_rsa_keypair(key_size: int = 3072) -> tuple[Any, Any]:
    """Generate an RSA private/public key pair."""
    raise NotImplementedError


def sign_message(private_key: Any, message: bytes) -> bytes:
    """Create a digital signature for a message."""
    raise NotImplementedError


def verify_signature(public_key: Any, message: bytes, signature: bytes) -> bool:
    """Verify a digital signature."""
    raise NotImplementedError


def encrypt_message(public_key: Any, plaintext: bytes) -> bytes:
    """Encrypt a message with an RSA public key."""
    raise NotImplementedError


def decrypt_message(private_key: Any, ciphertext: bytes) -> bytes:
    """Decrypt a message with an RSA private key."""
    raise NotImplementedError


def export_key(key: Any, output_path: Path) -> Path:
    """Export a key to a file."""
    raise NotImplementedError
