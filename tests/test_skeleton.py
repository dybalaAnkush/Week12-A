"""Smoke tests for the numbered module skeleton."""

from importlib import import_module

import pytest


@pytest.mark.parametrize(
    ("module_name", "functions"),
    [
        (
            "01_forensics_coc_iso",
            [
                "compute_evidence_hash",
                "create_case_record",
                "record_chain_of_custody",
                "assess_iso27000_controls",
                "map_to_cisp_controls",
            ],
        ),
        (
            "02_steganography_lsb",
            ["embed_lsb", "extract_lsb", "detect_lsb"],
        ),
        (
            "03_historical_and_otp",
            [
                "caesar_encrypt",
                "caesar_decrypt",
                "vigenere_encrypt",
                "vigenere_decrypt",
                "otp_encrypt",
                "otp_decrypt",
            ],
        ),
        (
            "04_rsa_and_services",
            [
                "generate_rsa_keypair",
                "sign_message",
                "verify_signature",
                "encrypt_message",
                "decrypt_message",
                "export_key",
            ],
        ),
        (
            "05_pki_hmac_salting",
            [
                "generate_x509_certificate",
                "create_crl",
                "revoke_certificate",
                "hmac_sign",
                "hmac_verify",
                "salt_password",
                "verify_password",
                "export_certificate",
            ],
        ),
    ],
)
def test_skeleton_exports(module_name: str, functions: list[str]) -> None:
    module = import_module(module_name)

    for function_name in functions:
        assert callable(getattr(module, function_name))
