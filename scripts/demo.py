"""Generate both committed offline demonstrations."""

from __future__ import annotations

import shutil
from pathlib import Path

from modelcard_forge.services.generate import generate_report


def main() -> None:
    destination = Path("examples/generated")
    if destination.exists():
        shutil.rmtree(destination)
    for name in ("complete", "missing-bias"):
        generate_report(Path("examples") / name, destination / name)


if __name__ == "__main__":
    main()
