#!/usr/bin/env python3
"""Validate that the two training days total fourteen hours including breaks."""

from __future__ import annotations

import re
from pathlib import Path


ROOT = Path(__file__).resolve().parents[2]
DAY_FILES = {
    "jour 1": ROOT / "course/03-formateur/JOUR_1_DEROULE_FORMATEUR.md",
    "jour 2": ROOT / "course/03-formateur/JOUR_2_DEROULE_FORMATEUR.md",
}
EXPECTED_DAY_MINUTES = 420
EXPECTED_TOTAL_MINUTES = 840


def explicit_total_minutes(text: str) -> int | None:
    patterns = [
        r"duration-minutes\s*:\s*(\d+)",
        r"Durée totale(?: journée)?\s*:\s*(\d+)\s*minutes",
    ]
    for pattern in patterns:
        match = re.search(pattern, text, flags=re.IGNORECASE)
        if match:
            return int(match.group(1))
    return None


def interval_minutes(text: str) -> int:
    total = 0
    for start_h, start_m, end_h, end_m in re.findall(r"\b(\d{1,2}):(\d{2})\s*[-–]\s*(\d{1,2}):(\d{2})\b", text):
        start = int(start_h) * 60 + int(start_m)
        end = int(end_h) * 60 + int(end_m)
        if end > start:
            total += end - start
    return total


def main() -> int:
    failures: list[str] = []
    totals: dict[str, int] = {}

    for label, path in DAY_FILES.items():
        if not path.is_file():
            failures.append(f"Fichier absent pour {label}: {path.relative_to(ROOT)}")
            continue
        text = path.read_text(encoding="utf-8")
        minutes = explicit_total_minutes(text)
        if minutes is None:
            minutes = interval_minutes(text)
        totals[label] = minutes
        if minutes != EXPECTED_DAY_MINUTES:
            failures.append(f"{label}: {minutes} minutes au lieu de {EXPECTED_DAY_MINUTES}")

    total = sum(totals.values())
    if len(totals) == 2 and total != EXPECTED_TOTAL_MINUTES:
        failures.append(f"Total: {total} minutes au lieu de {EXPECTED_TOTAL_MINUTES}")

    if failures:
        print("Audit durée: ÉCHEC")
        for failure in failures:
            print(f"- {failure}")
        return 1

    print("Audit durée: OK")
    print(f"Total vérifié: {total} minutes, pauses incluses")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
