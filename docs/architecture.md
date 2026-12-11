# Architecture — medical_prescription_parser

RxCare — prescription parser using Gemini vision with Indian drug-database verification. Streamlit UI (`.streamlit/`), Docker support, accuracy-test fixtures in `accuracy_test/`, plus CONTRIBUTING/PRIVACY docs at the root.

## Layout (top two levels, sensitive filenames omitted)

- `.gitignore`
- `.opencode/rules.md`
- `.streamlit/config.toml`
- `CONTRIBUTING.md`
- `Dockerfile`
- `LICENSE`
- `Makefile`
- `PRIVACY.md`
- `README.md`
- `accuracy_test/rx_00006.json`
- `accuracy_test/rx_00006.out.json`
- `accuracy_test/rx_00006.png`
- `accuracy_test/rx_00025.json`
- `accuracy_test/rx_00025.out.json`
- `accuracy_test/rx_00025.png`
- `accuracy_test/rx_00027.json`
- `accuracy_test/rx_00027.out.json`
- `accuracy_test/rx_00027.png`
- `accuracy_test/rx_00030.json`
- `accuracy_test/rx_00030.out.json`
- `accuracy_test/rx_00030.png`
- `accuracy_test/rx_local.jpg`
- `accuracy_test/rx_local.out.json`
- `api.py`
- `drug_info.py`
- `eval_accuracy.py`
- `genuine_scan_plan.md`
- `indian_db.py`
- `indian_medicine_db.csv`
- `keys.example.py`
- `migration.md`
- `package-lock.json`
- `package.json`
- `playwright.config.js`
- `prescription.py`
- `requirements.txt`
- `rx-prescription-app.html`
- `rxnorm.py`
- `styles.css`
- `tests/e2e-user.spec.js`
- `tests/test_normalize.py`
- `tests/website-full.spec.js`
- `tests/website.spec.js`
- `todo.md`
- `ui_plan.md`
- `vector_store.py`

## Entry points & shape

- Top-level entries: .github, .gitignore, .opencode, .streamlit, CONTRIBUTING.md, Dockerfile, LICENSE, Makefile, PRIVACY.md, README.md, accuracy_test, api.py, drug_info.py, eval_accuracy.py, genuine_scan_plan.md, indian_db.py, indian_medicine_db.csv, keys.example.py, migration.md, package-lock.json
- Languages (GitHub): Python, HTML, JavaScript, CSS, Makefile, Dockerfile
- Detected entry files: see layout above
- npm scripts (package.json): test
- Python deps: `requirements.txt` (15 packages listed in docs/getting-started.md)

## Where to look next

- Repo root README for the project's own narrative/history.
- Manifests named in getting-started.md for exact dependencies/commands.
