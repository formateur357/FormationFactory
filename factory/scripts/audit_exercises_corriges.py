#!/usr/bin/env python3
"""Validate that every exercise has a matching correction."""

from __future__ import annotations

import re
from pathlib import Path


ROOT = Path(__file__).resolve().parents[2]
EXERCISE_DIR = ROOT / "course/05-exercices"
CORRECTION_DIR = ROOT / "course/06-corriges"


def collect_ids(path: Path, marker: str, heading_prefix: str) -> set[str]:
    if not path.is_file():
        return set()
    text = path.read_text(encoding="utf-8")
    ids = set(re.findall(rf"<!--\s*{marker}\s*:\s*([A-Za-z0-9_-]+)\s*-->", text))
    heading_pattern = rf"^##\s+{heading_prefix}\s+([A-Za-z0-9_-]+)\b"
    ids.update(re.findall(heading_pattern, text, flags=re.MULTILINE))
    return ids


def main() -> int:
    exercise_ids: set[str] = set()
    correction_ids: set[str] = set()

    for path in sorted(EXERCISE_DIR.glob("*.md")):
        exercise_ids.update(collect_ids(path, "exercise-id", "Exercice"))
    for path in sorted(CORRECTION_DIR.glob("*.md")):
        correction_ids.update(collect_ids(path, "correction-id", "Corrigé Exercice"))

    missing = sorted(exercise_ids - correction_ids)
    orphan = sorted(correction_ids - exercise_ids)

    if not exercise_ids:
        print("Audit exercices/corrigés: ÉCHEC")
        print("- Aucun exercice détecté")
        return 1

    if missing or orphan:
        print("Audit exercices/corrigés: ÉCHEC")
        for item in missing:
            print(f"- Corrigé manquant pour {item}")
        for item in orphan:
            print(f"- Corrigé sans exercice pour {item}")
        return 1

    print("Audit exercices/corrigés: OK")
    print(f"Exercices vérifiés: {len(exercise_ids)}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
