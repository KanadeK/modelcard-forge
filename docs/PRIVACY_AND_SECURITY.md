# Privacy and security

ModelCard Forge reads only paths passed to the CLI and never sends them over the
network. The provenance ledger includes paths and hashes, which may themselves be
sensitive; store generated reports accordingly. Metadata keys containing `token`,
`secret`, `password`, or `api_key` are redacted. The tool cannot detect secrets hidden
inside free text, so do not place them in evidence files.
