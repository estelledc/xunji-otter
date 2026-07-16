#!/usr/bin/env python3
"""Install the strict Codex package without touching optional extra animations."""

from __future__ import annotations

import argparse
import os
import shutil
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]
SOURCE = ROOT / "packages" / "codex" / "xunji-otter"
FILES = ("pet.json", "spritesheet.webp")


def codex_home(override: str | None) -> Path:
    raw = override or os.environ.get("CODEX_HOME")
    return Path(raw).expanduser() if raw else Path.home() / ".codex"


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--codex-home", help="Override CODEX_HOME for this invocation.")
    parser.add_argument("--dry-run", action="store_true")
    parser.add_argument("--force", action="store_true", help="Replace the two existing pet files.")
    args = parser.parse_args()

    missing = [name for name in FILES if not (SOURCE / name).is_file()]
    if missing:
        parser.error(f"source package is incomplete: {', '.join(missing)}")

    target = codex_home(args.codex_home) / "pets" / "xunji-otter"
    existing = [name for name in FILES if (target / name).exists()]
    if existing and not args.force:
        print(f"REFUSED target already contains {', '.join(existing)}; pass --force to replace")
        return 2

    action = "WOULD INSTALL" if args.dry_run else "INSTALL"
    print(f"{action} xunji-otter -> {target}")
    for name in FILES:
        print(f"  {name}")
    if args.dry_run:
        return 0

    target.mkdir(parents=True, exist_ok=True)
    for name in FILES:
        shutil.copy2(SOURCE / name, target / name)
    print("OK installed Codex v2 package")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
