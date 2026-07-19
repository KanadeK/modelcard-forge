---
library_name: modelcard-forge
---

# Auditable Model Card

## Evidence status
- **verified** — metrics: verified (`examples\missing-bias\metrics.json`, `sha256:812e654268359c1ca15a62f9326233edef54c83d89435ecaa5e065bb5cedced4`)
- **verified** — dataset manifest: verified (`examples\missing-bias\dataset_manifest.json`, `sha256:48fd430e4e6a39730eebe1863b7efd896c8bd8345e9173581eaea6b9a87ccdf8`)
- **unknown** — confusion matrix: unknown (file not supplied)
- **verified** — version: verified (`examples\missing-bias\version.json`, `sha256:73111247e39d4c7a8e0a48c0a9574a3a4508d02f4f2de36bbae942f0dca6896f`)


## Evaluation results
- **reported** — accuracy: 0.81 (`examples\missing-bias\metrics.json`, `sha256:812e654268359c1ca15a62f9326233edef54c83d89435ecaa5e065bb5cedced4`)
- **reported** — f1: 0.77 (`examples\missing-bias\metrics.json`, `sha256:812e654268359c1ca15a62f9326233edef54c83d89435ecaa5e065bb5cedced4`)


## Evaluation slices
- **unverified** — Fairness/bias assessment: unverified (no evaluation slices supplied)


## Intended use and scope
- **reported** — Dataset scope: Synthetic Incomplete Evaluation; declared purpose: missing-evidence demonstration (`examples\missing-bias\dataset_manifest.json`, `sha256:48fd430e4e6a39730eebe1863b7efd896c8bd8345e9173581eaea6b9a87ccdf8`)


## Limitations
- **limited** — Reported performance is limited to the supplied evaluation artifacts. (`examples\missing-bias\metrics.json`, `sha256:812e654268359c1ca15a62f9326233edef54c83d89435ecaa5e065bb5cedced4`)
- **unknown** — Error-type distribution is unknown because no confusion matrix was supplied.


## Risks and review items
- **unverified** — Risk: subgroup performance has not been verified from supplied evidence.
