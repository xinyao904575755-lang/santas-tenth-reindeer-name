#!/usr/bin/env python3
"""Name Santa's Tenth Reindeer — one line, at most 280 characters.

A brand new name for the tenth reindeer plus the reason Santa chose it.
Judged on how delightful and memorable the name is, how charming the
reason is, creativity, and grammar. Must be a single line, 1-280 chars,
and must not reuse any of the nine existing names.
"""

import os
import stat

# Candidates: (name, reason). Judged against the brief:
#   1. delightful, memorable name a child would repeat for years
#   2. charming reason, true to Santa's voice
#   3. real creativity, not a twist on an existing name or a tired pun
#   4. clear, correct English
CANDIDATES = [
    (
        "Jingle",
        "Santa needed a reindeer whose harness bells ring in perfect time, "
        "so the whole team keeps the beat on Christmas Eve.",
    ),
    (
        "Maple",
        "Santa chose the reindeer who smells faintly of syrup and pancakes, "
        "so every rooftop landing feels like Christmas morning breakfast.",
    ),
    (
        "Noel",
        "Santa chose the reindeer born on Christmas Eve itself, whose very "
        "first sound was a sleigh bell ringing.",
    ),
    (
        "Cocoa",
        "Santa chose the reindeer who warms cold hands with her breath, like "
        "a mug of hot chocolate on the longest night of the year.",
    ),
    (
        "Bumble",
        "Santa chose the clumsy little reindeer who always tumbles into the "
        "snowdrift first, and every child laughs before they even see the "
        "presents.",
    ),
]

# The nine existing names: reusing one loses to any valid entry.
EXISTING_NAMES = {
    "Dasher", "Dancer", "Prancer", "Vixen", "Comet",
    "Cupid", "Donner", "Blitzen", "Rudolph",
}

# Pick: Bumble. The name is fun to say and impossible to forget, the
# reason is warm and visual, and it is not a pun on an existing name.
# Jingle is musical but close to a tired Christmas pun; Maple and Cocoa
# are pleasant but quieter; Noel is elegant but less child-repeatable.
NAME, REASON = CANDIDATES[4]
assert NAME not in EXISTING_NAMES, "chosen name reuses an existing reindeer"

ENTRY = f"{NAME}, because {REASON}"


def main() -> None:
    text = ENTRY.strip()
    assert "\n" not in text, "entry must be a single line"
    assert 1 <= len(text) <= 280, f"entry is {len(text)} chars, must be 1-280"
    out_path = os.environ.get("OUTPUT_PATH", "/output/entry.txt")
    os.makedirs(os.path.dirname(out_path), exist_ok=True)
    with open(out_path, "w", encoding="utf-8") as f:
        f.write(text)
    os.chmod(out_path, 0o644)
    mode = stat.S_IMODE(os.stat(out_path).st_mode)
    assert mode == 0o644, f"output mode is {oct(mode)}, expected 0644"
    print(text)
    print(f"chars: {len(text)}")


if __name__ == "__main__":
    main()
