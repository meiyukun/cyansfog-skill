#!/usr/bin/env python3
"""Emit a compact JSON inventory for skill environment upgrades."""

from __future__ import annotations

import argparse
import importlib.util
import json
import os
import platform
import shutil
import subprocess
import sys
from pathlib import Path


PYTHON_MODULES = [
    "bs4",
    "docx",
    "dotenv",
    "httpx",
    "lxml",
    "numpy",
    "openai",
    "openpyxl",
    "pandas",
    "PIL",
    "pdfplumber",
    "fitz",
    "playwright",
    "pydantic",
    "pypdf",
    "requests",
    "reportlab",
    "yaml",
    "markitdown",
]

EXECUTABLES = [
    "python",
    "py",
    "node",
    "npm",
    "npx",
    "git",
    "gh",
    "pandoc",
    "soffice",
    "winword",
    "pdftotext",
    "pdfinfo",
    "pdftoppm",
    "mutool",
    "qpdf",
]

SKIP_VERSION_CHECK = {"winword"}
VERSION_ARGS = {
    "pdftotext": [["-v"]],
    "pdfinfo": [["-v"]],
    "pdftoppm": [["-v"]],
}


def command_version(executable: str) -> str | None:
    path = shutil.which(executable)
    if not path:
        return None
    if executable in SKIP_VERSION_CHECK:
        return None

    candidates = [[path, *args] for args in VERSION_ARGS.get(executable, [])]
    candidates.extend(
        [
            [path, "--version"],
            [path, "-version"],
            [path, "/?"],
        ]
    )
    for cmd in candidates:
        try:
            result = subprocess.run(
                cmd,
                stdout=subprocess.PIPE,
                stderr=subprocess.STDOUT,
                text=True,
                timeout=3,
            )
        except Exception:
            continue

        output = " ".join(result.stdout.strip().split())
        if output:
            return output[:240]

    return None


def module_available(module: str) -> dict[str, object]:
    spec = importlib.util.find_spec(module)
    return {
        "available": spec is not None,
        "origin": getattr(spec, "origin", None) if spec else None,
    }


def skill_info(skills_root: Path, name: str) -> dict[str, object]:
    path = skills_root / name
    info: dict[str, object] = {
        "name": name,
        "path": str(path),
        "exists": path.exists(),
        "has_skill_md": (path / "SKILL.md").exists(),
    }
    if path.exists():
        info["top_level"] = sorted(child.name for child in path.iterdir())[:50]
    return info


def default_skills_root() -> Path:
    return Path(__file__).resolve().parents[2]


def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("--skills-root", type=Path, default=default_skills_root())
    parser.add_argument("--target-skill", action="append", default=[])
    parser.add_argument("--python-module", action="append", default=[])
    parser.add_argument("--executable", action="append", default=[])
    args = parser.parse_args()

    home = Path.home()
    skills_root = args.skills_root.expanduser().resolve()
    python_modules = sorted(set(PYTHON_MODULES + args.python_module))
    executables = sorted(set(EXECUTABLES + args.executable))

    data = {
        "platform": {
            "system": platform.system(),
            "release": platform.release(),
            "version": platform.version(),
            "machine": platform.machine(),
        },
        "paths": {
            "cwd": str(Path.cwd()),
            "home": str(home),
            "skills_root": str(skills_root),
            "python_executable": sys.executable,
        },
        "executables": {
            exe: {
                "path": shutil.which(exe),
                "version": command_version(exe),
            }
            for exe in executables
        },
        "python_modules": {name: module_available(name) for name in python_modules},
        "target_skills": [
            skill_info(skills_root, name) for name in sorted(set(args.target_skill))
        ],
    }

    print(json.dumps(data, indent=2, ensure_ascii=False))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
