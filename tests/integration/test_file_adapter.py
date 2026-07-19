import json
from pathlib import Path

import pytest

from modelcard_forge.adapters.files import EvidenceParseError, load_bundle
from modelcard_forge.domain.models import EvidenceKind


def test_load_bundle_parses_files_and_hashes_them(tmp_path: Path) -> None:
    (tmp_path / "metrics.json").write_text(json.dumps({"accuracy": 0.5}), encoding="utf-8")
    (tmp_path / "confusion_matrix.csv").write_text(
        "actual,predicted,count\na,b,1\n", encoding="utf-8"
    )

    bundle = load_bundle(tmp_path)

    assert bundle.get(EvidenceKind.METRICS).value == {"accuracy": 0.5}  # type: ignore[union-attr]
    assert bundle.get(EvidenceKind.CONFUSION_MATRIX).value == [
        {"actual": "a", "predicted": "b", "count": "1"}
    ]  # type: ignore[union-attr]
    assert len(bundle.get(EvidenceKind.METRICS).sha256) == 64  # type: ignore[union-attr]


def test_load_bundle_rejects_invalid_json(tmp_path: Path) -> None:
    (tmp_path / "metrics.json").write_text("{bad", encoding="utf-8")

    with pytest.raises(EvidenceParseError, match="cannot parse JSON"):
        load_bundle(tmp_path)


def test_load_bundle_rejects_empty_csv(tmp_path: Path) -> None:
    (tmp_path / "confusion_matrix.csv").write_text("actual,predicted,count\n", encoding="utf-8")

    with pytest.raises(EvidenceParseError, match="no data rows"):
        load_bundle(tmp_path)
