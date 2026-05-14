#!/usr/bin/env python3
"""Validate that Protractor is always framed as legacy maintenance/migration."""

from __future__ import annotations

import re
from pathlib import Path


ROOT = Path(__file__).resolve().parents[2]
SCAN_ROOTS = [
    ROOT / "AGENTS.md",
    ROOT / "PLAN.md",
    ROOT / "SOURCES.md",
    ROOT / "DECISIONS.md",
    ROOT / "VALIDATION.md",
    ROOT / "README.md",
    ROOT / "course",
    ROOT / "visual",
    ROOT / "site",
]
ALLOWED_CONTEXT = re.compile(
    r"legacy|maintenance|maintenir|lecture|lire|diagnostic|diagnostiquer|"
    r"stabilisation|stabiliser|migration|migrer|existant|obsol|"
    r"pas\s+de\s+protractor\s+présenté\s+comme\s+moderne|"
    r"protractor.*jamais.*moderne|protractor.*pas.*moderne",
    flags=re.IGNORECASE,
)


def iter_text_files(path: Path):
    if path.is_file() and path.suffix in {".md", ".html"}:
        yield path
    elif path.is_dir():
        for child in sorted(path.rglob("*")):
            if child.is_file() and child.suffix in {".md", ".html"}:
                yield child


def paragraphs(text: str) -> list[str]:
    return re.split(r"\n\s*\n", text)


def main() -> int:
    failures: list[str] = []

    for root in SCAN_ROOTS:
        if not root.exists():
            continue
        for path in iter_text_files(root):
            text = path.read_text(encoding="utf-8")
            for index, paragraph in enumerate(paragraphs(text), start=1):
                if "Protractor" in paragraph and not ALLOWED_CONTEXT.search(paragraph):
                    failures.append(f"{path.relative_to(ROOT)} paragraphe {index}")

    if failures:
        print("Audit Protractor legacy: ÉCHEC")
        for failure in failures:
            print(f"- Mention non cadrée: {failure}")
        return 1

    print("Audit Protractor legacy: OK")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
