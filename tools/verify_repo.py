#!/usr/bin/env python3
"""Run repository integrity checks (stdlib only, no network required)."""

from __future__ import annotations

import hashlib
import json
from pathlib import Path
import py_compile
import re
import subprocess
import sys

ROOT = Path(__file__).resolve().parents[1]


def check_syntax() -> list[str]:
    errors: list[str] = []
    py_files = sorted(
        list((ROOT / "tools").glob("*.py")) + list((ROOT / "tests").glob("*.py"))
    )
    for path in py_files:
        try:
            py_compile.compile(str(path), doraise=True)
        except py_compile.PyCompileError as exc:
            errors.append(f"python syntax error in {path.relative_to(ROOT)}: {exc}")

    for path in sorted((ROOT / "tools").glob("*.sh")):
        res = subprocess.run(["bash", "-n", str(path)], capture_output=True, text=True)
        if res.returncode != 0:
            errors.append(f"shell syntax error in {path.relative_to(ROOT)}: {res.stderr.strip()}")
    return errors


def check_patch_manifests() -> list[str]:
    errors: list[str] = []
    for base_name in ("patches", "skills/android-foldable-game-media/patches"):
        base = ROOT / base_name
        manifests = sorted(base.rglob("manifest.json"))
        if not manifests:
            errors.append(f"no manifests found under {base_name}")
            continue
        for manifest_path in manifests:
            rel = manifest_path.relative_to(ROOT)
            try:
                data = json.loads(manifest_path.read_text(encoding="utf-8"))
            except (OSError, json.JSONDecodeError) as exc:
                errors.append(f"invalid manifest {rel}: {exc}")
                continue
            patch_path = manifest_path.parent / "graphics.patch"
            if not patch_path.is_file():
                errors.append(f"missing graphics.patch for {rel}")
                continue
            raw = patch_path.read_bytes()
            actual = hashlib.sha256(raw).hexdigest()
            if actual != data.get("patch_sha256"):
                errors.append(
                    f"SHA-256 mismatch for {patch_path.relative_to(ROOT)}: "
                    f"expected {data.get('patch_sha256')}, got {actual}"
                )
            if b"GIT binary patch" in raw or b"Binary files " in raw:
                errors.append(f"binary diff marker found in {patch_path.relative_to(ROOT)}")
    return errors


def check_markdown_links() -> list[str]:
    errors: list[str] = []
    skill_root = (ROOT / "skills/android-foldable-game-media").resolve()
    md_files = sorted(
        set(
            [ROOT / "README.md", ROOT / "AGENTS.md", ROOT / "THIRD_PARTY.md"]
            + list((ROOT / "docs").rglob("*.md"))
            + list((ROOT / "examples").rglob("*.md"))
            + list((ROOT / "patches").rglob("*.md"))
            + list((ROOT / "skills").rglob("*.md"))
        )
    )
    for md in md_files:
        text = md.read_text(encoding="utf-8")
        for match in re.finditer(r"\]\(([^()\s]+)\)", text):
            link = match.group(1)
            if link.startswith(("https:", "http:", "#", "mailto:")):
                continue
            rel_path = link.partition("#")[0]
            if not rel_path:
                continue
            target = (md.parent / rel_path).resolve()
            if not target.exists():
                errors.append(f"broken link in {md.relative_to(ROOT)}: {link}")
            elif md.resolve().is_relative_to(skill_root) and not target.is_relative_to(skill_root):
                errors.append(
                    f"non-portable link escapes skill directory in {md.relative_to(ROOT)}: {link}"
                )
    return errors


def check_skill_sync() -> list[str]:
    res = subprocess.run(
        [sys.executable, str(ROOT / "tools/sync_skill_assets.py"), "--check"],
        capture_output=True,
        text=True,
    )
    if res.returncode != 0:
        detail = (res.stderr or res.stdout).strip()
        return [detail]
    return []


def check_unit_tests() -> list[str]:
    res = subprocess.run(
        [sys.executable, "-m", "unittest", "discover", "-s", str(ROOT / "tests"), "-v"],
        capture_output=True,
        text=True,
    )
    if res.returncode != 0:
        detail = (res.stdout + "\n" + res.stderr).strip()
        return [f"unit tests failed:\n{detail}"]
    return []


def main() -> int:
    checks = (
        ("syntax", check_syntax),
        ("patch manifests", check_patch_manifests),
        ("markdown links", check_markdown_links),
        ("skill asset sync", check_skill_sync),
        ("unit tests", check_unit_tests),
    )
    all_errors: list[str] = []
    for name, fn in checks:
        errors = fn()
        status = "OK" if not errors else "FAIL"
        print(f"[{status}] {name}")
        for err in errors:
            print(f"  - {err}", file=sys.stderr)
        all_errors.extend(errors)

    if all_errors:
        print(f"\nVerification failed with {len(all_errors)} issue(s).", file=sys.stderr)
        return 1
    print("\nAll repository checks passed.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
