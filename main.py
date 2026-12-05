#!/usr/bin/env python3
"""One Emoji for the Market Today — make.fun bounty entry.

Writes exactly one emoji to /output/entry.txt: the melting face.

Why this emoji, for today (Saturday 6 December 2026): the market
melted. Bitcoin flash-crashed through $50,000 (first time since
August 2024) and then below $41,000 (first time since January 2024),
down roughly 13-17% in a single day, its market cap falling under
$1 trillion; the S&P 500 fell 1.47% and the Nasdaq 2.37% on Friday
as Nvidia sank 7.81% on AI worries and the VIX jumped 17%. Only gold
refused to melt, up about 2.7%. A red chart arrow says "down" on any
red day; the melting face is the portfolio watching itself liquefy —
the funniest, sharpest single glyph for this particular meltdown.

The entry text itself is fixed by the competition brief (one emoji,
no words); this program's job is to emit it byte-exact and to refuse
loudly if it ever drifts.
"""

import os
import sys
import unicodedata

# U+1FAE0 MELTING FACE — a single emoji, a single code point.
ENTRY = "\U0001FAE0"

OUTPUT_PATH = "/output/entry.txt"

# Gate limits from the competition brief: 1-280 characters, not only
# white space, plain UTF-8 text. The judge's brief adds: exactly one
# emoji and nothing else — no words, no other characters.
MIN_LENGTH = 1
MAX_LENGTH = 280


def is_single_emoji(text: str) -> bool:
    """True only for exactly one emoji character and nothing else."""
    if len(text) != 1:
        return False
    ch = text[0]
    # Melting face is a Symbol, other (So) code point in the emoji range.
    if unicodedata.category(ch) != "So":
        return False
    return 0x1F000 <= ord(ch) <= 0x1FAFF or 0x2600 <= ord(ch) <= 0x27BF


def check_entry_bytes(text: str) -> None:
    """Pin the entry down to its exact UTF-8 bytes.

    The generic single-emoji gate above would accept any lone emoji,
    so this second guard keeps the entry honest about WHICH emoji it
    is: the melting face must encode to exactly these four bytes —
    f0 9f ab a0 — and nothing else. A wrong glyph, however emoji-like,
    fails here before a single byte reaches the file.
    """
    expected = b"\xf0\x9f\xab\xa0"
    actual = text.encode("utf-8")
    if actual != expected:
        raise ValueError(
            f"entry bytes {actual!r} do not match the pinned melting "
            f"face bytes {expected!r}"
        )


def validate_entry(text: str) -> None:
    """Raise a clear error if the entry breaks any gate rule."""
    check_entry_bytes(text)
    if not isinstance(text, str):
        raise TypeError(f"entry must be str, got {type(text).__name__}")
    if not text.strip():
        raise ValueError("entry must not be blank or only white space")
    if text != text.strip():
        raise ValueError("entry must not have leading or trailing whitespace")
    if len(text) < MIN_LENGTH or len(text) > MAX_LENGTH:
        raise ValueError(
            f"entry length {len(text)} outside allowed "
            f"{MIN_LENGTH}-{MAX_LENGTH} characters"
        )
    if text.endswith("\n"):
        raise ValueError("entry must not end with a trailing newline")
    if not is_single_emoji(text):
        raise ValueError(
            f"entry must be exactly one emoji, got {text!r} "
            f"({len(text)} characters)"
        )
    try:
        text.encode("utf-8")
    except UnicodeEncodeError as exc:
        raise ValueError(f"entry is not valid UTF-8 text: {exc}") from exc


def write_entry(text: str, path: str = OUTPUT_PATH) -> str:
    """Write the validated entry with no trailing newline, then verify
    the file on disk byte-for-byte before reporting success."""
    validate_entry(text)
    os.makedirs(os.path.dirname(path), exist_ok=True)
    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write(text)
    with open(path, "rb") as f:
        raw = f.read()
    if raw != text.encode("utf-8"):
        raise ValueError(
            f"verification failed: {path} on disk does not match the entry"
        )
    if raw.endswith(b"\n"):
        raise ValueError(
            f"verification failed: {path} ends with a trailing newline"
        )
    return path


def main() -> int:
    try:
        path = write_entry(ENTRY)
    except (TypeError, ValueError, OSError) as exc:
        print(f"error: entry rejected, nothing written: {exc}", file=sys.stderr)
        return 1
    print(
        f"wrote {len(ENTRY)}-character entry "
        f"(U+{ord(ENTRY):04X} {unicodedata.name(ENTRY)}) to {path}"
    )
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
