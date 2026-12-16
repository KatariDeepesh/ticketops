# TicketOps

An NLP model that reads a support/IT ticket and predicts its **category** and **priority**,
run as a production ML service with the full MLOps lifecycle: versioned data, tracked
experiments, a model registry, quality-gated CI/CD, serving, monitoring and retraining.

> Status: v1 in progress (project skeleton).

## Roadmap

- **v1:** TF-IDF + logistic regression baseline, served by FastAPI, Docker image, CI with a Trivy gate.
- **v2:** DVC data and pipeline versioning, MLflow tracking and model registry, quality gate in CI.
- **v3:** DistilBERT fine-tune vs baseline, Helm + Argo CD deploy on the LaunchPad kind cluster,
  Prometheus metrics, Evidently drift reports, retraining workflow.

## Dataset

[Tobi-Bueck/customer-support-tickets](https://huggingface.co/datasets/Tobi-Bueck/customer-support-tickets)
on Hugging Face: synthetic IT/customer-support tickets (no real people or companies) with
`queue` and `priority` labels. Only the English tickets are used.
Licence: [CC BY-NC 4.0](https://creativecommons.org/licenses/by-nc/4.0/) (non-commercial use with attribution).
The dataset is downloaded at build time and is not stored in this repo.

## Project layout

```
ticketops/
├── ml/            # data preparation, training, evaluation
├── tests/         # pytest tests
├── data/          # downloaded and processed data (git-ignored, DVC in v2)
├── models/        # trained models (git-ignored)
├── pyproject.toml # ruff and pytest settings
├── requirements.txt       # service runtime dependencies
└── requirements-dev.txt   # + training, test and lint tools
```

## Local setup

```bash
python3 -m venv .venv
source .venv/bin/activate
pip install -r requirements-dev.txt
ruff check . && ruff format --check . && python -m pytest -v
```

## Licence

Code: MIT (see [LICENSE](LICENSE)). Dataset: CC BY-NC 4.0, by its author.
