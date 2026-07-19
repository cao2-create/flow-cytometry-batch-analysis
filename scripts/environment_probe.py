#!/usr/bin/env python
"""Lightweight environment probe for flow cytometry batch analysis."""

from __future__ import annotations

import importlib.util
import json
import os
import platform
import shutil
import sys
from pathlib import Path


PACKAGES = [
    "flowkit",
    "flowutils",
    "numpy",
    "pandas",
    "scipy",
    "matplotlib",
    "openpyxl",
    "sklearn",
]

COMMON_FLOWJO_CLI = [
    r"C:\Program Files\FlowJo\FlowJo_v10_CL.exe",
    r"C:\Program Files\FlowJo 10\FlowJo_v10_CL.exe",
    r"C:\Program Files (x86)\FlowJo\FlowJo_v10_CL.exe",
]


def package_status(name: str) -> dict:
    spec = importlib.util.find_spec(name)
    return {"name": name, "available": spec is not None}


def find_flowjo_cli() -> list[str]:
    candidates = []
    for path in COMMON_FLOWJO_CLI:
        if Path(path).exists():
            candidates.append(path)
    from_path = shutil.which("FlowJo_v10.8.1_CL.exe") or shutil.which("FlowJo_v10_CL.exe")
    if from_path:
        candidates.append(from_path)
    extra = os.environ.get("FLOWJO_CLI")
    if extra and Path(extra).exists():
        candidates.append(extra)
    return sorted(set(candidates))


def main() -> int:
    report = {
        "python": sys.version,
        "executable": sys.executable,
        "platform": platform.platform(),
        "packages": [package_status(pkg) for pkg in PACKAGES],
        "flowjo_cli_candidates": find_flowjo_cli(),
    }
    print(json.dumps(report, indent=2, ensure_ascii=False))
    missing = [p["name"] for p in report["packages"] if not p["available"]]
    if missing:
        print("Missing packages: " + ", ".join(missing), file=sys.stderr)
    if not report["flowjo_cli_candidates"]:
        print("FlowJo CLI was not found. Set FLOWJO_CLI or configure the path manually.", file=sys.stderr)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
