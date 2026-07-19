---
library_name: modelcard-forge
---

# Auditable Model Card

## Evidence status
- **verified** — metrics: verified (`examples\complete\metrics.json`, `sha256:a231c433d4fdbbd7b040b838b568deb4a6392ad2d96a3492a43f6f7316a6a84a`)
- **verified** — dataset manifest: verified (`examples\complete\dataset_manifest.json`, `sha256:855828e2b5127860d6e5bd01e94e05e2274ca9efbef907ac22b98da063e2287f`)
- **verified** — confusion matrix: verified (`examples\complete\confusion_matrix.csv`, `sha256:bdd1f45d40322bb7178989d67e5175036d247b254b64fd9756d55738b1fc4af3`)
- **verified** — version: verified (`examples\complete\version.json`, `sha256:59e27d030c39e42877e3f2d543f4f07a378cc94492437622802369edc020c7db`)


## Evaluation results
- **reported** — accuracy: 0.92 (`examples\complete\metrics.json`, `sha256:a231c433d4fdbbd7b040b838b568deb4a6392ad2d96a3492a43f6f7316a6a84a`)
- **reported** — f1: 0.9 (`examples\complete\metrics.json`, `sha256:a231c433d4fdbbd7b040b838b568deb4a6392ad2d96a3492a43f6f7316a6a84a`)


## Evaluation slices
- **reported** — Slice region_a accuracy: 0.940 (`examples\complete\metrics.json`, `sha256:a231c433d4fdbbd7b040b838b568deb4a6392ad2d96a3492a43f6f7316a6a84a`)
- **reported** — Slice region_b accuracy: 0.880 (`examples\complete\metrics.json`, `sha256:a231c433d4fdbbd7b040b838b568deb4a6392ad2d96a3492a43f6f7316a6a84a`)
- **reported** — Observed slice accuracy spread: 0.060; this is descriptive, not a fairness conclusion. (`examples\complete\metrics.json`, `sha256:a231c433d4fdbbd7b040b838b568deb4a6392ad2d96a3492a43f6f7316a6a84a`)


## Intended use and scope
- **reported** — Dataset scope: Synthetic Support Tickets; declared purpose: offline binary classification demonstration (`examples\complete\dataset_manifest.json`, `sha256:855828e2b5127860d6e5bd01e94e05e2274ca9efbef907ac22b98da063e2287f`)


## Limitations
- **limited** — Reported performance is limited to the supplied evaluation artifacts. (`examples\complete\metrics.json`, `sha256:a231c433d4fdbbd7b040b838b568deb4a6392ad2d96a3492a43f6f7316a6a84a`)
- **reported** — Confusion-matrix counts are supplied for error inspection. (`examples\complete\confusion_matrix.csv`, `sha256:bdd1f45d40322bb7178989d67e5175036d247b254b64fd9756d55738b1fc4af3`)


## Risks and review items
- **review** — Risk: slice differences require human review before deployment decisions. (`examples\complete\metrics.json`, `sha256:a231c433d4fdbbd7b040b838b568deb4a6392ad2d96a3492a43f6f7316a6a84a`)
