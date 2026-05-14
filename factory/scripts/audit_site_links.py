#!/usr/bin/env python3
"""Validate internal links in the local mini-site."""

from __future__ import annotations

import re
from pathlib import Path
from urllib.parse import urlparse


ROOT = Path(__file__).resolve().parents[2]
SITE = ROOT / "site"
HREF_RE = re.compile(r"""href=["']([^"']+)["']""")


def is_internal(href: str) -> bool:
    parsed = urlparse(href)
    return not parsed.scheme and not href.startswith("#") and not href.startswith("mailto:")


def resolve_link(source: Path, href: str) -> Path:
    clean = href.split("#", 1)[0].split("?", 1)[0]
    target = (source.parent / clean).resolve()
    if target.is_dir():
        target = target / "index.html"
    return target


def main() -> int:
    failures: list[str] = []
    html_files = sorted(SITE.rglob("*.html"))

    if not html_files:
        print("Audit liens site: ÉCHEC")
        print("- Aucun fichier HTML détecté")
        return 1

    for path in html_files:
        text = path.read_text(encoding="utf-8")
        for href in HREF_RE.findall(text):
            if not is_internal(href):
                continue
            target = resolve_link(path, href)
            if not target.exists():
                failures.append(f"{path.relative_to(ROOT)} -> {href}")

    if failures:
        print("Audit liens site: ÉCHEC")
        for failure in failures:
            print(f"- Lien cassé: {failure}")
        return 1

    print("Audit liens site: OK")
    print(f"Pages vérifiées: {len(html_files)}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
