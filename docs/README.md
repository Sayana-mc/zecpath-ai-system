# ZecPath Documentation Index

Central technical documentation index for the **ZecPath AI Hiring System**.

---

## Architecture & Technical Reference

| Document | Description |
| :--- | :--- |
| [System Architecture](architecture/system_architecture.md) | Component layout across the FastAPI backend, Vanilla JS frontend, domain modules, SQLite persistence, and observability middleware. |
| [Technical Handbook](architecture/technical_handbook.md) | Operational overview of authentication, RBAC, telemetry, and the 10-stage recruitment pipeline. |
| [API Documentation](architecture/api_documentation.md) | Summary of the 125 `/api/v1/*` REST endpoints and interactive OpenAPI (`/docs`) surface. |
| [Data Models](architecture/data_models.md) | Pydantic schemas (`src/schemas.py`) and SQLite tables (`src/database.py`). |
| [Scoring Logic](architecture/scoring_logic.md) | 4-factor ATS weights, eligibility gates, stage rubrics, missing-round renormalization, and recommendation confidence rules. |
| [Module Reference](architecture/module_reference.md) | Responsibility map for core backend modules in `src/` and domain packages in `modules/`. |
| [AI & Processing Classification](architecture/ai_module_classification.md) | Honest module-by-module breakdown of local ML/NLP embeddings, rule-based logic, static AST analysis, and human inputs. |
| [Project-Wide Technical Audit](architecture/project_wide_technical_audit.md) | Full-stack capability matrix, integration status, and production-readiness gap analysis. |

---

## Setup, Deployment & Roadmap Guides

| Document | Description |
| :--- | :--- |
| [Setup Guide](guides/setup_guide.md) | Environment prerequisites, recruiter account initialization, demo seeding, and local server startup. |
| [Deployment Guide](guides/deployment_guide.md) | Local single-node runtime configuration vs. target production infrastructure requirements. |
| [Knowledge Transfer Guide](guides/knowledge_transfer_guide.md) | Developer onboarding, key entrypoints, demo execution steps, and troubleshooting. |
| [Engineering & AI Roadmap](guides/ai_roadmap.md) | Clear separation between implemented features, prototype limitations, and planned production enhancements. |

---

## Validation, Performance & Quality Reports

| Document | Description |
| :--- | :--- |
| [System Validation Report](reports/system_validation_report.md) | End-to-end API, UI, security, and regression validation summary. |
| [Feature Enhancement Report](reports/feature_enhancement_report.md) | Pipeline consistency, validation safeguards, and report-generation enhancements. |
| [Performance Test Report](reports/performance_test_report.md) | Local endpoint latency benchmarks, repeated query timings, and concurrent request checks. |
| [Regression Test Report](reports/regression_test_report.md) | Automated unit and integration suite execution summary. |
| [Known Issues & Limitations](reports/known_issues.md) | Documented prototype constraints and non-production boundaries. |
| [Completion & Evidence Index](reports/final_completion_and_evidence_index.md) | Consolidated verification index linking test outputs, reports, presentation, and screenshot manifests. |

---

## Schemas, Presentation & Visual Evidence

- **JSON Schemas (`docs/schemas/`):** [resume_schema.json](schemas/resume_schema.json), [job_description_schema.json](schemas/job_description_schema.json), [skill_schema.json](schemas/skill_schema.json), [experience_schema.json](schemas/experience_schema.json), [screening_question.schema.json](schemas/screening_question.schema.json), [screening_transcript.schema.json](schemas/screening_transcript.schema.json)
- **Presentation & Diagrams (`presentation/`):** [ZecPath_Final_Presentation.pptx](../presentation/ZecPath_Final_Presentation.pptx), [slide_content.md](../presentation/slide_content.md), [system_architecture.png](../presentation/diagrams/system_architecture.png), [hiring_pipeline.png](../presentation/diagrams/hiring_pipeline.png), [ai_module_interaction.png](../presentation/diagrams/ai_module_interaction.png), [data_flow.png](../presentation/diagrams/data_flow.png)
- **Verified Application Screenshots (`docs/screenshots/`):**
  - [End-to-End Pipeline](screenshots/pipeline_e2e/screenshot_manifest.md)
  - [Presentation Screens](screenshots/presentation/screenshot_manifest.md)
  - [Mock Demo Rehearsal](screenshots/mock_demo/screenshot_manifest.md)
  - [Validation & Performance](screenshots/validation_and_performance/screenshot_manifest.md)
  - [Documentation & Repository](screenshots/documentation/screenshot_manifest.md)
  - [Final Demo & Handover](screenshots/final_demo/screenshot_manifest.md)
