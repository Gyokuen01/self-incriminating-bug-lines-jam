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


def validate_entry(entry: str) -> str:
    """Enforce the competition gate before anything is written.

    The gate is a single line of 1-200 characters. Fail hard with a
    clear message instead of silently writing an entry that would be
    rejected (or, worse, truncated) by the grader.
    """
    if "\n" in entry or "\r" in entry:
        raise SystemExit("gate violation: entry must be exactly one line")
    if not 1 <= len(entry) <= 200:
        raise SystemExit(
            f"gate violation: entry is {len(entry)} characters, must be 1-200"
        )
    if not entry.strip():
        raise SystemExit("gate violation: entry must not be only whitespace")
    if entry != entry.strip():
        raise SystemExit(
            "gate violation: entry must not have leading/trailing whitespace"
        )
    return entry


def write_entry(target: Path, entry: str) -> None:
    """Write the entry deterministically and verify what landed on disk.

    Writing raw bytes pins the encoding (UTF-8) and the line ending
    (exactly one LF) regardless of platform text-mode translation,
    and the read-back check catches a partial or corrupted write
    before the grader ever sees it.
    """
    payload = (entry + "\n").encode("utf-8")
    target.parent.mkdir(parents=True, exist_ok=True)
    target.write_bytes(payload)
    written = target.read_bytes()
    if written != payload:
        raise SystemExit(
            f"write verification failed: wrote {len(payload)} bytes, "
            f"read back {len(written)} bytes with different content"
        )
    # Re-validate the exact text on disk, minus its single trailing LF.
    validate_entry(written.decode("utf-8").removesuffix("\n"))


def main() -> None:
    """Write the single subject line, with no trailing explanation."""
    validate_entry(ENTRY)
    write_entry(output_path(), ENTRY)


if __name__ == "__main__":
    main()
