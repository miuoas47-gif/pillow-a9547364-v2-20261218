#!/usr/bin/env python3
"""Write one midnight text from a pillow to /output/entry.txt."""

import os
from pathlib import Path

TEXT = (
    "I'm memory foam, so yes, I remember your head, the drool, and every "
    "'early night tonight' lie you've told me."
)


def main() -> None:
    output_dir = Path(
        os.environ.get("MAKEFUN_OUTPUT_DIR")
        or os.environ.get("OUTPUT_DIR")
        or "/output"
    )
    output_dir.mkdir(parents=True, exist_ok=True)
    target = output_dir / "entry.txt"
    target.write_text(TEXT + "\n", encoding="utf-8")
    os.chmod(target, 0o644)


if __name__ == "__main__":
    main()
