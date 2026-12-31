#!/usr/bin/env python3
"""Build an existing Android variant and record the resulting APK identity."""

import argparse
import hashlib
import json
from pathlib import Path
import subprocess
import sys


def sha256(path: Path) -> str:
    digest = hashlib.sha256()
    with path.open("rb") as stream:
        for chunk in iter(lambda: stream.read(1024 * 1024), b""):
            digest.update(chunk)
    return digest.hexdigest()


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--project", required=True, type=Path, help="directory containing gradlew")
    parser.add_argument("--task", required=True, help="Gradle task, e.g. :app:assembleDebug")
    parser.add_argument("--apk", required=True, type=Path, help="APK path relative to project")
    parser.add_argument("--receipt", required=True, type=Path, help="local JSON output path")
    args = parser.parse_args()
    project = args.project.resolve()
    if args.apk.is_absolute() or ".." in args.apk.parts:
        parser.error("--apk must be a path within the project")
    wrapper = project / "gradlew"
    if not wrapper.is_file():
        parser.error("gradlew not found in project")
    try:
        subprocess.run(["sh", str(wrapper), args.task], cwd=project, check=True)
        apk = (project / args.apk).resolve()
        if not apk.is_relative_to(project) or not apk.is_file():
            raise ValueError("expected APK missing or outside project")
        receipt = {"task": args.task, "apk": str(args.apk), "bytes": apk.stat().st_size,
                   "sha256": sha256(apk), "installation_verified": False,
                   "runtime_verified": False}
        args.receipt.parent.mkdir(parents=True, exist_ok=True)
        args.receipt.write_text(json.dumps(receipt, indent=2) + "\n")
    except (OSError, ValueError, subprocess.CalledProcessError) as exc:
        print(f"build failed: {exc}", file=sys.stderr)
        return 1
    print(f"Build receipt: {args.receipt}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
