"""Historical ciphers and one-time pad skeleton."""


def caesar_encrypt(plaintext: str, shift: int) -> str:
    """Encrypt text with a Caesar cipher."""
    raise NotImplementedError


def caesar_decrypt(ciphertext: str, shift: int) -> str:
    """Decrypt text with a Caesar cipher."""
    raise NotImplementedError


def vigenere_encrypt(plaintext: str, key: str) -> str:
    """Encrypt text with a Vigenere cipher."""
    raise NotImplementedError


def vigenere_decrypt(ciphertext: str, key: str) -> str:
    """Decrypt text with a Vigenere cipher."""
    raise NotImplementedError


def otp_encrypt(plaintext: bytes, key: bytes) -> bytes:
    """Encrypt bytes with a one-time pad."""
    raise NotImplementedError


def otp_decrypt(ciphertext: bytes, key: bytes) -> bytes:
    """Decrypt bytes with a one-time pad."""
    raise NotImplementedError
