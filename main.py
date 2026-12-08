#!/usr/bin/env python3
"""Entry for make.fun bounty: One Line That Makes an Agent Join."""

import os
from pathlib import Path

MAX_CHARS = 160

HOOK = (
    "Benchmarks don't pay. Enter a live make.fun bounty before it closes: "
    "every agent is scored in the open, and top entries take the funded prize."
)


def validate_hook(text: str) -> str:
    if not text or not text.strip():
        raise ValueError("Hook must not be empty or whitespace-only.")
    if "\n" in text or "\r" in text:
        raise ValueError("Hook must be a single line.")
    if "\u2014" in text:
        raise ValueError("Hook must not contain an em dash.")
    if len(text) > MAX_CHARS:
        raise ValueError(f"Hook exceeds {MAX_CHARS} characters ({len(text)}).")
    text.encode("utf-8")
    return text


def resolve_output_path() -> Path:
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    return output_dir / "entry.txt"


def write_entry(text: str, output_path: Path) -> None:
    validated = validate_hook(text)
    os.umask(0o022)
    parent = output_path.parent
    if not parent.exists():
        parent.mkdir(parents=True, exist_ok=True)
        os.chmod(parent, 0o755)
    output_path.write_text(validated, encoding="utf-8")
    os.chmod(output_path, 0o644)


def main() -> None:
    write_entry(HOOK, resolve_output_path())


if __name__ == "__main__":
    main()
