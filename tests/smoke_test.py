#!/usr/bin/env python3
"""Minimal public smoke test (no Node backend required)."""

from __future__ import annotations

import subprocess
import sys
from pathlib import Path


ROOT = Path(__file__).resolve().parent.parent
SCRIPT = ROOT / "code2katex.py"
OUTPUT = ROOT / "output"


def run(*args: str) -> None:
    subprocess.run([sys.executable, str(SCRIPT), *args], cwd=ROOT, check=True)


def main() -> int:
    OUTPUT.mkdir(exist_ok=True)
    js_output = OUTPUT / "_smoke_js.md"
    plain_output = OUTPUT / "_smoke_plain.md"
    try:
        run(
            "input/factorial_js.js",
            "-t",
            "test",
            "--max-lines",
            "6",
            "--tokenizer",
            "python",
            "-o",
            str(js_output),
        )
        expected = (ROOT / "tests" / "test.md").read_text(encoding="utf-8")
        actual = js_output.read_text(encoding="utf-8")
        if expected.rstrip("\n") != actual.rstrip("\n"):
            raise SystemExit("test theme output does not match tests/test.md")

        run("input/sample.txt", "-o", str(plain_output))
        plain = plain_output.read_text(encoding="utf-8")
        if "\\colorbox{#121314}" not in plain:
            raise SystemExit("plain text did not use the default 2026-dark theme")
        if "text.plain" in plain:
            raise SystemExit("scope names leaked into output")
    finally:
        for path in (js_output, plain_output):
            try:
                path.unlink()
            except FileNotFoundError:
                pass
    print("smoke test OK")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
