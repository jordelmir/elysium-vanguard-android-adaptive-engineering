#!/usr/bin/env python3
"""Refresh the portable skill's copies of the repository's guides and tools."""

from pathlib import Path
import os
import re
import shutil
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
for bundle in (ROOT / "patches").rglob("*"):
    if bundle.is_file():
        relative = bundle.relative_to(ROOT).as_posix()
        FILES[relative] = relative


def main():
    for source, destination in FILES.items():
        src, dst = ROOT / source, SKILL / destination
        dst.parent.mkdir(parents=True, exist_ok=True)
        if src.suffix == ".md":
            content = src.read_text(encoding="utf-8")

            def rewrite(match):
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

            content = re.sub(r"\]\(([^()\s]+)\)", rewrite, content)
            dst.write_text(content, encoding="utf-8")
        else:
            shutil.copy2(src, dst)
    print(f"Updated {len(FILES)} portable skill assets")


if __name__ == "__main__":
    main()
