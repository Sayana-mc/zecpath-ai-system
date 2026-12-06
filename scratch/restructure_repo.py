"""Restructure ZecPath repository from day-by-day folders into clean feature-based modules."""

from __future__ import annotations

import os
import re
import shutil
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent

# Exact mapping of active day* packages -> clean feature-based modules
PACKAGE_MAP: dict[str, str] = {
    "day8_resume_section_segmentation": "modules/resume_parsing/segmentation",
    "day9_skill_extraction": "modules/resume_parsing/skills",
    "day10_experience_relevance": "modules/resume_parsing/experience",
    "day11_education_certification": "modules/resume_parsing/education",
    "day12_semantic_matching": "modules/ats/semantic_matching",
    "day13_ats_scoring": "modules/ats/scoring",
    "day15_fairness_bias_reduction": "modules/ats/fairness",
    "day24_speech_to_text": "modules/screening/speech_to_text",
    "day25_answer_intent_engine": "modules/screening/intent_understanding",
    "day26_screening_scoring_engine": "modules/screening/scoring",
    "day27_confidence_sentiment_analysis": "modules/screening/behavioral_analysis",
    "day28_ai_screening_report_generator": "modules/screening/report_generator",
    "day29_ai_conversation_flow": "modules/screening/conversation_flow",
    "day31_edge_case_failure_handling": "modules/screening/edge_case_handling",
    "day32_screening_system_finalization": "modules/screening/pipeline",
    "day61_ai_monitoring_observability": "modules/observability_monitor",
    "day63_demo_dataset_creation": "modules/demo_dataset_builder",
    "day64_internal_review": "modules/walkthrough_review",
    "day65_final_enhancements_feature_polish": "modules/feature_polish",
}


def _ensure_init(path: Path) -> None:
    path.mkdir(parents=True, exist_ok=True)
    init = path / "__init__.py"
    if not init.exists():
        init.write_text('"""Feature module package."""\n', encoding="utf-8")


def _move_packages() -> None:
    _ensure_init(ROOT / "modules")
    for sub in ["resume_parsing", "ats", "screening"]:
        _ensure_init(ROOT / "modules" / sub)

    for old_rel, new_rel in PACKAGE_MAP.items():
        src_dir = ROOT / old_rel
        dst_dir = ROOT / new_rel
        if src_dir.exists():
            if dst_dir.exists():
                shutil.rmtree(dst_dir)
            dst_dir.parent.mkdir(parents=True, exist_ok=True)
            shutil.move(str(src_dir), str(dst_dir))
            _ensure_init(dst_dir)
            print(f"Moved {old_rel} -> {new_rel}")


def _rewrite_imports() -> None:
    # Sort longest key first to avoid partial prefix matches
    replacements = sorted(
        [(k, v.replace("/", ".")) for k, v in PACKAGE_MAP.items()],
        key=lambda x: len(x[0]),
        reverse=True,
    )
    pattern = re.compile(r"\b(" + "|".join(re.escape(k) for k, _ in replacements) + r")\b")
    rep_dict = dict(replacements)

    updated_files = 0
    for area in ["src", "modules", "tests", "scripts"]:
        area_dir = ROOT / area
        if not area_dir.exists():
            continue
        for py in area_dir.rglob("*.py"):
            txt = py.read_text(encoding="utf-8", errors="ignore")
            new_txt = pattern.sub(lambda m: rep_dict[m.group(1)], txt)
            if new_txt != txt:
                py.write_text(new_txt, encoding="utf-8")
                updated_files += 1
    print(f"Updated imports/references in {updated_files} Python files.")


