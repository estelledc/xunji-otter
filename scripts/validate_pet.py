#!/usr/bin/env python3
"""Validate the installable Codex v2 package and optional extra animations."""

from __future__ import annotations

import argparse
import json
from pathlib import Path

from PIL import Image


ROOT = Path(__file__).resolve().parents[1]
PACKAGE = ROOT / "packages" / "codex" / "xunji-otter"
EXTRAS = ROOT / "extras" / "animations.json"
CELL = (192, 208)
ATLAS_SIZE = (1536, 2288)
USED_FRAMES = (6, 8, 8, 4, 5, 8, 6, 6, 6, 8, 8)
V2_NEUTRAL_CELL = (0, 6)


def load_json(path: Path) -> dict:
    try:
        return json.loads(path.read_text(encoding="utf-8"))
    except (OSError, json.JSONDecodeError) as exc:
        raise ValueError(f"cannot read JSON {path.relative_to(ROOT)}: {exc}") from exc


def validate_manifest(errors: list[str]) -> Path | None:
    path = PACKAGE / "pet.json"
    if not path.is_file():
        errors.append("missing packages/codex/xunji-otter/pet.json")
        return None
    try:
        manifest = load_json(path)
    except ValueError as exc:
        errors.append(str(exc))
        return None

    expected = {
        "id": "xunji-otter",
        "displayName": "循迹獭",
        "spriteVersionNumber": 2,
        "spritesheetPath": "spritesheet.webp",
    }
    for key, value in expected.items():
        if manifest.get(key) != value:
            errors.append(f"pet.json {key} must be {value!r}")
    sheet_name = manifest.get("spritesheetPath")
    if not isinstance(sheet_name, str) or Path(sheet_name).name != sheet_name:
        errors.append("pet.json spritesheetPath must be one relative filename")
        return None
    return PACKAGE / sheet_name


def validate_atlas(path: Path | None, errors: list[str]) -> None:
    if path is None or not path.is_file():
        errors.append("missing Codex spritesheet.webp")
        return
    try:
        with Image.open(path) as opened:
            if opened.format != "WEBP":
                errors.append(f"spritesheet format must be WEBP, got {opened.format}")
            if opened.size != ATLAS_SIZE:
                errors.append(f"spritesheet size must be {ATLAS_SIZE}, got {opened.size}")
            if "A" not in opened.getbands():
                errors.append(f"spritesheet must contain alpha, got bands {opened.getbands()}")
            image = opened.convert("RGBA")
    except OSError as exc:
        errors.append(f"cannot open spritesheet.webp: {exc}")
        return

    for row, used in enumerate(USED_FRAMES):
        for column in range(8):
            left = column * CELL[0]
            top = row * CELL[1]
            alpha = image.crop((left, top, left + CELL[0], top + CELL[1])).getchannel("A")
            populated = alpha.getbbox() is not None
            expected_populated = column < used or (row, column) == V2_NEUTRAL_CELL
            if expected_populated and not populated:
                errors.append(f"row {row} column {column} must be populated")
            if not expected_populated and populated:
                errors.append(f"row {row} column {column} must be fully transparent")


def validate_extras(errors: list[str], allow_missing: bool) -> None:
    if not EXTRAS.is_file():
        errors.append("missing extras/animations.json")
        return
    try:
        data = load_json(EXTRAS)
    except ValueError as exc:
        errors.append(str(exc))
        return
    if data.get("schemaVersion") != 1 or data.get("petId") != "xunji-otter":
        errors.append("extras manifest must use schemaVersion 1 and petId xunji-otter")
    animations = data.get("animations")
    if not isinstance(animations, list) or not animations:
        errors.append("extras manifest needs a non-empty animations array")
        return
    seen: set[str] = set()
    for animation in animations:
        animation_id = animation.get("id")
        frames = animation.get("frames")
        count = animation.get("frameCount")
        if not isinstance(animation_id, str) or not animation_id:
            errors.append("every extra animation needs an id")
            continue
        if animation_id in seen:
            errors.append(f"duplicate extra animation id: {animation_id}")
        seen.add(animation_id)
        if not isinstance(frames, list) or count != len(frames):
            errors.append(f"{animation_id} frameCount must equal frames length")
            continue
        for relative in [*frames, animation.get("gif")]:
            if not isinstance(relative, str):
                errors.append(f"{animation_id} contains a non-string asset path")
                continue
            candidate = (ROOT / "extras" / relative).resolve()
            if ROOT / "extras" not in candidate.parents:
                errors.append(f"{animation_id} asset escapes extras/: {relative}")
            elif not allow_missing and not candidate.is_file():
                errors.append(f"missing extra asset: extras/{relative}")
        if allow_missing:
            continue
        for relative in frames:
            candidate = ROOT / "extras" / relative
            if not candidate.is_file():
                continue
            try:
                with Image.open(candidate) as opened:
                    if opened.size != CELL:
                        errors.append(f"{animation_id} frame must be {CELL}, got {opened.size}")
                    if "A" not in opened.getbands():
                        errors.append(f"{animation_id} frame must contain alpha: {relative}")
            except OSError as exc:
                errors.append(f"cannot open {relative}: {exc}")
        gif_relative = animation.get("gif")
        if isinstance(gif_relative, str):
            gif_path = ROOT / "extras" / gif_relative
            if gif_path.is_file():
                try:
                    with Image.open(gif_path) as opened:
                        if getattr(opened, "n_frames", 1) != count:
                            errors.append(f"{animation_id} GIF frame count must be {count}")
                except OSError as exc:
                    errors.append(f"cannot open {gif_relative}: {exc}")


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument(
        "--allow-missing-extras",
        action="store_true",
        help="Validate manifest structure before optional extra binaries are populated.",
    )
    args = parser.parse_args()
    errors: list[str] = []
    sheet = validate_manifest(errors)
    validate_atlas(sheet, errors)
    validate_extras(errors, args.allow_missing_extras)
    if errors:
        for error in errors:
            print(f"ERROR: {error}")
        return 1
    print("OK Codex v2 package and extension assets are valid")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
