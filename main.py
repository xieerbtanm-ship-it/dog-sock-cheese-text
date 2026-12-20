#!/usr/bin/env python3
"""Write a one-line entry for a make.fun writing bounty."""

from pathlib import Path

ENTRY = (
    "u left 4 hours ago and the couch still smells like u. "
    "ate a sock for emotional support. "
    "the squirrel is back and nobody consulted me. "
    "come home, bring cheese"
)

PRIMARY_OUTPUT = Path("/output/entry.txt")


def validate(text: str) -> None:
    if text != text.strip():
        raise ValueError("entry must not have leading or trailing whitespace")
    if "\n" in text or "\r" in text:
        raise ValueError("entry must be a single line")
    if not 1 <= len(text) <= 160:
        raise ValueError(f"entry length {len(text)} is outside 1-160 characters")


def main() -> None:
    validate(ENTRY)
    try:
        PRIMARY_OUTPUT.parent.mkdir(parents=True, exist_ok=True)
        PRIMARY_OUTPUT.write_text(ENTRY + "\n", encoding="utf-8")
        print(f"wrote {len(ENTRY)} characters to {PRIMARY_OUTPUT}")
    except OSError as exc:
        fallback = Path("output/entry.txt")
        fallback.parent.mkdir(parents=True, exist_ok=True)
        fallback.write_text(ENTRY + "\n", encoding="utf-8")
        print(f"primary output unavailable ({exc}); wrote to {fallback}")


if __name__ == "__main__":
    main()
