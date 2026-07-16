#!/usr/bin/env python3
"""Reject common secrets, private paths, and internal-only markers in public text files."""

from __future__ import annotations

import re
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]
TEXT_SUFFIXES = {".md", ".json", ".py", ".js", ".css", ".html", ".yml", ".yaml", ".txt"}
SKIP_PARTS = {".git", ".venv", "__pycache__", ".pytest_cache"}
PATTERNS = {
    "macOS home path": re.compile(r"/Users/[A-Za-z0-9._-]+/"),
    "Linux home path": re.compile(r"/home/[A-Za-z0-9._-]+/"),
    "Windows home path": re.compile(r"[A-Za-z]:\\\\Users\\\\[^\\\\]+", re.I),
    "OpenAI-style key": re.compile(r"\bsk-[A-Za-z0-9_-]{20,}\b"),
    "bearer token": re.compile(r"\bBearer\s+[A-Za-z0-9._~-]{16,}", re.I),
    "private key": re.compile(r"-----BEGIN (?:RSA |EC |OPENSSH )?PRIVATE KEY-----"),
    "internal marker": re.compile(r"\b(?:bytedance|feishu|lark-client)\b", re.I),
}


def main() -> int:
    findings: list[str] = []
    for path in sorted(ROOT.rglob("*")):
        if not path.is_file() or path.suffix.lower() not in TEXT_SUFFIXES:
            continue
        if path.resolve() == Path(__file__).resolve():
            continue
        if any(part in SKIP_PARTS for part in path.parts):
            continue
        text = path.read_text(encoding="utf-8", errors="replace")
        for line_number, line in enumerate(text.splitlines(), 1):
            for label, pattern in PATTERNS.items():
                if pattern.search(line):
                    findings.append(f"{path.relative_to(ROOT)}:{line_number}: {label}")
    if findings:
        for finding in findings:
            print(f"ERROR {finding}")
        return 1
    print("OK public text scan passed")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
