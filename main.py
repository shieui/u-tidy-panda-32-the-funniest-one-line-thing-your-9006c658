#!/usr/bin/env python3
"""The funniest one-line thing a laptop says before dying.

Writes a single line (1-200 characters) to entry.txt under the output
directory (MAKEFUN_OUTPUT_DIR, default /output). Deterministic, standard
library only, no network, no external binaries.

The entry line is validated before it is written: it must be one line,
non-whitespace, and 1-200 characters long. After writing, the file is
read back and compared byte-for-byte with the intended content; any
mismatch fails loudly instead of silently shipping a wrong entry.
"""

import os
import sys

LINE = "Your search history dies with me. You're welcome."

MAX_LENGTH = 200


def validate_line(line: str) -> None:
    """Fail loudly if the entry line breaks the competition's rules."""
    if not line:
        raise ValueError("entry line must not be empty")
    if line != line.strip():
        raise ValueError("entry line must not have leading or trailing whitespace")
    if "\n" in line or "\r" in line:
        raise ValueError("entry line must be a single line")
    if len(line) > MAX_LENGTH:
        raise ValueError(
            f"entry line is {len(line)} chars, over the {MAX_LENGTH} limit"
        )


def output_path() -> str:
    """Honour MAKEFUN_OUTPUT_DIR; fall back to the default /output."""
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    return os.path.join(out_dir, "entry.txt")


def main() -> int:
    try:
        validate_line(LINE)
    except ValueError as exc:
        print(f"error: invalid entry line: {exc}", file=sys.stderr)
        return 1

    path = output_path()
    os.makedirs(os.path.dirname(path), exist_ok=True)
    data = LINE.encode("utf-8")
    with open(path, "wb") as f:
        f.write(data)

    # Read-back verify: the written file must be byte-identical.
    with open(path, "rb") as f:
        written = f.read()
    if written != data:
        print(
            f"error: read-back mismatch in {path}: "
            f"wrote {len(data)} bytes, read {len(written)} bytes",
            file=sys.stderr,
        )
        return 1

    print(f"wrote {len(data)} bytes to {path}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
