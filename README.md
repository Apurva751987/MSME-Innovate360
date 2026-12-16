# MSME Innovate360

**Explainable innovation readiness assessment and improvement planning for small and medium enterprises**

![Python 3.12](https://img.shields.io/badge/Python-3.12-3776AB)
![Version 0.1.1](https://img.shields.io/badge/version-0.1.1-blue)
[![DOI](https://zenodo.org/badge/DOI/10.5281/zenodo.25237581.svg)](https://doi.org/10.5281/zenodo.25237581)
![Research prototype](https://img.shields.io/badge/status-research%20prototype-orange)

MSME Innovate360 integrates an original 24-criterion, eight-dimension capability instrument with deterministic multi-criteria scoring, local NLP evidence retrieval, scenario sensitivity analysis and a structured improvement roadmap. It is intended for facilitated self-assessment and exploratory management research, especially in resource-constrained Indian enterprises.

**Status:** Functional research prototype with 41/41 passing unit and API tests, successful local Windows and GitHub Actions browser smoke testing, and a verified Docker image build. Not externally validated, independently audited, certified, or demonstrated to improve business performance. Supervised, non-consequential pilot use is recommended until field and security validation are completed.

## Quick start

Requires Python 3.12. No external AI API, API key, database or proprietary dataset.

```bash
python -m venv .venv
# Linux/macOS
source .venv/bin/activate
# Windows PowerShell alternative: .venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
python -m uvicorn innovate360.app:app --host 127.0.0.1 --port 8000 --no-access-log
```

Open http://127.0.0.1:8000. Click **Load synthetic case**, then **Calculate assessment**. Enter your own anonymized enterprise identifier, score each criterion against its anchored rubric, and identify review status and supporting reference. Export input JSON, report JSON or the action CSV. Printing the report allows PDF output through the browser. No input persists on the server; export the input before closing the browser.

### Docker (deployment recipe)

```bash
docker build -t msme-innovate360:0.1.1 .
docker run --rm -p 127.0.0.1:8000:8000 msme-innovate360:0.1.1
```

The Docker image was successfully built through GitHub Actions. Container runtime behaviour in a production environment has not yet been validated. Follow the deployment and security checklist before using enterprise information.

## What it does

* Eight dimensions: strategy and leadership, innovation process, customer and market, digital and data, operations and quality, people and capabilities, resources and finance, risk and sustainability.
* Twenty-four original, criterion-specific 0â€“4 maturity anchors; an explicit unknown rating distinct from zero.
* Equal-weight baseline and two alternative strategic weight profiles.
* Observed-data readiness estimate, rating coverage, reviewer-confirmed coverage, missing-data bounds and unreviewed-data bounds.
* Local TF-IDF vectorization and cosine similarity suggest criteria relevant to evidence excerpts. **Retrieval does not assign ratings, determine truth, or validate documentation.**
* Ordered improvement actions with accountable roles, suggested KPIs, qualitative effort and review status.
* Audit-friendly input hash, versioned framework, scenario comparison, JSON/CSV export, responsive web interface, REST API and local CLI.

## Research objective

How can a transparent, evidence-aware assessment help resource-constrained MSMEs prioritize innovation capability improvements? A planned research design compares the original structured instrument, independent human assessments and AI-assisted evidence retrieval for agreement, traceability, completion time and usability. Detailed pilot protocol: [RESEARCH.md](docs/RESEARCH.md).

The instrument draws inspiration from the OECD/Eurostat Oslo Manual, European Digital Innovation Hubs digital maturity framework, and India's ZED assessment concepts. It is **not** an official implementation of any of those frameworks. All anchors, scores, weights and recommendations are original proposed design choices. See [methodology and construct mapping](docs/METHODOLOGY.md).

## Reproduce example and tests

```bash
python -m pip install -r requirements-dev.txt
python -m innovate360 examples/synthetic_assessment.json --output example-report.json
python -m unittest discover -s tests -v
python -m tests.evaluate
```

|Check|Observed result|
|-|-:|
|Unit / API tests|41 passed|
|Browser smoke test (Windows, user-reported)|Passed on 15 December 2026 after responsive CSS correction|
|Synthetic positive retrieval items|24|
|Top-1 and top-3 expected criterion matches|24/24 each|
|Synthetic unrelated inputs correctly abstained|3/4|
|Synthetic example assessment|41.3/100, 95.8% rated coverage|
|Synthetic example reviewer-confirmed coverage|33.3%|

These deliberately authored diagnostic examples use vocabulary close to the instrument; they are not held-out independent cases. The one false match on unrelated text is retained in the results. Do not cite the 24/24 result as real-world accuracy. See [evaluation log](docs/test_log.txt) and [retrieval evaluation](docs/retrieval_evaluation.json) for every case. An additional authored paraphrase stress test documented in the research monograph yielded 4/24 top-1 and 6/24 top-3 intended-label matches, and 5/8 negative abstentions; it highlights limited lexical generalization, not field accuracy. Docker execution, external security assessment, and independent validation remain pending. GitHub Actions successfully completed core unit and API testing, synthetic research evaluation, Docker image building, Chromium browser testing and screenshot artifact generation on 15 December 2026.

## Automated browser validation

On 15 December 2026, the local project operator reported a successful Playwright 1.66.0 / Chromium run on Windows PowerShell 5.1 with Python 3.12.10, after correcting an initial mobile horizontal-overflow failure. The original assertion and test script were retained. The run covered desktop (1440 Ã— 1000), mobile (390 Ã— 844), all 24 criteria, the synthetic example (41.3/100 and 95.8% coverage), evidence matching, JSON download, stale-result prevention, recalculation and absence of uncaught page errors. See [browser test evidence](docs/BROWSER_VALIDATION.md).

To reproduce on Windows, keep the Uvicorn server running in one terminal and run the following in a second terminal from the project root:

```powershell
py -3.12 -m pip install playwright
py -3.12 -m playwright install chromium
$env:I360_TEST_URL="http://127.0.0.1:8000"
py -3.12 tests/browser_smoke.py
```

The script generates `docs/dashboard.png`, `docs/example-report.png`, and `docs/mobile.png` using fictional data. The success message confirms the tested workflow, not cross-browser coverage, accessibility, performance, security or field validity. Version 0.1.1 successfully passed repeat browser smoke testing on Windows and GitHub Actions, confirming the responsive interface and defined application workflows.

## Research materials

* [Thesis-style research monograph (PDF)](research/MSME_Innovate360_Research_Monograph.pdf): theoretical framing, instrument specification, software verification, synthetic experiments and prospective field validation.
* [Supplementary reproducibility package](research/MSME_Innovate360_Research_Replication.zip): analysis script, authored cases and outputs, and core test log.

The monograph is a research dossier, not an awarded PhD thesis or peer-reviewed publication. Verify candidate attribution and disclose AI assistance before public release.

## API

Interactive OpenAPI documentation is available at `/docs` on the running server.

* `GET /health`: service status and framework version
* `GET /api/framework`: questions, anchors, scenarios and source references
* `POST /api/assess`: assessment JSON to score and priorities
* `POST /api/match`: evidence text to criterion suggestions

Example:

```bash
curl -X POST http://127.0.0.1:8000/api/assess \
  -H 'Content-Type: application/json' \
  --data-binary @examples/synthetic_assessment.json
```

Unknown and incomplete ratings are accepted; the overall estimate is withheld below documented coverage requirements. See `examples/` for exact input and output schema examples.

## Repository layout

```
innovate360/             framework, deterministic engine, retrieval, REST API, web UI
tests/                   unit/API tests, synthetic evaluation, optional browser smoke
examples/                fictional input and reference output
docs/                    methodology, validation protocol, deployment and evaluation
research/                research monograph and supplementary reproducibility archive
.github/workflows/       automated test and container build configuration
Dockerfile               container recipe
```

## Contributing and attribution

Contributions welcome: independent anonymized pilot evidence, better reviewer agreement procedures, multilingual retrieval, test coverage, security review and usability studies. Do not upload actual company documents or credentials. Before citing or publishing this work, confirm contributor attribution, disclose AI-assisted development, and record the version evaluated. See [CONTRIBUTING.md](CONTRIBUTING.md). No institution, ministry or certification body is represented as an endorser.



## Release validation



MSME Innovate360 v0.1.1 successfully completed

automated verification on 15 December 2026.



- Windows local testing: 41/41 tests passed

- GitHub Actions CI: Passed

- Synthetic research evaluation: Passed

- Docker image build: Passed

- Automated Chromium browser smoke testing: Passed

- Desktop and mobile screenshots: Generated

- Empirical MSME field validation: Pending




## Live Interactive Demonstration

[Launch MSME Innovate360](https://msme-innovate360.onrender.com)

Public research prototype. Use synthetic data only.
