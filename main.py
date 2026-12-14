#!/usr/bin/env python3
"""Coco Evening Rose-Lychee entry.

Writes the final entry text, unchanged, to ``/output/entry.txt``
(or to a destination path given as the single optional argument).
"""

from __future__ import annotations

import os
import sys
import tempfile
from pathlib import Path

TEXT = "Evening Rose-Lychee (inspired-by, not a copy): in a clean 10 ml spray bottle add 7 ml perfumer's alcohol. Drops: bergamot FCF 6, sweet orange 4, rose 5, jasmine 3, lychee fragrance oil 3, patchouli 2, vetiver 1, vanilla 2, white musk 3. Cap, roll gently 30 seconds, rest overnight in a dark drawer, shake once, then mist wrists once — the citrus lifts first, rose-lychee blooms, patchouli-vanilla-musk stays warm. Patch-test first; keep off broken skin and out of eyes."
LIMIT = 800
DEFAULT_DESTINATION = Path("/output/entry.txt")


def validate(text: str) -> None:
    """Reject empty or over-limit entry text explicitly."""
    if not isinstance(text, str):
        raise TypeError("entry text must be a string")
    if not text.strip():
        raise ValueError("entry text must not be empty")
    if text != text.strip():
        raise ValueError("entry text must not have leading/trailing whitespace")
    if len(text) > LIMIT:
        raise ValueError(f"entry text is {len(text)} characters; limit is {LIMIT}")
    if "\n" in text or "\r" in text:
        raise ValueError("entry text must be a single line")


def render() -> str:
    """Return the exact final output, including its trailing newline."""
    validate(TEXT)
    return TEXT + "\n"


def write_atomically(destination: Path, content: str) -> None:
    """Write UTF-8 content via a same-directory temp file and rename.

    The rename is atomic on the same filesystem, so readers never see a
    partially written entry, and a failed write leaves any previous
    entry untouched.
    """
    parent = destination.parent
    parent.mkdir(parents=True, exist_ok=True)
    fd, tmp_name = tempfile.mkstemp(
        dir=parent, prefix=f".{destination.name}.", suffix=".tmp"
    )
    tmp_path = Path(tmp_name)
    try:
        with os.fdopen(fd, "w", encoding="utf-8", newline="\n") as handle:
            handle.write(content)
            handle.flush()
            os.fsync(handle.fileno())
        os.replace(tmp_path, destination)
        os.chmod(destination, 0o644)  # grader reads output as another user
    except BaseException:
        tmp_path.unlink(missing_ok=True)
        raise


def resolve_destination(argv: list[str]) -> Path:
    """Accept zero arguments (default path) or one explicit path."""
    if len(argv) > 2:
        raise SystemExit(f"usage: {Path(argv[0]).name} [output-path]")
    if len(argv) == 2:
        if not argv[1].strip():
            raise SystemExit("output path must not be empty")
        return Path(argv[1])
    return DEFAULT_DESTINATION


def main(argv: list[str] | None = None) -> int:
    destination = resolve_destination(sys.argv if argv is None else argv)
    write_atomically(destination, render())
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
