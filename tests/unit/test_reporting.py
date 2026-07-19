from pathlib import Path

from modelcard_forge.domain.models import EvidenceBundle, EvidenceKind, EvidenceRecord
from modelcard_forge.domain.reporting import (
    limitation_findings,
    metric_findings,
    redact,
    risk_findings,
    scope_findings,
    slice_findings,
)


def metrics(value: dict[object, object]) -> EvidenceBundle:
    record = EvidenceRecord(
        kind=EvidenceKind.METRICS, path=Path("metrics.json"), sha256="b" * 64, value=value
    )
    return EvidenceBundle(records={EvidenceKind.METRICS: record})


def test_redact_handles_nested_secret_values() -> None:
    assert redact({"api_key": "unsafe", "nested": [{"token": "hidden", "ok": 1}]}) == {
        "api_key": "[REDACTED]",
        "nested": [{"token": "[REDACTED]", "ok": 1}],
    }


def test_metrics_are_provenanced_and_secrets_redacted() -> None:
    findings = metric_findings(metrics({"accuracy": 0.9, "secret_note": "value"}))

    assert findings[0].text == "accuracy: 0.9"
    assert findings[0].sources[0].sha256 == "b" * 64
    assert "value" not in " ".join(finding.text for finding in findings)


def test_missing_slices_are_unverified_and_become_risk() -> None:
    bundle = metrics({"accuracy": 0.9})

    assert slice_findings(bundle)[0].status == "unverified"
    assert risk_findings(bundle)[0].text.startswith("Risk: subgroup performance")


def test_slice_spread_is_descriptive_not_fairness_claim() -> None:
    findings = slice_findings(metrics({"slices": {"a": {"accuracy": 0.8}, "b": {"accuracy": 0.9}}}))

    assert (
        findings[-1].text
        == "Observed slice accuracy spread: 0.100; this is descriptive, not a fairness conclusion."
    )
    assert findings[-1].sources


def test_no_evidence_creates_unknown_scope_and_limitations() -> None:
    bundle = EvidenceBundle(records={})

    assert metric_findings(bundle)[0].status == "unknown"
    assert scope_findings(bundle)[0].status == "unknown"
    assert len(limitation_findings(bundle)) == 2
