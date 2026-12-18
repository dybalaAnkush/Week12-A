"""LSB steganography embedding, extraction, and detection skeleton."""

from pathlib import Path


def embed_lsb(
    cover_image_path: Path,
    payload: bytes,
    output_image_path: Path,
) -> Path:
    """Embed payload bytes in the least-significant bits of an image."""
    raise NotImplementedError


def extract_lsb(stego_image_path: Path, payload_length: int) -> bytes:
    """Extract a payload of the requested length from an image."""
    raise NotImplementedError


def detect_lsb(stego_image_path: Path) -> dict[str, float | bool]:
    """Run an LSB anomaly detector and return its metrics."""
    raise NotImplementedError
