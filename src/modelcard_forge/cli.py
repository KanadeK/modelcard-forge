"""Typer command-line interface."""

from __future__ import annotations

from pathlib import Path

import typer

from modelcard_forge.adapters.files import EvidenceParseError
from modelcard_forge.services.generate import generate_report

app = typer.Typer(
    help="Forge auditable model cards from local experiment evidence.", no_args_is_help=True
)


@app.callback()
def main() -> None:
    """Generate reports only from supplied local evidence."""


@app.command()
def generate(
    input_dir: Path = typer.Argument(..., exists=True, file_okay=False, readable=True),
    output_dir: Path = typer.Option(..., "--output", "-o", file_okay=False),
) -> None:
    """Generate Markdown, HTML, and a Hugging Face README fragment."""
    try:
        result = generate_report(input_dir, output_dir)
    except (EvidenceParseError, FileNotFoundError) as error:
        typer.echo(f"Evidence error: {error}", err=True)
        raise typer.Exit(code=2) from error
    typer.echo("Generated " + ", ".join(str(path) for path in result.files))


if __name__ == "__main__":
    app()
