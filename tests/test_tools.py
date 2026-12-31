#!/usr/bin/env python3
"""Unit tests for repository Python tools (stdlib only)."""

from __future__ import annotations

from pathlib import Path
import struct
import subprocess
import sys
import tempfile
import unittest
import zipfile

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "tools"))

import patch_viewport  # noqa: E402


RENDERER_SMALI = """\
.class public Lcom/winlator/cmod/renderer/ViewTransformation;
.super Ljava/lang/Object;

.method public constructor <init>()V
    .locals 0
    invoke-direct {p0}, Ljava/lang/Object;-><init>()V
    return-void
.end method

.method public update(IIII)V
    .locals 4
    invoke-static {v0, v1}, Ljava/lang/Math;->min(FF)F
    move-result v0
    return-void
.end method

.method public untouched()V
    .locals 0
    invoke-static {v0, v1}, Ljava/lang/Math;->min(FF)F
    return-void
.end method
"""

TOUCH_SMALI = """\
.class public Lcom/winlator/cmod/widget/TouchpadView;
.super Landroid/view/View;

.method private header()V
    .locals 0
    return-void
.end method

.method public updateXform(IIII)V
    .locals 4
    if-nez v2, :cond_0
    return-void
    :cond_0
    return-void
.end method

.method private footer()V
    .locals 0
    return-void
.end method
"""


def make_elf_header(elf_class: int = 2, machine: int = 183, endian: int = 1) -> bytes:
    header = bytearray(64)
    header[0:4] = b"\x7fELF"
    header[4] = elf_class
    header[5] = endian
    fmt = "<H" if endian == 1 else ">H"
    struct.pack_into(fmt, header, 18, machine)
    return bytes(header)


def make_test_apk(path: Path, abi: str, libs: list[tuple[str, bytes]]) -> None:
    with zipfile.ZipFile(path, "w") as zf:
        for name, payload in libs:
            zf.writestr(f"lib/{abi}/{name}", payload)


