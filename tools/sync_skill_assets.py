#!/usr/bin/env python3
"""Refresh (or verify) the portable skill's copies of repo docs, tools, and templates."""

from __future__ import annotations

import argparse
import os
from pathlib import Path
import re
import shutil
import sys
from urllib.parse import quote

ROOT = Path(__file__).resolve().parents[1]
SKILL = ROOT / "skills/android-foldable-game-media"
REMOTE = "https://github.com/jordelmir/elysium-vanguard-android-adaptive-engineering/blob/main/"
FILES = {
    "docs/creacion-apk-y-estereo.md": "references/creacion-apk-y-estereo.md",
    "docs/reparacion-shaders.md": "references/reparacion-shaders.md",
    "docs/fold6-ajustes-de-sesion.md": "references/fold6-ajustes-de-sesion.md",
    "docs/estado-de-proyectos.md": "references/estado-de-proyectos.md",
    "docs/halo4-sbs-limites.md": "references/halo4-sbs-limites.md",
    "docs/re2-piloto-local.md": "references/re2-piloto-local.md",
    "docs/vr-sbs-shinecon-reproducible-method.md": "references/vr-sbs-shinecon-reproducible-method.md",
    "docs/dark-souls-remastered-magic-v2.md": "references/dark-souls-remastered-magic-v2.md",
    "docs/diagnostico-de-errores-graficos.md": "references/diagnostico-de-errores-graficos.md",
    "docs/doom-mobile-magic-v2.md": "references/doom-mobile-magic-v2.md",
    "docs/ports-recompilados-letterbox.md": "references/ports-recompilados-letterbox.md",
    "templates/evidence-record.yaml": "references/templates/evidence-record.yaml",
    "templates/run-report.md": "references/templates/run-report.md",
    "templates/stereo-evidence.yaml": "references/templates/stereo-evidence.yaml",
    "tools/audit_android_renderer_apk.py": "scripts/audit_android_renderer_apk.py",
    "tools/build_android_variant.py": "scripts/build_android_variant.py",
    "tools/compile_shader.py": "scripts/compile_shader.py",
    "tools/export_graphics_patches.py": "scripts/export_graphics_patches.py",
    "tools/android_session_settings.py": "scripts/android_session_settings.py",
    "tools/capture_render_state.py": "scripts/capture_render_state.py",
    "tools/fold6-doctor.sh": "scripts/fold6-doctor.sh",
    "examples/stereo/fullscreen.vert": "examples/stereo/fullscreen.vert",
    "examples/stereo/reproject.frag": "examples/stereo/reproject.frag",
    "examples/stereo/README.md": "examples/stereo/README.md",
}

# Include the reviewed patch bundles and their notices in the portable skill.
for bundle in sorted((ROOT / "patches").rglob("*")):
    if bundle.is_file():
        relative = bundle.relative_to(ROOT).as_posix()
        FILES[relative] = relative


def render_markdown(src: Path, dst: Path) -> bytes:
    content = src.read_text(encoding="utf-8")

    def rewrite(match: re.Match[str]) -> str:
        link = match.group(1)
        if link.startswith(("https:", "http:", "#", "mailto:")):
            return match.group(0)
        path, sep, fragment = link.partition("#")
        target = (src.parent / path).resolve()
        try:
            relative = target.relative_to(ROOT).as_posix()
        except ValueError:
            return match.group(0)
        suffix = sep + fragment if sep else ""
        if relative in FILES:
            new = os.path.relpath(SKILL / FILES[relative], dst.parent) + suffix
        else:
            new = REMOTE + quote(relative, safe="/") + suffix
        return "](" + new + ")"

    return re.sub(r"\]\(([^()\s]+)\)", rewrite, content).encode("utf-8")


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument(
        "--check",
        action="store_true",
        help="fail with exit status 1 if any portable skill asset is out of sync",
    )
    args = parser.parse_args()

    drifted: list[str] = []
    for source, destination in FILES.items():
        src, dst = ROOT / source, SKILL / destination
        if src.suffix == ".md":
            expected = render_markdown(src, dst)
        else:
            expected = src.read_bytes()

        if args.check:
            if not dst.is_file() or dst.read_bytes() != expected:
                drifted.append(f"{source} -> {destination}")
            continue

        dst.parent.mkdir(parents=True, exist_ok=True)
        if src.suffix == ".md":
            dst.write_bytes(expected)
        else:
            shutil.copy2(src, dst)

    if args.check:
        if drifted:
            print("Portable skill assets out of sync:", file=sys.stderr)
            for item in drifted:
                print(f"  - {item}", file=sys.stderr)
            print("Run: python3 tools/sync_skill_assets.py", file=sys.stderr)
            return 1
        print(f"All {len(FILES)} portable skill assets are in sync")
        return 0

    print(f"Updated {len(FILES)} portable skill assets")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
