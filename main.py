"""Write one self-incriminating bug-report subject line to the output file.

The joke is built like a real ticket subject: a plain complaint up front,
then the reporter's own blunder arriving in the last few words. The smart
lock is innocent; the birthday code is not, because its owner also knocked
ten years off the year it was supposed to match.
"""

import os
from pathlib import Path

ENTRY = (
    "[Bug] Smart lock won't let me in since I set the code to my "
    "birthday and knocked ten years off my age"
)


def output_path() -> Path:
    """Return the harness output path, honouring the local-test override."""
    override = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if override:
        return Path(override) / "entry.txt"
    return Path("/output/entry.txt")


def main() -> None:
    """Write the single subject line, with no trailing explanation."""
    if not 1 <= len(ENTRY) <= 200:
        raise ValueError("entry must be between 1 and 200 characters")
    if not ENTRY.strip():
        raise ValueError("entry must not be only whitespace")
    target = output_path()
    target.parent.mkdir(parents=True, exist_ok=True)
    target.write_text(ENTRY + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
