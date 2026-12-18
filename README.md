# Digital Forensics and Cryptography Lab

Python skeleton for a set of digital forensics and cryptography exercises.

## Modules

- `01_forensics_coc_iso.py` - digital forensics, chain of custody, ISO/IEC 27000, and CiSP
- `02_steganography_lsb.py` - LSB embedding, extraction, and detection
- `03_historical_and_otp.py` - historical ciphers and one-time pad
- `04_rsa_and_services.py` - RSA signing, verification, encryption, and services
- `05_pki_hmac_salting.py` - X.509v3, CRL, HMAC, and password salting

## Setup

```powershell
py -m venv .venv
.\\.venv\\Scripts\\Activate.ps1
py -m pip install -r requirements.txt
```

## Project layout

- `data/` - sample evidence and generated artifacts
- `docs/` - exercise notes and implementation design
- `tests/` - focused tests for each module
- The numbered modules are intentionally stubs. Replace each
  `NotImplementedError` with the selected exercise implementation.
