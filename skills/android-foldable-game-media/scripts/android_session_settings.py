#!/usr/bin/env python3
"""Read or reversibly apply Android display/animation preferences over ADB."""

import argparse
import json
from pathlib import Path
import subprocess
import sys

KEYS = {
    "window_animation_scale": "global",
    "transition_animation_scale": "global",
    "animator_duration_scale": "global",
    "min_refresh_rate": "system",
    "peak_refresh_rate": "system",
    "screen_off_timeout": "system",
}


def adb(serial, *args):
    return subprocess.run(["adb", "-s", serial, "shell", *args], check=True,
                          capture_output=True, text=True).stdout.strip()


def identity(serial):
    return {key: adb(serial, "getprop", prop) for key, prop in (
        ("model", "ro.product.model"), ("hardware_serial", "ro.serialno"))}


def read_values(serial):
    return {key: adb(serial, "settings", "get", namespace, key)
            for key, namespace in KEYS.items()}


def write_values(serial, values):
    for key, value in values.items():
        if key not in KEYS or not isinstance(value, str):
            raise ValueError("invalid snapshot key or value")
        if value != "null" and not value.replace(".", "", 1).isdigit():
            raise ValueError("invalid setting value")
    for key, value in values.items():
        if value == "null":
            adb(serial, "settings", "delete", KEYS[key], key)
        else:
            adb(serial, "settings", "put", KEYS[key], key, value)
    actual = read_values(serial)
    if any(actual[key] != value for key, value in values.items()):
        raise ValueError("Android did not retain all requested values; use the snapshot to restore")


def main():
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument("--serial", required=True)
    mode = p.add_mutually_exclusive_group()
    mode.add_argument("--apply", action="store_true")
    mode.add_argument("--restore", type=Path)
    p.add_argument("--animations", choices=("0", "0.1", "0.5", "1"))
    p.add_argument("--refresh-120", action="store_true")
    p.add_argument("--screen-hours", type=int, choices=(1, 2, 4, 8, 12, 24))
    p.add_argument("--snapshot", type=Path)
    args = p.parse_args()
    changes = {}
    if args.animations is not None:
        for key in ("window_animation_scale", "transition_animation_scale", "animator_duration_scale"):
            changes[key] = args.animations
    if args.refresh_120:
        changes.update(min_refresh_rate="120.0", peak_refresh_rate="120.0")
    if args.screen_hours is not None:
        changes["screen_off_timeout"] = str(args.screen_hours * 3600000)
    if (changes or args.snapshot) and not args.apply:
        p.error("setting options and --snapshot require --apply")
    if args.apply and (not changes or not args.snapshot):
        p.error("--apply requires settings and a new --snapshot path")
    try:
        device = identity(args.serial)
        if not all(device.values()):
            raise ValueError("cannot establish device identity")
        before = read_values(args.serial)
        if args.restore:
            saved = json.loads(args.restore.read_text())
            if saved["device"] != device:
                raise ValueError("snapshot belongs to a different device")
            write_values(args.serial, saved["values"])
        elif args.apply:
            # Exclusive creation prevents overwriting the only rollback record.
            with args.snapshot.open("x") as f:
                json.dump({"device": device, "values": before}, f, indent=2)
                f.write("\n")
            write_values(args.serial, changes)
        print(json.dumps(read_values(args.serial), indent=2))
    except (OSError, ValueError, KeyError, subprocess.CalledProcessError) as exc:
        print(f"settings operation failed: {exc}", file=sys.stderr)
        return 1
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