def _consolidate_docs_and_presentation() -> None:
    docs_dir = ROOT / "docs"
    for sub in ["architecture", "guides", "reports", "screenshots"]:
        (docs_dir / sub).mkdir(parents=True, exist_ok=True)

    # Presentation & diagrams
    pres_dir = ROOT / "presentation"
    pres_dir.mkdir(parents=True, exist_ok=True)
    d66 = ROOT / "day66_presentation_preparation"
    if (d66 / "presentation" / "ZecPath_Final_Presentation.pptx").exists():
        shutil.copy2(d66 / "presentation" / "ZecPath_Final_Presentation.pptx", pres_dir / "ZecPath_Final_Presentation.pptx")
    if (d66 / "presentation" / "slide_content.md").exists():
        shutil.copy2(d66 / "presentation" / "slide_content.md", pres_dir / "slide_content.md")
    if (d66 / "diagrams").exists():
        diag_dst = pres_dir / "diagrams"
        diag_dst.mkdir(parents=True, exist_ok=True)
        for f in (d66 / "diagrams").glob("*.png"):
            shutil.copy2(f, diag_dst / f.name)

    # Consolidate key docs
    doc_moves = [
        (ROOT / "day65_70_final_submission" / "docs" / "project_wide_technical_audit.md", docs_dir / "architecture" / "project_wide_technical_audit.md"),
        (ROOT / "day65_70_final_submission" / "FINAL_COMPLETION_AND_EVIDENCE_INDEX.md", docs_dir / "reports" / "final_completion_and_evidence_index.md"),
        (ROOT / "day69_final_documentation" / "docs" / "system_architecture.md", docs_dir / "architecture" / "system_architecture.md"),
        (ROOT / "day69_final_documentation" / "docs" / "data_models.md", docs_dir / "architecture" / "data_models.md"),
        (ROOT / "day69_final_documentation" / "docs" / "technical_handbook.md", docs_dir / "architecture" / "technical_handbook.md"),
        (ROOT / "day69_final_documentation" / "docs" / "api_documentation.md", docs_dir / "architecture" / "api_documentation.md"),
        (ROOT / "day69_final_documentation" / "docs" / "scoring_logic.md", docs_dir / "architecture" / "scoring_logic.md"),
        (ROOT / "day69_final_documentation" / "docs" / "module_reference.md", docs_dir / "architecture" / "module_reference.md"),
        (ROOT / "day69_final_documentation" / "docs" / "setup_guide.md", docs_dir / "guides" / "setup_guide.md"),
        (ROOT / "day69_final_documentation" / "docs" / "deployment_guide.md", docs_dir / "guides" / "deployment_guide.md"),
        (ROOT / "day69_final_documentation" / "docs" / "ai_roadmap.md", docs_dir / "guides" / "ai_roadmap.md"),
        (ROOT / "day70_final_demo_handover" / "docs" / "knowledge_transfer_guide.md", docs_dir / "guides" / "knowledge_transfer_guide.md"),
        (ROOT / "day70_final_demo_handover" / "docs" / "architecture_explanation.md", docs_dir / "architecture" / "ai_module_classification.md"),
        (ROOT / "day65_final_enhancements" / "docs" / "feature_enhancement_report.md", docs_dir / "reports" / "feature_enhancement_report.md"),
        (ROOT / "day65_final_enhancements" / "docs" / "final_system_validation_report.md", docs_dir / "reports" / "final_system_validation_report.md"),
        (ROOT / "day65_final_enhancements" / "docs" / "known_issues.md", docs_dir / "reports" / "known_issues.md"),
        (ROOT / "day68_final_optimization" / "docs" / "system_validation_report.md", docs_dir / "reports" / "system_validation_report.md"),
        (ROOT / "day68_final_optimization" / "docs" / "performance_test_report.md", docs_dir / "reports" / "performance_test_report.md"),
        (ROOT / "day68_final_optimization" / "docs" / "regression_test_report.md", docs_dir / "reports" / "regression_test_report.md"),
        (ROOT / "day70_final_demo_handover" / "docs" / "final_handover_report.md", docs_dir / "reports" / "final_handover_report.md"),
    ]
    for src_f, dst_f in doc_moves:
        if src_f.exists():
            dst_f.parent.mkdir(parents=True, exist_ok=True)
            shutil.copy2(src_f, dst_f)

    # Consolidate feature-based screenshots
    shot_map = {
        "day65_final_enhancements": "pipeline_e2e",
        "day66_presentation_preparation": "presentation",
        "day67_mock_demo": "mock_demo",
        "day68_final_optimization": "validation_and_performance",
        "day69_final_documentation": "documentation",
        "day70_final_demo_handover": "final_demo",
    }
    for old_d, new_sub in shot_map.items():
        s_dir = ROOT / old_d / "screenshots"
        if s_dir.exists():
            dst = docs_dir / "screenshots" / new_sub
            dst.mkdir(parents=True, exist_ok=True)
            for f in s_dir.iterdir():
                if f.is_file():
                    shutil.copy2(f, dst / f.name)


def _remove_pdfs_and_day_folders() -> None:
    # Remove all PDFs in repository (excluding .git and .kilo)
    removed_pdfs = 0
    for p in ROOT.rglob("*.pdf"):
        if ".git" in p.parts or ".kilo" in p.parts:
            continue
        p.unlink()
        removed_pdfs += 1
    print(f"Removed {removed_pdfs} PDF files from repository.")

    # Remove all remaining day* directories at root
    removed_days = 0
    for p in list(ROOT.iterdir()):
        if p.is_dir() and p.name.startswith("day"):
            shutil.rmtree(p, ignore_errors=False)
            removed_days += 1
    print(f"Removed {removed_days} remaining day* directories from root.")

    # Remove redundant top-level packaging folders if superseded
    for extra in ["final_submission", "submission"]:
        ep = ROOT / extra
        if ep.exists() and ep.is_dir():
            shutil.rmtree(ep)
            print(f"Removed redundant folder: {extra}")

    # Remove stray root screenshot/temp files
    for stray in ["day45_04_verified_live.png", "real_pytest_window.png", "test_live_swagger_success.png", "test_screen.png", "day33_40_screenshot_audit.md"]:
        sp = ROOT / stray
        if sp.exists():
            sp.unlink()
            print(f"Removed stray root file: {stray}")


def main() -> None:
    _move_packages()
    _rewrite_imports()
    _consolidate_docs_and_presentation()
    _remove_pdfs_and_day_folders()
    print("Repository restructuring complete.")


if __name__ == "__main__":
    main()
