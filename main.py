"""Placard from 3026 — a make.fun entry.

A year-3026 museum wall card for an ordinary 2026 household object:
the television remote control. It is deadpan, specific, and one
sentence long: forty-seven buttons, four ever used, it changed
channels from across the room, and it vanished into the sofa
cushions several times a week, its disappearance blamed, without
evidence, on the dog. This program writes that single placard to
entry.txt using the standard library only, so the sealed gate can
read it back byte for byte.
"""

import os
import sys

PLACARD = (
    "Remote Control, 2026: a black slab of forty-seven buttons, of "
    "which a household used four, that changed television channels "
    "from across the room and vanished between sofa cushions several "
    "times a week, its disappearance blamed, without evidence, on "
    "the dog."
)

MAX_CHARS = 280


def acceptable(text):
    if not text or text != text.strip():
        return False
    if "\n" in text or "\r" in text:
        return False
    # The placard is one sentence: exactly one full stop, the final one.
    if text.count(".") != 1 or not text.endswith("."):
        return False
    if len(text) > MAX_CHARS:
        return False
    return all(c.isprintable() for c in text)


def main():
    if not acceptable(PLACARD):
        sys.exit("placard fails the gate: not 1-280 printable chars")
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="") as handle:
        handle.write(PLACARD)
    os.chmod(path, 0o644)
    with open(path, "r", encoding="utf-8") as handle:
        written = handle.read()
    if written != PLACARD or not acceptable(written):
        sys.exit("read-back mismatch: entry.txt is not the placard")
    print("wrote %d chars to %s (gate: 1-%d printable chars)" % (len(PLACARD), path, MAX_CHARS))


if __name__ == "__main__":
    main()
