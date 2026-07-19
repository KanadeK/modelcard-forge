"""Build, stage, checksum, and smoke-test the distributable package."""

from __future__ import annotations

import hashlib
import shutil
import subprocess
import sys
import tempfile
from pathlib import Path


def digest(path: Path) -> str:
    return hashlib.sha256(path.read_bytes()).hexdigest()


def main() -> None:
    subprocess.run([sys.executable, "-m", "build"], check=True)
    release = Path("dist-release")
    if release.exists():
        shutil.rmtree(release)
    release.mkdir()
    for artifact in Path("dist").glob("*"):
        shutil.copy2(artifact, release / artifact.name)
    wheel = next(release.glob("*.whl"))
    with tempfile.TemporaryDirectory() as temp:
        subprocess.run([sys.executable, "-m", "venv", f"{temp}/venv"], check=True)
        executable = (
            Path(temp)
            / "venv"
            / ("Scripts/python.exe" if sys.platform == "win32" else "bin/python")
        )
        subprocess.run(
            [str(executable), "-m", "pip", "install", str(wheel.resolve())], check=True
        )
        subprocess.run(
            [str(executable), "-m", "modelcard_forge.cli", "--help"],
            check=True,
            stdout=subprocess.DEVNULL,
        )
    lines = [f"{digest(path)}  {path.name}" for path in sorted(release.glob("*"))]
    (release / "SHA256SUMS.txt").write_text("\n".join(lines) + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
