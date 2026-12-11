# Getting started — medical_prescription_parser

RxCare — prescription parser using Gemini vision with Indian drug-database verification. Streamlit UI (`.streamlit/`), Docker support, accuracy-test fixtures in `accuracy_test/`, plus CONTRIBUTING/PRIVACY docs at the root.

## Prerequisites (detected from this repo)

- Languages: Python, HTML, JavaScript, CSS, Makefile, Dockerfile
- Manifests present: /Dockerfile, /Makefile, /package.json, /requirements.txt
- Python packages (requirements.txt): streamlit, pandas, numpy, pydantic, python-dotenv, requests, langchain, langchain-core, langchain-google-genai, Pillow, preocr, streamlit-paste-button, fpdf2, fastapi, uvicorn

## Install & run

- `npm run test` — `echo "Error: no test specified" && exit 1`
- install first: `npm install`
- Python deps (requirements.txt): `pip install -r requirements.txt`
- Docker: `docker build -t <name> . && docker run <name>` (adjust ports/env to the Dockerfile)
- Makefile targets: `make run-api`, `make run-streamlit`, `make stop-api`, `make stop-streamlit`, `make logs`, `make health`

## Configuration (variable names only, from the repo's own template)

- No `.env.example`/config template detected — check the repo README for configuration.

Copy the template (e.g. `.env.example` → `.env.local`) and fill in your own
values locally. Never commit real secrets.
