#!/usr/bin/env python3
"""Validate the Formation Factory tree.

Default mode validates the bootstrap files required before course production.
Use --final to also require the course deliverables planned for later lots.
"""

from __future__ import annotations

import argparse
from pathlib import Path


ROOT = Path(__file__).resolve().parents[2]

REQUIRED_DIRS = [
    ".codex/agents",
    ".agents/skills/source-auditor",
    ".agents/skills/training-architect",
    ".agents/skills/angular-testing-writer",
    ".agents/skills/trainer-script-writer",
    ".agents/skills/student-support-writer",
    ".agents/skills/exercise-correction-builder",
    ".agents/skills/imagegen2-infographic-director",
    ".agents/skills/html-course-publisher",
    ".agents/skills/slide-html-builder",
    ".agents/skills/final-quality-auditor",
    ".agents/plugins",
    "plugins/angular-testing-training-factory/.codex-plugin",
    "plugins/angular-testing-training-factory/skills",
    "factory/scripts",
    "factory/templates",
    "course/00-sources-verifiees",
    "course/01-referentiel",
    "course/02-application-fil-rouge",
    "course/03-formateur",
    "course/04-eleves",
    "course/05-exercices",
    "course/06-corriges",
    "course/07-ci-cd",
    "course/08-evaluations",
    "course/99-audit",
    "visual/prompts-gpt-image-2",
    "visual/generated-assets",
    "visual/html-slides",
    "visual/slide-briefs",
    "site/css",
    "site/js",
    "site/assets",
    "site/pages",
]

BOOTSTRAP_FILES = [
    "AGENTS.md",
    "PLAN.md",
    "STATUS.md",
    "SOURCES.md",
    "DECISIONS.md",
    "VALIDATION.md",
    "README.md",
    ".codex/config.toml",
    ".codex/actions.md",
    ".codex/agents/pedagogical-architect.toml",
    ".codex/agents/technical-reviewer.toml",
    ".codex/agents/exercise-builder.toml",
    ".codex/agents/visual-director.toml",
    ".codex/agents/publisher.toml",
    ".codex/agents/final-auditor.toml",
    ".agents/plugins/marketplace.json",
    "plugins/angular-testing-training-factory/.codex-plugin/plugin.json",
    "factory/scripts/audit_structure.py",
    "factory/scripts/audit_duration.py",
    "factory/scripts/audit_exercises_corriges.py",
    "factory/scripts/audit_protractor_legacy.py",
    "factory/scripts/audit_site_links.py",
    "factory/templates/MODULE_TEMPLATE.md",
    "factory/templates/FORMATEUR_SEQUENCE_TEMPLATE.md",
    "factory/templates/ELEVE_SUPPORT_TEMPLATE.md",
    "factory/templates/EXERCISE_TEMPLATE.md",
    "factory/templates/CORRECTION_TEMPLATE.md",
    "factory/templates/IMAGEGEN2_PROMPT_TEMPLATE.md",
    "factory/templates/SLIDE_HTML_TEMPLATE.html",
    "factory/templates/SITE_PAGE_TEMPLATE.html",
    "factory/templates/AUDIT_TEMPLATE.md",
    "site/index.html",
    "site/css/style.css",
    "site/js/main.js",
    "site/pages/formateur.html",
    "site/pages/eleves.html",
    "site/pages/exercices.html",
    "site/pages/corriges.html",
    "site/pages/slides.html",
    "site/pages/audit.html",
]

SKILL_NAMES = [
    "source-auditor",
    "training-architect",
    "angular-testing-writer",
    "trainer-script-writer",
    "student-support-writer",
    "exercise-correction-builder",
    "imagegen2-infographic-director",
    "html-course-publisher",
    "slide-html-builder",
    "final-quality-auditor",
]

FINAL_FILES = [
    "course/00-sources-verifiees/SOURCES_TECHNIQUES_VERIFIEES.md",
    "course/01-referentiel/REFERENTIEL_PEDAGOGIQUE.md",
    "course/02-application-fil-rouge/ANGULAR_TEST_LAB.md",
    "course/03-formateur/JOUR_1_DEROULE_FORMATEUR.md",
    "course/03-formateur/JOUR_2_DEROULE_FORMATEUR.md",
    "course/04-eleves/JOUR_1_SUPPORT_ELEVES.md",
    "course/04-eleves/JOUR_2_SUPPORT_ELEVES.md",
    "course/05-exercices/JOUR_1_EXERCICES.md",
    "course/05-exercices/JOUR_2_EXERCICES.md",
    "course/06-corriges/JOUR_1_CORRIGES.md",
    "course/06-corriges/JOUR_2_CORRIGES.md",
    "course/07-ci-cd/JENKINS_PLAYWRIGHT_CI.md",
    "course/08-evaluations/EVALUATIONS_ET_QUIZ.md",
    "visual/prompts-gpt-image-2/PROMPTS_INFOGRAPHIES.md",
    "visual/html-slides/index.html",
    "course/99-audit/AUDIT_FINAL.md",
]


def has_frontmatter(path: Path, expected_name: str) -> bool:
    text = path.read_text(encoding="utf-8")
    return (
        text.startswith("---\n")
        and f"name: {expected_name}\n" in text
        and "description:" in text.split("---", 2)[1]
    )


def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("--final", action="store_true", help="also require final course deliverables")
    args = parser.parse_args()

    missing_dirs = [item for item in REQUIRED_DIRS if not (ROOT / item).is_dir()]
    files = list(BOOTSTRAP_FILES)
    files.extend(f".agents/skills/{name}/SKILL.md" for name in SKILL_NAMES)
    if args.final:
        files.extend(FINAL_FILES)

    missing_files = [item for item in files if not (ROOT / item).is_file()]
    invalid_skills = [
        name for name in SKILL_NAMES
        if (ROOT / ".agents" / "skills" / name / "SKILL.md").is_file()
        and not has_frontmatter(ROOT / ".agents" / "skills" / name / "SKILL.md", name)
    ]

    if missing_dirs or missing_files or invalid_skills:
        print("Audit structure: ÉCHEC")
        for item in missing_dirs:
            print(f"DIR_MISSING {item}")
        for item in missing_files:
            print(f"FILE_MISSING {item}")
        for item in invalid_skills:
            print(f"SKILL_INVALID {item}")
        return 1

    mode = "final" if args.final else "bootstrap"
    print(f"Audit structure: OK ({mode})")
    print(f"Répertoires vérifiés: {len(REQUIRED_DIRS)}")
    print(f"Fichiers vérifiés: {len(files)}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
