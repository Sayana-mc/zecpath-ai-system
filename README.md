# ZecPath AI Hiring System

**ZecPath** is a local-first, AI-assisted resume screening, multi-round candidate evaluation, and hiring decision-support platform built with **FastAPI**, **SQLite**, **local NLP/rule-based scoring engines**, and a **Vanilla JS Recruiter Workspace**.

> **Human-in-the-Loop Policy:** Automated rejection is disabled. Every consequential hiring recommendation requires authenticated recruiter review (`APPROVED`, `OVERRIDDEN`, or `REJECTED`).

---

## Project Architecture & Repository Structure

```text
zecpath-ai-system/
├── src/                        # Core FastAPI backend, REST API (/api/v1/*), auth, RBAC, DB & engines
│   ├── main.py                 # FastAPI application entrypoint & lifespan DB initialization
│   ├── api.py                  # 125 REST endpoints + Swagger OpenAPI integration
│   ├── database.py             # SQLite persistence, migrations & SHA-256 audit chain
│   ├── auth.py                 # PBKDF2-SHA256 authentication & HTTP-only session cookies
│   ├── security_governance.py  # RBAC, tenant isolation, consent & retention policies
│   ├── observability.py        # ObservabilityASGIMiddleware, P50/P95 metrics & alerts
│   └── ...                     # ATS, eligibility, screening, HR, tech, machine test & reporting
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
│   ├── observability_monitor/  # telemetry & alert unit tests
│   ├── demo_dataset_builder/   # synthetic demo dataset builder
│   ├── walkthrough_review/     # end-to-end synthetic walkthrough
│   └── feature_polish/         # scoring & report validation polish
├── static/                     # Recruiter-facing single-page workspace (index.html)
├── ats_engine/                 # Standalone ATS scorer package
├── utils/                      # Shared logging utilities
├── demo_data/                  # Synthetic job descriptions, candidate profiles & resumes
├── datasets/                   # Evaluation datasets
├── presentation/               # Final slide deck (ZecPath_Final_Presentation.pptx) & diagrams
├── docs/                       # Architecture, guides, validation reports & screenshot evidence
├── postman/                    # Postman collection & local environment
├── scripts/                    # Seeding, verification, presentation & screenshot scripts
└── tests/                      # Automated unit, API & integration test suite
```

---

## Key Capabilities

- **Recruiter Workspace (`static/index.html`):** Sign-in/out, job opening management, candidate registration, async resume upload (`TXT`, `DOCX`, `PDF` <= 5 MiB), ATS score breakdown, cross-round aggregation, final recommendations, Hiring Intelligence Reports, threshold optimization, governance/RBAC, and live observability.
- **4-Factor ATS Scoring:** `0.40 * Skills + 0.25 * Semantic + 0.20 * Experience + 0.15 * Education` with whole-word matching and exact snippet evidence.
- **Multi-Round Evaluation & Safeguards:** Screening, HR interview, technical interview, and AST-based machine test; missing rounds use `exclude_and_renormalize` rather than silent zero penalties.
- **14-Section Hiring Intelligence Reports:** Exportable in JSON, HTML, Markdown, and PDF 1.4.
- **Security & Observability:** PBKDF2-SHA256 auth, 4 RBAC roles, tenant isolation (`403`), SHA-256 hash-chained `audit_events`, and live latency/alert monitoring.

---

## Quick Start

### 1. Install Dependencies
```powershell
pip install -r requirements.txt
```

### 2. Initialize Recruiter Account & Demo Data
```powershell
python -m src.create_recruiter
python -m src.init_demo_data
```

### 3. Run the Application
```powershell
python -m uvicorn src.main:app --host 127.0.0.1 --port 8000
```
- **Recruiter Workspace:** `http://127.0.0.1:8000/`
- **Swagger API Docs:** `http://127.0.0.1:8000/docs`
- **Health Check:** `http://127.0.0.1:8000/api/v1/health`

### 4. Run Automated Tests
```powershell
python -m pytest modules/ tests/test_ats_scoring_engine.py tests/test_schemas.py tests/test_fairness.py -q
```

---

## Documentation
- [System Architecture](docs/architecture/system_architecture.md)
- [Technical Handbook](docs/architecture/technical_handbook.md)
- [API Documentation](docs/architecture/api_documentation.md)
- [Scoring Logic](docs/architecture/scoring_logic.md)
- [Setup Guide](docs/guides/setup_guide.md)
- [Knowledge Transfer Guide](docs/guides/knowledge_transfer_guide.md)
- [AI Roadmap](docs/guides/ai_roadmap.md)
- [Validation & Evidence Index](docs/reports/final_completion_and_evidence_index.md)

---

## Honest Prototype Limitations
- Local SQLite persistence (`data/zecpath.sqlite3`); production concurrency requires PostgreSQL.
- Machine-test evaluation uses Python `ast` static analysis (no OS/container code sandbox).
- Screening, HR, Technical, and Machine Test candidate flows are API-driven (`/api/v1/*`, `/docs`), while `static/index.html` provides the recruiter workspace.
- Uploaded and daily report PDFs are excluded from version control via `.gitignore`.
