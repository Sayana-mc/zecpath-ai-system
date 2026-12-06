# ZecPath AI Hiring System

**ZecPath** is a local-first, AI-assisted resume screening, multi-round candidate evaluation, and hiring decision-support platform built with **FastAPI**, **SQLite**, **local NLP/rule-based scoring engines**, and a **Vanilla JS Recruiter Workspace**.

> **Human-in-the-Loop Policy:** Automated candidate rejection is disabled. Consequential hiring recommendations (`SELECTED`, `HOLD_REVIEW`, `REJECTED`) require authenticated recruiter review (`APPROVED`, `OVERRIDDEN`, or `REJECTED`) with an immutable audit trail.

---

## Table of Contents
1. [Project Overview](#project-overview)
2. [Key Features & Implementation Status](#key-features--implementation-status)
3. [System Architecture](#system-architecture)
4. [Technology Stack](#technology-stack)
5. [Folder Structure](#folder-structure)
6. [Installation & Setup](#installation--setup)
7. [API Documentation](#api-documentation)
8. [Testing](#testing)
9. [Usage Workflow](#usage-workflow)
10. [Documentation Index](#documentation-index)

---

## Project Overview

Traditional recruitment pipelines fragment candidate evidence across disconnected ATS tools, screening sheets, and interview notes—often penalizing uncompleted stages as `0` and leaving hiring decisions unexplained. ZecPath unifies the evaluation lifecycle into a single auditable backend and recruiter workspace:

- Extracts structured resume profiles (`TXT`, `DOCX`, and text-based `PDF` up to `5 MiB`).
- Computes transparent, evidence-backed 4-factor ATS scores and mandatory eligibility checks.
- Supports structured screening, HR interview, technical interview, and static AST-based machine-test evaluations.
- Aggregates multi-round scores using configurable role weights with non-punitive missing-stage renormalization (`exclude_and_renormalize`).
- Generates explainable final recommendations, 14-section Hiring Intelligence Reports (`JSON`, `HTML`, `Markdown`, `PDF 1.4`), and tamper-evident SHA-256 audit logs.

---

## Key Features & Implementation Status

### Implemented & Verified
- **Recruiter Workspace (`static/index.html`):** Single-page dashboard with 6 tabs (`ATS & Openings`, `Cross-Round`, `Recommendation`, `Hiring Report`, `Optimization`, `Governance`), cookie-backed authentication, and live observability metrics.
- **Resume Upload & Parsing:** Asynchronous `202 Accepted` upload (`POST /api/v1/resumes/upload`) backed by `processing_jobs`, extracting sections, skills, experience, and education.
- **4-Factor ATS Scoring (`src/ats_scoring_engine.py`):** Weighted formula (`0.40 * Skills + 0.25 * Semantic + 0.20 * Experience + 0.15 * Education`) with whole-word skill matching and snippet evidence.
- **Eligibility Gate (`src/eligibility.py`):** Evaluates mandatory skills, experience, and education (`ELIGIBLE`, `REVIEW_REQUIRED`, `REJECTED`).
- **Multi-Round Assessments (API-Driven):** Screening (`src/screening_pipeline.py`), HR Interview (`src/hr_interview_pipeline.py`), Technical Interview (`src/technical_interview_engine.py`), and Machine Test (`src/machine_test_engine.py`), plus non-punitive behavioral and integrity review flags.
- **Cross-Round Aggregation (`src/cross_round_scoring_engine.py`):** Configurable role weights (`role_weight_configurations`), `exclude_and_renormalize` for missing stages, and SHA-256 `input_fingerprint` duplicate prevention.
- **Final Recommendation & Human Review (`src/final_recommendation_engine.py`):** Threshold-based classification with mandatory eligibility override, confidence scoring (`50%` coverage + `30%` evidence + `20%` consistency), and `recommendation_decision_history` logging.
- **Hiring Intelligence Reports (`src/hiring_intelligence_report_generator.py`):** 14-section executive reports exported in `JSON`, `HTML`, `Markdown`, and `PDF 1.4`.
- **Security, RBAC & Observability:** PBKDF2-SHA256 authentication, HTTP-only session cookies, HTTP Basic API support, 4 RBAC roles, tenant isolation (`403`), SHA-256 hash-chained `audit_events` (`/api/v1/audit/verify`), and `ObservabilityASGIMiddleware` (P50/P95 latency, error rates, alerts).

### Prototype Boundaries (Partial Implementations)
- **Candidate Assessment Interfaces:** Screening, HR, Technical, and Machine Test workflows are fully implemented as REST APIs (`/api/v1/*`, `/docs`), while `static/index.html` serves the recruiter workspace only (no standalone candidate portal UI).
- **Machine-Test Evaluation:** `src/machine_test_engine.py` inspects submitted code using Python `ast` and static rubric heuristics rather than executing untrusted code inside an isolated container or micro-VM.
- **Persistence & Benchmark Scope:** Uses single-node SQLite (`data/zecpath.sqlite3`) and a 12-case synthetic validation dataset for threshold optimization.

### Planned Production Enhancements
- PostgreSQL connection pooling and distributed task workers (Redis + Celery/RQ).
- Ephemeral container/micro-VM sandbox for live code execution.
- Candidate-facing interactive screening/interview portal.
- External SSO/MFA, TLS termination, and real-world fairness calibration.

---

## System Architecture

```text
Browser (static/index.html) / Swagger (/docs) / REST Clients
                         │  HTTP (Cookie / Basic Auth)
                         ▼
      FastAPI Application (src/main.py + src/api.py)
      ├── ObservabilityASGIMiddleware (P50/P95 latency, JSONL telemetry)
      ├── Auth & RBAC (src/auth.py, src/security_governance.py)
      └── Domain Engines (src/* + modules/*)
            ├── Resume Parsing & ATS (modules/resume_parsing, modules/ats)
            ├── Screening & Interviews (modules/screening, modules/hr_interview, modules/technical_interview)
            ├── Machine Test & Safeguards (modules/machine_test, behavioral/integrity engines)
            └── Aggregation, Recommendation & Reporting (modules/cross_round, modules/recommendation)
                         │
                         ▼
      SQLite Persistence (src/database.py -> data/zecpath.sqlite3)
```

---

## Technology Stack

- **Backend:** Python 3.12, FastAPI, Uvicorn, Pydantic
- **Database:** SQLite (`data/zecpath.sqlite3`, configurable via `ZECPATH_DB_PATH`)
- **Frontend:** Vanilla HTML5, CSS3, JavaScript (`static/index.html`)
- **AI / Scoring:** Local sentence-embedding similarity (with deterministic fallback), regex/dictionary NLP extraction, Python `ast` static code analysis, and weighted rubric engines
- **Testing & Automation:** `pytest`, `unittest`, Playwright (headless Chrome E2E verification)

---

## Folder Structure

```text
zecpath-ai-system/
├── src/                        # FastAPI entrypoint, 125 REST routes, auth, DB, observability & core engines
├── modules/                    # Feature-based domain modules
│   ├── resume_parsing/         # segmentation, skills, experience, education
│   ├── ats/                    # semantic_matching, scoring, fairness
│   ├── screening/              # speech_to_text, intent_understanding, scoring, behavioral_analysis,
│   │                           # report_generator, conversation_flow, edge_case_handling, pipeline
│   ├── hr_interview/           # engine, scoring
│   ├── technical_interview/    # scoring
│   ├── machine_test/           # evaluator
│   ├── cross_round/            # aggregation
│   ├── recommendation/         # decision
│   ├── observability_monitor/  # telemetry & alert monitoring tests
│   ├── demo_dataset_builder/   # synthetic demo dataset builder
│   ├── walkthrough_review/     # end-to-end synthetic pipeline runner
│   └── feature_polish/         # scoring & report validation polish
├── static/                     # Recruiter workspace web UI (index.html)
├── ats_engine/                 # Standalone ATS scorer package
├── utils/                      # Shared logging utilities
├── demo_data/                  # Synthetic jobs, candidate profiles, resumes & interview fixtures
├── datasets/                   # Evaluation datasets
├── docs/                       # Documentation index, architecture, guides, reports, schemas & screenshots
├── presentation/               # Executive slide deck (.pptx) & architecture diagrams
├── postman/                    # Postman collection & local environment template
├── scripts/                    # Seeding, E2E verification, diagram & presentation builders
└── tests/                      # Automated unit, API & integration test suite
```

---

## Installation & Setup

### Prerequisites
- Python `3.12+`

### 1. Install Dependencies
```powershell
pip install -r requirements.txt
```

### 2. Initialize Recruiter Credentials & Demo Dataset
```powershell
python -m src.create_recruiter
python -m src.init_demo_data
```

### 3. Start the Application
```powershell
python -m uvicorn src.main:app --host 127.0.0.1 --port 8000
```
- **Recruiter Workspace:** `http://127.0.0.1:8000/`
- **Swagger / OpenAPI:** `http://127.0.0.1:8000/docs`
- **Health Check:** `http://127.0.0.1:8000/api/v1/health`

*(Optional: set `ZECPATH_DB_PATH` to target an isolated SQLite file.)*

---

## API Documentation

FastAPI exposes **125 `/api/v1/*` routes** with interactive Swagger documentation at `/docs`:

- **Auth & Health:** `POST/GET/DELETE /api/v1/auth/session`, `GET /api/v1/health`
- **Openings & Candidates:** `/api/v1/openings*`, `/api/v1/candidates*`
- **Resume & ATS:** `POST /api/v1/resumes/upload` (`202`), `GET /api/v1/jobs/{job_id}`, `POST /api/v1/ats/score`, `POST /api/v1/ats/shortlist`
- **Eligibility & Screening:** `/api/v1/openings/{opening_id}/eligibility-config`, `POST /api/v1/candidates/{candidate_id}/eligibility/evaluate`, `/api/v1/screening/*`
- **Interviews & Machine Test:** `/api/v1/hr-interviews*`, `/api/v1/technical-interviews*`, `/api/v1/machine-tests/assignments*`
- **Cross-Round, Decisions & Reports:** `POST /api/v1/candidates/{candidate_id}/cross-round-evaluation`, `POST /api/v1/candidates/{candidate_id}/final-recommendation`, `POST /api/v1/final-recommendations/{recommendation_id}/decision`, `POST/GET /api/v1/candidates/{candidate_id}/hiring-intelligence-report*` (`/html`, `/markdown`, `/pdf`)
- **Governance, Optimization & Monitoring:** `/api/v1/audit/events`, `/api/v1/audit/verify`, `/api/v1/governance/*`, `/api/v1/optimization/*`, `/api/v1/monitoring/*`

See [API Documentation](docs/architecture/api_documentation.md) and the [Postman Collection](postman/ZecPath%20Recruiter%20API.postman_collection.json).

---

## Testing

Run the feature module suites and core engine tests:
```powershell
python -m pytest modules/ tests/test_ats_scoring_engine.py tests/test_schemas.py tests/test_fairness.py tests/test_synthetic_resume_samples.py tests/test_ats_scorer.py tests/test_logging.py -q
```

Run API and edge-case integration tests:
```powershell
python -m pytest tests/test_day57_edge_cases.py tests/test_day53_day60.py -q
```

---

## Usage Workflow

1. **Sign In:** Open `http://127.0.0.1:8000/` and authenticate with your recruiter account.
2. **Select Opening & Register Candidate:** Choose or create a job opening in `ATS & Openings` and register a candidate.
3. **Upload Resume & Score:** Upload a `TXT`/`DOCX`/`PDF` resume (`202 Accepted`), inspect extracted profile evidence, and compute the 4-factor ATS score and eligibility status.
4. **Run Assessments (API):** Execute Screening, HR Interview, Technical Interview, and Machine Test flows via `/api/v1/*` or `/docs`.
5. **Aggregate & Decide:** Open `Cross-Round` to compute weighted fit (with missing-stage renormalization), then open `Recommendation` to generate the AI decision and submit mandatory recruiter approval/override.
6. **Export Report & Audit:** Open `Hiring Report` to export JSON/HTML/Markdown/PDF 1.4 reports, and verify tamper-evident hash chains in `Governance`.

---

## Documentation Index

Full technical reference, setup guides, validation reports, schemas, presentation slides, and verified screenshot manifests are organized in the **[Documentation Index](docs/README.md)**.
