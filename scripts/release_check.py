"""Verify release prerequisites without mutating history."""

from __future__ import annotations

import re
import subprocess
import sys
from pathlib import Path


def run(*args: str) -> str:
    return subprocess.run(args, check=True, capture_output=True, text=True).stdout.strip()


def main() -> None:
    if run("git", "status", "--porcelain"):
        raise SystemExit("release check requires a clean working tree")
    metadata = Path("pyproject.toml").read_text(encoding="utf-8")
    changelog = Path("CHANGELOG.md").read_text(encoding="utf-8")
    if 'version = "0.1.0"' not in metadata or "## v0.1.0" not in changelog:
        raise SystemExit("version metadata and changelog must both contain v0.1.0")
    if not list(Path("dist-release").glob("*")):
        raise SystemExit("dist-release is missing release artifacts")
    marker_parts = (
        "TO" + "DO",
        "FIX" + "ME",
        "Not" + "Implemented",
        "place" + "holder",
        "coming" + " soon",
        "lorem" + " ipsum",
    )
    forbidden = re.compile("|".join(marker_parts), re.I)
    for path in Path("src").rglob("*.py"):
        if forbidden.search(path.read_text(encoding="utf-8")):
            raise SystemExit(f"forbidden shell marker in {path}")
    authors = run("git", "log", "--format=%an <%ae>").splitlines()
    expected = run("git", "config", "user.name")
    if any(not author.startswith(expected + " <") for author in authors):
        raise SystemExit("a commit author does not match local GitHub identity")
    subprocess.run([sys.executable, "scripts/verify.py"], check=True)


if __name__ == "__main__":
    main()
