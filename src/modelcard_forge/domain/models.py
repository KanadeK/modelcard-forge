"""Domain types with explicit provenance."""

from __future__ import annotations

from enum import StrEnum
from pathlib import Path
from typing import Any

from pydantic import BaseModel, ConfigDict, Field


class EvidenceKind(StrEnum):
    METRICS = "metrics"
    DATASET_MANIFEST = "dataset_manifest"
    CONFUSION_MATRIX = "confusion_matrix"
    VERSION = "version"


class EvidenceRecord(BaseModel):
    """A parsed artifact with a digest that can be cited by any conclusion."""

    model_config = ConfigDict(frozen=True)

    kind: EvidenceKind
    path: Path
    sha256: str = Field(pattern=r"^[0-9a-f]{64}$")
    value: dict[str, Any] | list[dict[str, Any]]


class EvidenceBundle(BaseModel):
    """All evidence known to one generation request."""

    model_config = ConfigDict(frozen=True)

    records: dict[EvidenceKind, EvidenceRecord]

    def get(self, kind: EvidenceKind) -> EvidenceRecord | None:
        return self.records.get(kind)


class Finding(BaseModel):
    """A report statement and the evidence that justifies it."""

    model_config = ConfigDict(frozen=True)

    text: str
    status: str
    sources: tuple[EvidenceRecord, ...] = ()
