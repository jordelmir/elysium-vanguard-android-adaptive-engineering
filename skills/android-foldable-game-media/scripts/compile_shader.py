#!/usr/bin/env python3
"""Compile GLSL to SPIR-V and validate it with the selected Vulkan target."""

import argparse
from pathlib import Path
import subprocess
import sys
import tempfile


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("source", type=Path)
    parser.add_argument("--output", required=True, type=Path)
    parser.add_argument("--stage", choices=("vert", "frag", "comp"), required=True)
    parser.add_argument("--target", choices=("vulkan1.1", "vulkan1.2", "vulkan1.3"), default="vulkan1.1")
    parser.add_argument("--define", action="append", default=[], help="GLSL macro, e.g. NAME=1")
    args = parser.parse_args()
    if not args.source.is_file():
        parser.error("source file does not exist")
    if args.source.resolve() == args.output.resolve():
        parser.error("output must differ from source")
    try:
        args.output.parent.mkdir(parents=True, exist_ok=True)
        # Publish the output only after validation succeeds.
        with tempfile.TemporaryDirectory(dir=args.output.parent) as temp:
            binary = Path(temp) / "shader.spv"
            subprocess.run(["glslangValidator", "-V", "--target-env", args.target,
                            "-S", args.stage, *["-D" + d for d in args.define],
                            str(args.source.resolve()), "-o", str(binary.resolve())], check=True)
            subprocess.run(["spirv-val", "--target-env", args.target, str(binary)], check=True)
            binary.replace(args.output)
    except (OSError, subprocess.CalledProcessError) as exc:
        print(f"shader build failed: {exc}", file=sys.stderr)
        return 1
    print(f"Validated SPIR-V: {args.output}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
