from pathlib import Path

from modelcard_forge.domain.models import EvidenceBundle, EvidenceKind, EvidenceRecord
from modelcard_forge.domain.validation import evidence_findings


def record(kind: EvidenceKind) -> EvidenceRecord:
    return EvidenceRecord(kind=kind, path=Path("evidence.json"), sha256="a" * 64, value={})


def test_evidence_findings_marks_missing_as_unknown() -> None:
    findings = evidence_findings(
        EvidenceBundle(records={EvidenceKind.METRICS: record(EvidenceKind.METRICS)})
    )

    assert [finding.status for finding in findings] == ["verified", "unknown", "unknown", "unknown"]
    assert findings[0].sources[0].sha256 == "a" * 64
