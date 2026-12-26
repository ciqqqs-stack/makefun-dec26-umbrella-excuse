#!/usr/bin/env python3
"""Write the umbrella's one-sentence excuse to entry.txt."""

import os
from pathlib import Path

ENTRY = (
    "Honestly, that gust flipped me inside out at the crosswalk because "
    "you were holding me like a selfie stick while texting the group chat, "
    "and I refuse to die for a thumbs-up emoji."
)


def main() -> None:
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(ENTRY + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
