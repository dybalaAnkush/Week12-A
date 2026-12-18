"""Digital forensics, chain-of-custody, ISO/IEC 27000, and CiSP skeleton."""

from pathlib import Path
from typing import Any


def compute_evidence_hash(evidence_path: Path, algorithm: str = "sha256") -> str:
    """Compute a hash for an evidence file."""
    raise NotImplementedError


def create_case_record(case_id: str, evidence_path: Path) -> dict[str, Any]:
    """Create a case record with evidence metadata."""
    raise NotImplementedError


def record_chain_of_custody(
    case_record: dict[str, Any],
    custodian: str,
    action: str,
) -> dict[str, Any]:
    """Append a chain-of-custody event to a case record."""
    raise NotImplementedError


def assess_iso27000_controls(
    case_record: dict[str, Any],
    control_ids: list[str],
) -> dict[str, Any]:
    """Assess selected ISO/IEC 27000-family controls for a case."""
    raise NotImplementedError


def map_to_cisp_controls(
    case_record: dict[str, Any],
    control_ids: list[str],
) -> dict[str, Any]:
    """Map case evidence to selected CiSP controls."""
    raise NotImplementedError
