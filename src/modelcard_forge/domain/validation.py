"""Conservative evidence validation."""

from __future__ import annotations

from modelcard_forge.domain.models import EvidenceBundle, EvidenceKind, Finding

REQUIRED_KINDS = tuple(EvidenceKind)


def evidence_findings(bundle: EvidenceBundle) -> list[Finding]:
    """State whether each expected artifact is present, never assuming absence is safe."""
    findings: list[Finding] = []
    for kind in REQUIRED_KINDS:
        record = bundle.get(kind)
        if record is None:
            findings.append(
                Finding(
                    text=f"{kind.value.replace('_', ' ')}: unknown (file not supplied)",
                    status="unknown",
                )
            )
        else:
            findings.append(
                Finding(
                    text=f"{kind.value.replace('_', ' ')}: verified",
                    status="verified",
                    sources=(record,),
                )
            )
    return findings