class PatchViewportTests(unittest.TestCase):
    def test_dry_run_does_not_modify_files(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            base = Path(tmp)
            r = base / "ViewTransformation.smali"
            t = base / "TouchpadView.smali"
            r.write_text(RENDERER_SMALI, encoding="utf-8")
            t.write_text(TOUCH_SMALI, encoding="utf-8")

            msg_r = patch_viewport.patch_renderer(r, False)
            msg_t = patch_viewport.patch_touch(t, False)

            self.assertEqual(msg_r, "renderer: min scale -> max scale")
            self.assertIn("aligned with cover mode", msg_t)
            self.assertEqual(r.read_text(encoding="utf-8"), RENDERER_SMALI)
            self.assertEqual(t.read_text(encoding="utf-8"), TOUCH_SMALI)

    def test_apply_preserves_surrounding_methods_and_is_idempotent(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            base = Path(tmp)
            r = base / "ViewTransformation.smali"
            t = base / "TouchpadView.smali"
            r.write_text(RENDERER_SMALI, encoding="utf-8")
            t.write_text(TOUCH_SMALI, encoding="utf-8")

            patch_viewport.patch_renderer(r, True)
            patch_viewport.patch_touch(t, True)

            expected_r = RENDERER_SMALI.replace(
                "Ljava/lang/Math;->min(FF)F",
                "Ljava/lang/Math;->max(FF)F",
                1,
            )
            expected_t = TOUCH_SMALI.replace(
                "    if-nez v2, :cond_0",
                "    nop\n    nop",
                1,
            )
            self.assertEqual(r.read_text(encoding="utf-8"), expected_r)
            self.assertEqual(t.read_text(encoding="utf-8"), expected_t)

            # Second pass must be idempotent and leave files untouched.
            self.assertIn("already", patch_viewport.patch_renderer(r, True))
            self.assertIn("already", patch_viewport.patch_touch(t, True))
            self.assertEqual(r.read_text(encoding="utf-8"), expected_r)
            self.assertEqual(t.read_text(encoding="utf-8"), expected_t)

    def test_apply_preserves_crlf_endings(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            base = Path(tmp)
            r = base / "ViewTransformation.smali"
            t = base / "TouchpadView.smali"
            crlf_r = RENDERER_SMALI.replace("\n", "\r\n")
            crlf_t = TOUCH_SMALI.replace("\n", "\r\n")
            r.write_bytes(crlf_r.encode("utf-8"))
            t.write_bytes(crlf_t.encode("utf-8"))

            patch_viewport.patch_renderer(r, True)
            patch_viewport.patch_touch(t, True)

            self.assertEqual(
                r.read_bytes().decode("utf-8"),
                crlf_r.replace("Ljava/lang/Math;->min(FF)F", "Ljava/lang/Math;->max(FF)F", 1),
            )
            self.assertEqual(
                t.read_bytes().decode("utf-8"),
                crlf_t.replace("    if-nez v2, :cond_0", "    nop\r\n    nop", 1),
            )

    def test_fails_closed_when_anchor_missing_or_duplicated(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            r = Path(tmp) / "ViewTransformation.smali"
            r.write_text(
                RENDERER_SMALI.replace("min(FF)F", "abs(F)F", 1),
                encoding="utf-8",
            )
            with self.assertRaises(ValueError):
                patch_viewport.patch_renderer(r, False)

            dup = Path(tmp) / "Dup.smali"
            dup.write_text(
                RENDERER_SMALI + "\n.method public update(IIII)V\n.end method\n",
                encoding="utf-8",
            )
            with self.assertRaises(ValueError):
                patch_viewport.patch_renderer(dup, False)


class AuditAndroidRendererApkTests(unittest.TestCase):
    SCRIPT = str(ROOT / "tools" / "audit_android_renderer_apk.py")
    HOOKS = (
        "libmain_hook.so",
        "libfile_redirect_hook.so",
        "libgsl_alloc_hook.so",
        "libhook_impl.so",
    )

    def run_audit(self, apk: Path, *extra: str) -> subprocess.CompletedProcess[str]:
        return subprocess.run(
            [sys.executable, self.SCRIPT, str(apk), *extra],
            capture_output=True,
            text=True,
            check=False,
        )

    def test_valid_arm64_apk_with_hooks_passes(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            apk = Path(tmp) / "ok.apk"
            elf64 = make_elf_header(2, 183, 1)
            make_test_apk(apk, "arm64-v8a", [("libdm.so", elf64)] + [(h, elf64) for h in self.HOOKS])
            res = self.run_audit(apk)
            self.assertEqual(res.returncode, 0, res.stdout + res.stderr)
            self.assertIn("static package preflight passed", res.stdout)

    def test_wrong_abi_fails(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            apk = Path(tmp) / "bad_abi.apk"
            arm32 = make_elf_header(1, 40, 1)
            make_test_apk(apk, "arm64-v8a", [("libdm.so", arm32)])
            res = self.run_audit(apk, "--skip-hooks")
            self.assertEqual(res.returncode, 1)
            self.assertIn("does not match expected arm64-v8a", res.stdout)

    def test_duplicate_zip_entry_fails(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            apk = Path(tmp) / "dup.apk"
            elf64 = make_elf_header(2, 183, 1)
            make_test_apk(apk, "arm64-v8a", [("libdm.so", elf64), ("libdm.so", elf64)])
            res = self.run_audit(apk, "--skip-hooks")
            self.assertEqual(res.returncode, 1)
            self.assertIn("duplicate ZIP entries", res.stdout)

    def test_missing_renderer_fails(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            apk = Path(tmp) / "empty.apk"
            make_test_apk(apk, "arm64-v8a", [("libother.so", make_elf_header())])
            res = self.run_audit(apk)
            self.assertEqual(res.returncode, 1)
            self.assertIn("renderer library was not found", res.stdout)


if __name__ == "__main__":
    unittest.main()
