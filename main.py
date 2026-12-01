"""Standup Alibi Sprint entry.

Writes one funny excuse for missing the morning standup to entry.txt
in MAKEFUN_OUTPUT_DIR (falling back to /output).
"""

import os

ENTRY_TEXT = "PLACEHOLDER"


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    out_path = os.path.join(out_dir, "entry.txt")
    with open(out_path, "w", encoding="utf-8") as f:
        f.write(ENTRY_TEXT)


if __name__ == "__main__":
    main()
