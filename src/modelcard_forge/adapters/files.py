"""Local file adapter for deterministic evidence ingestion."""

from __future__ import annotations

import csv
import hashlib
import json
from pathlib import Path
from typing import Any

from modelcard_forge.domain.models import EvidenceBundle, EvidenceKind, EvidenceRecord

FILE_SPECS: dict[EvidenceKind, str] = {
    EvidenceKind.METRICS: "metrics.json",
    EvidenceKind.DATASET_MANIFEST: "dataset_manifest.json",
    EvidenceKind.CONFUSION_MATRIX: "confusion_matrix.csv",
    EvidenceKind.VERSION: "version.json",
}


class EvidenceParseError(ValueError):
    """Raised when a present artifact cannot be safely interpreted."""


def _digest(path: Path) -> str:
    return hashlib.sha256(path.read_bytes()).hexdigest()


def _read_json(path: Path) -> dict[str, Any]:
    try:
        value = json.loads(path.read_text(encoding="utf-8"))
    except (OSError, json.JSONDecodeError) as error:
        raise EvidenceParseError(f"cannot parse JSON evidence {path}: {error}") from error
    if not isinstance(value, dict):
        raise EvidenceParseError(f"JSON evidence {path} must contain an object")
    return value


def _read_csv(path: Path) -> list[dict[str, Any]]:
    try:
        with path.open("r", encoding="utf-8", newline="") as handle:
            rows = list(csv.DictReader(handle))
    except OSError as error:
        raise EvidenceParseError(f"cannot read CSV evidence {path}: {error}") from error
    if not rows:
        raise EvidenceParseError(f"CSV evidence {path} has no data rows")
    return rows


def load_bundle(input_dir: Path) -> EvidenceBundle:
    """Read known files from one local folder; missing files remain explicitly absent."""
    if not input_dir.is_dir():
        raise FileNotFoundError(f"input directory does not exist: {input_dir}")
    records: dict[EvidenceKind, EvidenceRecord] = {}
    for kind, filename in FILE_SPECS.items():
        path = input_dir / filename
        if not path.is_file():
            continue
        value: dict[str, Any] | list[dict[str, Any]]
        value = _read_csv(path) if path.suffix == ".csv" else _read_json(path)
        records[kind] = EvidenceRecord(kind=kind, path=path, sha256=_digest(path), value=value)
    return EvidenceBundle(records=records)
