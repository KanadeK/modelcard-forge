from pathlib import Path

from typer.testing import CliRunner

from modelcard_forge.cli import app

ROOT = Path(__file__).parents[2]
runner = CliRunner()


def test_complete_evidence_generates_all_export_formats(tmp_path: Path) -> None:
    result = runner.invoke(
        app, ["generate", str(ROOT / "examples" / "complete"), "-o", str(tmp_path)]
    )

    assert result.exit_code == 0
    markdown = (tmp_path / "model-card.md").read_text(encoding="utf-8")
    assert (tmp_path / "model-card.html").is_file()
    assert (tmp_path / "huggingface-readme.md").is_file()
    assert "accuracy: 0.92" in markdown
    assert "sha256:" in markdown
    assert "Fairness/bias assessment: unverified" not in markdown


def test_missing_bias_evidence_is_explicit_in_report(tmp_path: Path) -> None:
    result = runner.invoke(
        app, ["generate", str(ROOT / "examples" / "missing-bias"), "-o", str(tmp_path)]
    )

    assert result.exit_code == 0
    markdown = (tmp_path / "model-card.md").read_text(encoding="utf-8")
    assert "Fairness/bias assessment: unverified" in markdown
    assert "confusion matrix: unknown" in markdown


def test_invalid_evidence_fails_with_a_user_message(tmp_path: Path) -> None:
    bad = tmp_path / "bad"
    bad.mkdir()
    (bad / "metrics.json").write_text("[]", encoding="utf-8")

    result = runner.invoke(app, ["generate", str(bad), "-o", str(tmp_path / "out")])

    assert result.exit_code == 2
    assert "Evidence error:" in result.output
