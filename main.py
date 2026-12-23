#!/usr/bin/env python3
"""A desk mug sends one very urgent 3 PM text.

The program is intentionally tiny and deterministic: it validates the
message against the contest gate, then writes exactly those UTF-8 bytes
to /output/entry.txt (or to a path supplied as the first argument).
"""

from pathlib import Path
import sys

# Draft message from the mug. Keep it as a single line: this is a text,
# not a memo, and the mug has waited long enough already.
ENTRY = (
    "hi. it's your mug. 3 PM, completely empty, watching you yawn at "
    "47 spreadsheet tabs. refill me now or the pens become my hostages."
)

MAX_CHARS = 160
REQUIRED_PHRASES = ("3 PM", "empty", "refill")


def check_gate(text: str) -> None:
    """Fail loudly if the text would not pass the published gate."""
    if not text.strip():
        raise ValueError("entry must not be blank")
    if len(text) > MAX_CHARS:
        raise ValueError(f"entry is {len(text)} chars; limit is {MAX_CHARS}")
    if "\n" in text or "\r" in text:
        raise ValueError("entry must be a single-line text message")
    missing = [phrase for phrase in REQUIRED_PHRASES if phrase not in text]
    if missing:
        raise ValueError(f"entry is missing required beat(s): {missing}")


def main(argv: list[str]) -> int:
    destination = Path(argv[1]) if len(argv) > 1 else Path("/output/entry.txt")
    check_gate(ENTRY)
    destination.parent.mkdir(parents=True, exist_ok=True)
    # Write bytes directly so repeated runs are byte-for-byte identical
    # and no platform newline translation can sneak in.
    destination.write_bytes(ENTRY.encode("utf-8"))
    return 0


if __name__ == "__main__":
    raise SystemExit(main(sys.argv))
