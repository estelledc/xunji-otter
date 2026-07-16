from __future__ import annotations

import json
import os
import subprocess
import sys
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]
PYTHON = sys.executable


def run(*args: str, env: dict[str, str] | None = None) -> subprocess.CompletedProcess[str]:
    return subprocess.run(
        [PYTHON, *args],
        cwd=ROOT,
        env=env,
        text=True,
        stdout=subprocess.PIPE,
        stderr=subprocess.STDOUT,
        check=False,
    )


def test_codex_package_validates() -> None:
    result = run("scripts/validate_pet.py")
    assert result.returncode == 0, result.stdout


def test_extras_manifest_is_complete() -> None:
    data = json.loads((ROOT / "extras" / "animations.json").read_text(encoding="utf-8"))
    expected = {
        "trace-evidence": 6,
        "check-gate": 6,
        "archive-note": 6,
        "handoff": 6,
        "celebrate": 4,
        "power-down": 6,
    }
    assert {item["id"]: item["frameCount"] for item in data["animations"]} == expected
    for item in data["animations"]:
        assert len(item["frames"]) == item["frameCount"]
        assert all(".." not in Path(path).parts for path in [*item["frames"], item["gif"]])


def test_installer_is_scoped_and_refuses_overwrite(tmp_path: Path) -> None:
    env = {**os.environ, "CODEX_HOME": str(tmp_path / "codex-home")}
    dry_run = run("scripts/install.py", "--dry-run", env=env)
    assert dry_run.returncode == 0, dry_run.stdout
    target = tmp_path / "codex-home" / "pets" / "xunji-otter"
    assert not target.exists()

    installed = run("scripts/install.py", env=env)
    assert installed.returncode == 0, installed.stdout
    assert {path.name for path in target.iterdir()} == {"pet.json", "spritesheet.webp"}

    refused = run("scripts/install.py", env=env)
    assert refused.returncode == 2, refused.stdout
    forced = run("scripts/install.py", "--force", env=env)
    assert forced.returncode == 0, forced.stdout


def test_preview_entrypoint_exists() -> None:
    assert (ROOT / "docs" / "index.html").is_file()
    assert (ROOT / "docs" / "app.js").is_file()


def test_github_pages_artifact_builds() -> None:
    built = run("scripts/build_site.py")
    assert built.returncode == 0, built.stdout
    validated = run("scripts/validate_site.py")
    assert validated.returncode == 0, validated.stdout
