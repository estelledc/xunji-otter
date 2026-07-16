#!/usr/bin/env python3
"""Rebuild extension GIFs from the published transparent frame sequences."""

from __future__ import annotations

import json
from pathlib import Path

from PIL import Image, ImageDraw


ROOT = Path(__file__).resolve().parents[1]
EXTRAS = ROOT / "extras"


def main() -> int:
    manifest = json.loads((EXTRAS / "animations.json").read_text(encoding="utf-8"))
    rendered: list[tuple[dict, list[Image.Image]]] = []
    for animation in manifest["animations"]:
        frames: list[Image.Image] = []
        for relative in animation["frames"]:
            with Image.open(EXTRAS / relative) as opened:
                frames.append(opened.convert("RGBA"))
        if len(frames) != animation["frameCount"]:
            raise SystemExit(f"{animation['id']} has the wrong number of frames")
        duration = max(40, round(animation["durationMs"] / len(frames)))
        output = EXTRAS / animation["gif"]
        output.parent.mkdir(parents=True, exist_ok=True)
        frames[0].save(
            output,
            save_all=True,
            append_images=frames[1:],
            duration=[duration] * len(frames),
            loop=0,
            disposal=2,
            optimize=False,
        )
        rendered.append((animation, frames))
        print(f"OK {animation['id']} -> {output.relative_to(ROOT)}")

    row_height = 244
    label_width = 180
    sheet = Image.new("RGB", (label_width + 8 * 192, len(rendered) * row_height), "#071a28")
    draw = ImageDraw.Draw(sheet)
    for row, (animation, frames) in enumerate(rendered):
        top = row * row_height
        draw.text((14, top + 18), animation["id"], fill="#38c6b5")
        draw.text((14, top + 45), f"{len(frames)} frames", fill="#e8bd61")
        for column, frame in enumerate(frames):
            x = label_width + column * 192
            for y0 in range(top, top + 208, 16):
                for x0 in range(x, x + 192, 16):
                    tone = "#183747" if ((x0 - x) // 16 + (y0 - top) // 16) % 2 else "#102b3a"
                    draw.rectangle((x0, y0, x0 + 15, y0 + 15), fill=tone)
            sheet.paste(frame.convert("RGBA"), (x, top), frame.convert("RGBA"))
        draw.line((0, top + row_height - 1, sheet.width, top + row_height - 1), fill="#294b5b")
    contact_sheet = ROOT / "previews" / "extras-contact-sheet.png"
    contact_sheet.parent.mkdir(parents=True, exist_ok=True)
    sheet.save(contact_sheet)
    print(f"OK contact sheet -> {contact_sheet.relative_to(ROOT)}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
