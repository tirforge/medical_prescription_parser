# Development — medical_prescription_parser

RxCare — prescription parser using Gemini vision with Indian drug-database verification. Streamlit UI (`.streamlit/`), Docker support, accuracy-test fixtures in `accuracy_test/`, plus CONTRIBUTING/PRIVACY docs at the root.

## Commands (from this repo's manifests)

- `npm run test` — `echo "Error: no test specified" && exit 1`
- install first: `npm install`
- Python deps (requirements.txt): `pip install -r requirements.txt`
- Docker: `docker build -t <name> . && docker run <name>` (adjust ports/env to the Dockerfile)
- Makefile targets: `make run-api`, `make run-streamlit`, `make stop-api`, `make stop-streamlit`, `make logs`, `make health`

## Editing

- Keep changes scoped; read the nearest README/manifest before editing a subsystem.
- Regenerate this docs folder when layout or run commands change (it mirrors the committed tree at generation time).
- Docker: Docker/compose files are present — prefer `docker compose up --build` where a compose file exists.
