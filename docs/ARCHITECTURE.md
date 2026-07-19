# Architecture

`adapters/files.py` reads and hashes local evidence. `domain/` contains immutable
evidence, validation, and report-planning rules with no I/O. `services/generate.py`
coordinates a use case and passes a report plan to Jinja templates. `cli.py` is a thin
Typer entry point. This separation lets tests exercise core rules without a CLI or
network.
