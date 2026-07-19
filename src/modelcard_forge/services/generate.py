"""Generate all supported report forms from a local evidence folder."""

from __future__ import annotations

from dataclasses import dataclass
from pathlib import Path

from jinja2 import Environment, FileSystemLoader, select_autoescape

from modelcard_forge.adapters.files import load_bundle
from modelcard_forge.domain.models import EvidenceBundle, Finding
from modelcard_forge.domain.reporting import (
    limitation_findings,
    metric_findings,
    risk_findings,
    scope_findings,
    slice_findings,
)
from modelcard_forge.domain.validation import evidence_findings


@dataclass(frozen=True)
class ReportResult:
    output_dir: Path
    files: tuple[Path, ...]
    bundle: EvidenceBundle


def _environment() -> Environment:
    template_dir = Path(__file__).parents[1] / "templates"
    return Environment(
        loader=FileSystemLoader(template_dir), autoescape=select_autoescape(["html"])
    )


def _render_context(bundle: EvidenceBundle) -> dict[str, list[Finding] | str]:
    return {
        "title": "Auditable Model Card",
        "evidence": evidence_findings(bundle),
        "metrics": metric_findings(bundle),
        "slices": slice_findings(bundle),
        "scope": scope_findings(bundle),
        "limitations": limitation_findings(bundle),
        "risks": risk_findings(bundle),
    }


def generate_report(input_dir: Path, output_dir: Path) -> ReportResult:
    """Read evidence once and render Markdown, HTML, and HF-compatible Markdown."""
    bundle = load_bundle(input_dir)
    output_dir.mkdir(parents=True, exist_ok=True)
    environment = _environment()
    context = _render_context(bundle)
    targets = {
        "model-card.md.j2": output_dir / "model-card.md",
        "model-card.html.j2": output_dir / "model-card.html",
        "huggingface-readme.md.j2": output_dir / "huggingface-readme.md",
    }
    files: list[Path] = []
    for template_name, target in targets.items():
        target.write_text(
            environment.get_template(template_name).render(**context), encoding="utf-8"
        )
        files.append(target)
    return ReportResult(output_dir=output_dir, files=tuple(files), bundle=bundle)
