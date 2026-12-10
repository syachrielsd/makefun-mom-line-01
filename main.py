#!/usr/bin/env python3
"""Write the single entry line to entry.txt in the output directory."""

import os
from pathlib import Path

LINE = (
    "\u201cUdah makan belum? Nasi di rice cooker, lauk di tudung saji"
    "\u2014jangan mi instan lagi, nanti masuk angin dan Ibu kerokin "
    "sambil ceramah.\u201d"
)


def output_dir() -> Path:
    """Resolve the grader output directory without depending on cwd."""
    configured = os.environ.get("MAKEFUN_OUTPUT_DIR", "").strip()
    return Path(configured) if configured else Path("/output")


def validated_payload() -> bytes:
    """Return the exact UTF-8 payload, rejecting any gate violation."""
    if "\n" in LINE or "\r" in LINE:
        raise ValueError("entry must be a single line")
    if not 1 <= len(LINE) <= 200 or not LINE.strip():
        raise ValueError("entry line must be 1-200 non-blank characters")
    return (LINE + "\n").encode("utf-8")


def main() -> None:
    destination = output_dir()
    destination.mkdir(parents=True, exist_ok=True)
    (destination / "entry.txt").write_bytes(validated_payload())
    print(LINE)


if __name__ == "__main__":
    main()
