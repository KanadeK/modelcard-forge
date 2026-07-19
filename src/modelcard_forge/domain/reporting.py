"""Convert evidence into intentionally conservative report findings."""

from __future__ import annotations

from collections.abc import Mapping
from typing import Any

from modelcard_forge.domain.models import EvidenceBundle, EvidenceKind, Finding

SENSITIVE_TERMS = ("token", "secret", "password", "api_key")


def redact(value: Any) -> Any:
    """Remove common credential-shaped metadata values before rendering."""
    if isinstance(value, Mapping):
        return {
            str(key): "[REDACTED]"
            if any(term in str(key).lower() for term in SENSITIVE_TERMS)
            else redact(item)
            for key, item in value.items()
        }
    if isinstance(value, list):
        return [redact(item) for item in value]
    return value


def metric_findings(bundle: EvidenceBundle) -> list[Finding]:
    record = bundle.get(EvidenceKind.METRICS)
    if record is None:
        return [
            Finding(
                text="Overall evaluation metrics: unknown (metrics.json not supplied)",
                status="unknown",
            )
        ]
    if not isinstance(record.value, Mapping):
        return [
            Finding(
                text="Overall evaluation metrics: unknown (invalid metrics shape)",
                status="unknown",
                sources=(record,),
            )
        ]
    findings: list[Finding] = []
    for key, value in redact(record.value).items():
        if key != "slices" and isinstance(value, (str, int, float, bool)):
            findings.append(Finding(text=f"{key}: {value}", status="reported", sources=(record,)))
    if not findings:
        findings.append(
            Finding(
                text="Overall evaluation metrics: unknown (no scalar metrics found)",
                status="unknown",
                sources=(record,),
            )
        )
    return findings


def slice_findings(bundle: EvidenceBundle) -> list[Finding]:
    record = bundle.get(EvidenceKind.METRICS)
    if (
        record is None
        or not isinstance(record.value, Mapping)
        or not isinstance(record.value.get("slices"), Mapping)
    ):
        return [
            Finding(
                text="Fairness/bias assessment: unverified (no evaluation slices supplied)",
                status="unverified",
            )
        ]
    slices = record.value["slices"]
    findings: list[Finding] = []
    accuracies: list[float] = []
    for name, values in slices.items():
        if isinstance(values, Mapping) and isinstance(values.get("accuracy"), (int, float)):
            accuracy = float(values["accuracy"])
            accuracies.append(accuracy)
            findings.append(
                Finding(
                    text=f"Slice {name} accuracy: {accuracy:.3f}",
                    status="reported",
                    sources=(record,),
                )
            )
    if not findings:
        return [
            Finding(
                text="Fairness/bias assessment: unverified (slices lack comparable accuracy)",
                status="unverified",
                sources=(record,),
            )
        ]
    if len(accuracies) > 1:
        spread = max(accuracies) - min(accuracies)
        findings.append(
            Finding(
                text=f"Observed slice accuracy spread: {spread:.3f}; this is descriptive, not a fairness conclusion.",
                status="reported",
                sources=(record,),
            )
        )
    return findings


def scope_findings(bundle: EvidenceBundle) -> list[Finding]:
    manifest = bundle.get(EvidenceKind.DATASET_MANIFEST)
    if manifest is None:
        return [
            Finding(
                text="Intended use and dataset scope: unknown (manifest not supplied)",
                status="unknown",
            )
        ]
    if not isinstance(manifest.value, Mapping):
        return [
            Finding(
                text="Intended use and dataset scope: unknown (invalid manifest shape)",
                status="unknown",
                sources=(manifest,),
            )
        ]
    data = redact(manifest.value)
    name = data.get("name", "unknown")
    purpose = data.get("purpose", "unknown")
    return [
        Finding(
            text=f"Dataset scope: {name}; declared purpose: {purpose}",
            status="reported",
            sources=(manifest,),
        )
    ]


def limitation_findings(bundle: EvidenceBundle) -> list[Finding]:
    findings: list[Finding] = []
    metrics = bundle.get(EvidenceKind.METRICS)
    matrix = bundle.get(EvidenceKind.CONFUSION_MATRIX)
    if metrics is None:
        findings.append(
            Finding(text="No supplied metrics support a performance claim.", status="unknown")
        )
    else:
        findings.append(
            Finding(
                text="Reported performance is limited to the supplied evaluation artifacts.",
                status="limited",
                sources=(metrics,),
            )
        )
    if matrix is None:
        findings.append(
            Finding(
                text="Error-type distribution is unknown because no confusion matrix was supplied.",
                status="unknown",
            )
        )
    else:
        findings.append(
            Finding(
                text="Confusion-matrix counts are supplied for error inspection.",
                status="reported",
                sources=(matrix,),
            )
        )
    return findings


def risk_findings(bundle: EvidenceBundle) -> list[Finding]:
    slices = slice_findings(bundle)
    if any(finding.status == "unverified" for finding in slices):
        return [
            Finding(
                text="Risk: subgroup performance has not been verified from supplied evidence.",
                status="unverified",
            )
        ]
    source = bundle.get(EvidenceKind.METRICS)
    return [
        Finding(
            text="Risk: slice differences require human review before deployment decisions.",
            status="review",
            sources=(source,) if source else (),
        )
    ]
