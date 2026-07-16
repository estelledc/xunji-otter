#!/usr/bin/env python3
"""Build the deterministic GitHub Pages artifact from tracked source assets."""

from __future__ import annotations

import json
import shutil
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]
SOURCE = ROOT / "docs"
OUTPUT = ROOT / ".site"


def copy_file(source: Path, target: Path) -> None:
    target.parent.mkdir(parents=True, exist_ok=True)
    shutil.copy2(source, target)


def main() -> int:
    if OUTPUT.exists():
        shutil.rmtree(OUTPUT)
    shutil.copytree(SOURCE, OUTPUT)

    copy_file(ROOT / "previews" / "codex" / "contact-sheet.png", OUTPUT / "assets" / "codex-contact-sheet.png")
    copy_file(ROOT / "previews" / "extras-contact-sheet.png", OUTPUT / "assets" / "og-showcase.png")
    copy_file(ROOT / "extras" / "animations.json", OUTPUT / "assets" / "animations.json")

    manifest = json.loads((ROOT / "extras" / "animations.json").read_text(encoding="utf-8"))
    for animation in manifest["animations"]:
        gif = Path(animation["gif"])
        copy_file(ROOT / "extras" / gif, OUTPUT / "assets" / gif)

    (OUTPUT / ".nojekyll").write_text("", encoding="utf-8")
    print(f"Built GitHub Pages artifact at {OUTPUT.relative_to(ROOT)}/")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
