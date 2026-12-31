#!/usr/bin/env python3
"""Collect local Android rendering evidence for one running app over ADB."""

import argparse
import json
from pathlib import Path
import subprocess
import sys


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--serial", required=True)
    parser.add_argument("--package", required=True)
    parser.add_argument("--output", required=True, type=Path, help="new local directory outside Git")
    parser.add_argument("--display-id", help="optional SurfaceFlinger display ID for screenshot")
    args = parser.parse_args()
    if not all(c.isalnum() or c in "._" for c in args.package) or "." not in args.package:
        parser.error("invalid Android package name")

    def adb(*command):
        return subprocess.run(["adb", "-s", args.serial, *command], capture_output=True, check=True).stdout

    try:
        adb("get-state")
        args.output.mkdir(parents=True, exist_ok=False)
        pids = adb("shell", "pidof", args.package).decode().strip().split()
        if not pids or not all(pid.isdigit() for pid in pids):
            raise ValueError("package has no running main process")
        for name, command in (
            ("window.txt", ("shell", "dumpsys", "window")),
            ("display.txt", ("shell", "dumpsys", "display")),
            ("surfaces.txt", ("shell", "dumpsys", "SurfaceFlinger", "--list")),
        ):
            (args.output / name).write_bytes(adb(*command))
        for pid in pids:
            (args.output / f"logcat-{pid}.txt").write_bytes(
                adb("logcat", "-d", "-t", "1500", f"--pid={pid}"))
        receipt = {"package": args.package, "pids_at_start": pids,
                   "screenshot_captured": False, "runtime_success": "unassessed"}
        if args.display_id:
            if not args.display_id.isdigit():
                raise ValueError("display ID must be numeric")
            png = adb("exec-out", "screencap", "-p", "-d", args.display_id)
            if not png.startswith(b"\x89PNG\r\n\x1a\n"):
                raise ValueError("screencap did not return a PNG")
            (args.output / "scene.png").write_bytes(png)
            receipt["screenshot_captured"] = True
            receipt["display_id"] = args.display_id
        (args.output / "receipt.json").write_text(json.dumps(receipt, indent=2) + "\n")
    except (OSError, ValueError, subprocess.CalledProcessError) as exc:
        print(f"capture incomplete: {exc}", file=sys.stderr)
        return 1
    print(f"Local evidence: {args.output}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
