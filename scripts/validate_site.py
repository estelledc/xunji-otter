#!/usr/bin/env python3
"""Validate the built GitHub Pages artifact and its public contract."""

from __future__ import annotations

import json
import re
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]
SITE = ROOT / ".site"


def main() -> int:
    errors: list[str] = []
    required = [
        "index.html",
        "app.js",
        ".nojekyll",
        "assets/site.css",
        "assets/jx/theme.css",
        "assets/jx/base.css",
        "assets/jx/components.css",
        "assets/animations.json",
        "assets/codex-contact-sheet.png",
        "assets/og-showcase.png",
    ]
    for relative in required:
        if not (SITE / relative).is_file():
            errors.append(f"missing {relative}")

    index = SITE / "index.html"
    if index.is_file():
        html = index.read_text(encoding="utf-8")
        markers = [
            '<link rel="canonical" href="https://estelledc.github.io/xunji-otter/">',
            '<meta property="og:image"',
            '<meta name="twitter:card"',
            '"@type": "SoftwareSourceCode"',
            'id="contract"',
            'id="motions"',
            'id="install"',
            'id="evidence"',
            'id="limits"',
            "Jason DS 2.2.0",
            "https://estelledc.github.io/work/",
        ]
        for marker in markers:
            if marker not in html:
                errors.append(f"index.html missing {marker}")
        if len(re.findall(r"<h1\b", html, re.I)) != 1:
            errors.append("index.html must contain exactly one h1")

    manifest_path = SITE / "assets" / "animations.json"
    if manifest_path.is_file():
        manifest = json.loads(manifest_path.read_text(encoding="utf-8"))
        for animation in manifest["animations"]:
            path = SITE / "assets" / animation["gif"]
            if not path.is_file():
                errors.append(f"missing gallery GIF {animation['gif']}")

    if errors:
        for error in errors:
            print(f"ERROR {error}")
        return 1
    print("OK GitHub Pages artifact, metadata, navigation, and gallery assets are valid")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
