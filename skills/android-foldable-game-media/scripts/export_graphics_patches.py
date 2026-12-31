#!/usr/bin/env python3
"""Export selected local graphics changes as reviewable text patches.

No repository is modified. Review exported content and upstream terms before sharing.
"""

import argparse
import hashlib
import json
from pathlib import Path
import subprocess

PROFILES = {
    "doom-2016": ("Elysium-Universal-Stereo-Engine-DOOM", [
        "dm/android/CMakeLists.txt", "dm/android/app/build.gradle", "dm/android/jni_android.c",
        "dm/android/app/src/main/java/com/xiaoboluo/d2r/DoomGear.java",
        "dm/android/app/src/main/java/com/xiaoboluo/d2r/CrashLog.java",
        "dm/android/app/src/main/res/values/doom_settings.xml", "dm/android/app/src/main/res/values-es/doom_settings.xml",
        "dm/gfx/vulkan/engine/tu/sgsr2_convert.frag",
        "dm/gfx/vulkan/engine/tu/sgsr2_upscale.frag", "dm/gfx/vulkan/engine/tu/sgsr2_convert.frag.spv.inc",
        "dm/gfx/vulkan/engine/tu/sgsr2_upscale.frag.spv.inc", "dm/gfx/vulkan/engine/tu/sgsr2_upscale_hdr.frag.spv.inc", "dm/gfx/vulkan/engine/xbg_tu.h",
        "dm/android/tools/build_doom_stereo_clone.sh"], "GPL-3.0; see upstream LICENSE"),
    "doom-eternal": ("Elysium-Universal-Stereo-Engine-DOOM-Eternal", [
        "dm/android/CMakeLists.txt", "dm/android/app/build.gradle", "dm/android/vulkan_present.cpp",
        "dm/gfx/vkn/vkn_mtf.c", "dm/gfx/vkn/vkn_mtf.h", "dm/host/hle_etr_vkn_frame.c",
        "dm/host/hle_etr_vkn_pass.c", "dm/host/hle_etr_wide.c", "dm/host/hle_etr_wide.h",
        "dm/android/shaders/stereo_sbs.comp", "dm/android/shaders/stereo_sbs.comp.spv.inc", "dm/android/tools/build_eternal_stereo_clone.sh"],
        "GPL-3.0; see upstream LICENSE and LICENSE-MIT"),
    "halo4": ("Halo4Recomp-v1.2.0-SBS", [
        "third_party/rexglue/src/graphics/xnative/graphics_system.cpp",
        "third_party/rexglue/src/graphics/xnative/graphics_system.h",
        "third_party/rexglue/src/graphics/xnative/hdr_present_ps.glsl", "third_party/rexglue/src/graphics/xnative/hdr_present_ps.inc",
        "third_party/rexglue/src/graphics/xnative/shader_translator.cpp",
        "third_party/rexglue/thirdparty/XenosRecomp/XenosRecomp/shader_recompiler.cpp",
        "rexglue_glue/xd3d/d3d_hooks.cpp", "games/halo4/game.cpp", "cmake/rexglue.cmake"],
        "GPL-3.0; check nested component notices"),
    "re2": ("RE2-Remake-Shared-Data-Clone", [
        "gfx/dxvk/prepare.py", "gfx/dxvk/hp_wsi.cpp", "gfx/dxvk/stereo_present.frag",
        "android/native/android_main.c", "android/app/build.gradle.kts",
        "android/app/src/main/java/ch/plum/re2recomp/Launcher.java",
        "android/app/src/main/java/ch/plum/re2recomp/Re2Activity.java",
        "android/app/src/main/java/ch/plum/re2recomp/SharedGameClient.java",
        "android/app/src/main/java/ch/plum/re2recomp/SharedGameProvider.java",
        "android/app/src/broker", "android/app/src/clone",
        "android/app/src/main/res/values/strings.xml", "android/app/src/main/res/values-de/strings.xml",
        "runtime/src/k32_file.c", "runtime/src/modules.c", "runtime/src/ucrt.c",
        "runtime/src/ue5_compat.c", "runtime/src/w64.h"],
        "MIT; see upstream LICENSE and THIRD_PARTY_NOTICES.md"),
    "ghosts": ("ghosts-recomp-vr-workbench", [
        "CMakeLists.txt", "android/app/build.gradle.kts", "runtime/gpu/vulkan/presenter.cpp",
        "runtime/gpu/vulkan/presenter.h", "runtime/gpu/vulkan/renderer.cpp",
        "runtime/gpu/vulkan/renderer_draw.cpp", "runtime/gpu/vulkan/renderer_frame.cpp",
        "runtime/gpu/vulkan/renderer_resolve.cpp", "runtime/gpu/vulkan/renderer_state.h",
        "runtime/gpu/vulkan/shaders/sharpen.frag", "runtime/gpu/vulkan/shaders/sharpen_shaders.inc", "runtime/gpu/vulkan/sharpen.cpp",
        "runtime/gpu/vulkan/sharpen.h"], "GPL-3.0; retain AMD shader notices where applicable"),
}


def git(root, *args, allowed=(0,)):
    result = subprocess.run(["git", "-C", str(root), *args], capture_output=True)
    if result.returncode not in allowed:
        raise RuntimeError(result.stderr.decode(errors="replace"))
    return result.stdout


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--projects", required=True, type=Path)
    parser.add_argument("--output", required=True, type=Path, help="new directory")
    parser.add_argument("--profile", choices=PROFILES, action="append", required=True)
    args = parser.parse_args()
    args.output.mkdir(parents=True, exist_ok=False)
    for name in args.profile:
        folder, paths, license_note = PROFILES[name]
        root = args.projects / folder
        commit = git(root, "rev-parse", "HEAD").decode().strip()
        tracked = git(root, "diff", "--no-ext-diff", "--no-textconv", "HEAD", "--", *paths)
        untracked = git(root, "ls-files", "--others", "--exclude-standard", "--", *paths).decode().splitlines()
        patch = tracked
        for path in untracked:
            if not (root / path).is_file():
                raise ValueError(f"not a regular file: {path}")
            patch += git(root, "diff", "--no-index", "--no-ext-diff", "--", "/dev/null", path, allowed=(0, 1))
        if b"GIT binary patch" in patch or b"Binary files " in patch:
            raise ValueError(f"binary diff refused: {name}")
        out = args.output / name
        out.mkdir()
        (out / "graphics.patch").write_bytes(patch)
        for notice in ("LICENSE", "LICENSE-MIT", "THIRD_PARTY_NOTICES.md"):
            if (root / notice).is_file():
                (out / notice).write_bytes((root / notice).read_bytes())
        (out / "manifest.json").write_text(json.dumps({"base_commit": commit,
            "project": folder, "scope": paths, "license_note": license_note,
            "patch_sha256": hashlib.sha256(patch).hexdigest(),
            "generated_shader_includes": "selected tracked text includes when changed", "runtime_verified": False}, indent=2) + "\n")
    print(f"Exported for review: {args.output}")


if __name__ == "__main__":
    main()
