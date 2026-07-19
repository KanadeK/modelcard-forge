# Public repository sample scan

Scan date: 2026-07-19. Searches executed as authenticated user `KanadeK`:
`"ModelCard Forge" in:name`, `modelcard-forge in:name`, and `model card` (GitHub public
repository search, sorted by stars). The two exact-name/slug queries returned no results.

| Repository | Stars | Updated (UTC) | Main function | Overlap |
|---|---:|---|---|---|
| [tensorflow/model-card-toolkit](https://github.com/tensorflow/model-card-toolkit) | 453 | 2026-07-11 | Automates model-card generation | Closest: reporting; Forge adds path+hash evidence ledger |
| [ivylee/model-cards-and-datasheets](https://github.com/ivylee/model-cards-and-datasheets) | 85 | 2026-07-18 | Collection of cards and datasheets | Reference material, not evidence ingestion |
| [opendilab/huggingface_ding](https://github.com/opendilab/huggingface_ding) | 72 | 2026-06-26 | Hub model push with auto-created cards | Hub workflow, not local audit report |
| [coalition-for-health-ai/mc-schema](https://github.com/coalition-for-health-ai/mc-schema) | 32 | 2026-06-21 | Applied model-card schema | Schema focus; no local generation ledger |
| [huggingface/model_card](https://github.com/huggingface/model_card) | 30 | 2024-11-09 | Model-card resources | Resource/template focus |
| [jacopotagliabue/dag-card-is-the-new-model-card](https://github.com/jacopotagliabue/dag-card-is-the-new-model-card) | 29 | 2026-03-29 | Generates DAG cards from Metaflow | DAG documentation rather than ML evidence |
| [bigscience-workshop/model_card](https://github.com/bigscience-workshop/model_card) | 26 | 2026-01-18 | Model-card material | Card content, not auditable synthesis |
| [butchland/model-card-generator](https://github.com/butchland/model-card-generator) | 8 | 2025-11-14 | Model-card generator | Adjacent generation; Forge enforces unknown evidence |
| [soumya997/model-card-generator](https://github.com/soumya997/model-card-generator) | 3 | 2025-10-02 | Model-card generator | Template-oriented overlap |
| [GoogleCloudPlatform/vertex-ai-samples](https://github.com/GoogleCloudPlatform/vertex-ai-samples) | 2,900+ | 2026-07-18 | Vertex AI samples including governance examples | Platform samples, not portable local tool |

The scan shows adjacent active work, chiefly TensorFlow Model Card Toolkit, but not an
active same-name or highly isomorphic repository. The MVP is deliberately narrowed to
offline evidence ingestion, conservative unknown handling, and conclusion-level path
plus SHA-256 provenance rather than a broad general-purpose model-card platform.
