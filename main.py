#!/usr/bin/env python3
"""Santa wrong-gift excuse, rewritten by hand on 2026-12-24.

Santa's excuse lands in entry.txt inside
$MAKEFUN_OUTPUT_DIR (or /output in the grader) once its
length passes the gate and the write is read back.
"""
import os
import sys

EXCUSE = (
    "Sorry, your name was on the nice list in pencil, the reindeer "
    "sneezed at 30,000 feet, and by the time the glitter settled you "
    "were legally a Thomas who loves socks."
)
MAXIMUM = 200


def screen(text):
    if not text.strip():
        return "excuse missing"
    if len(text) > MAXIMUM:
        return f"excuse is {len(text)} characters, max {MAXIMUM}"
    return None


def place(text):
    home = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(home, exist_ok=True)
    location = os.path.join(home, "entry.txt")
    raw = (text + "\n").encode("utf-8")
    with open(location, "wb") as sink:
        sink.write(raw)
    os.chmod(location, 0o644)
    with open(location, "rb") as sink:
        if sink.read() != raw:
            return "placed excuse failed verification"
    print(f"placed {len(text)} characters into entry.txt")
    return None


def main():
    fault = screen(EXCUSE) or place(EXCUSE)
    if fault:
        print(fault, file=sys.stderr)
        return 1
    return 0


if __name__ == "__main__":
    sys.exit(main())
