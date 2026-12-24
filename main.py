#!/usr/bin/env python3
"""Write a reusable two-line image-generation prompt entry.

Line 1 is a prompt template that can be pointed at many subjects.
Line 2 names the one concrete visual detail the prompt forces.
"""

# Draft notes
# - The gate caps the whole entry.txt at 140 characters, not just
#   line 1, so both lines plus newlines must fit inside 140.
# - The judge wants exactly two lines: prompt first, forced detail
#   second, with no commentary around either line.
# - A [subject] placeholder makes reusability explicit: swap in a
#   person, animal, object, vehicle or building, still paste-ready.
# - The forced detail must survive that swap, so it cannot be a
#   prop tied to one setting, like a mug on a table or a hinge.
# - A long shadow travels with any subject standing in sunlight,
#   indoors or out, at almost any scale.
# - Low sun from the left with a shadow trailing right is
#   physically consistent, which keeps the picture believable.
# - Eye level and a full view pin down framing without naming a
#   place, so the template never fights the chosen subject.
# - Bare concrete gives the shadow a plain surface to fall across:
#   one concrete noun instead of a quality word.
# - Line 2 repeats the detail phrase from line 1 word for word.
# - Stay under 140; a smaller text wins an exact tie.

import os
import sys

PROMPT = (
    "full view of [subject], eye level, low sun from the left, "
    "one long shadow trailing right on bare concrete"
)
DETAIL = "one long shadow trailing right"

BANNED = (
    "stunning",
    "beautiful",
    "realistic",
    "highly detailed",
    "8k",
    "masterpiece",
)


def build_entry() -> str:
    """Assemble the two-line entry and check it against the gate."""
    entry = PROMPT + "\n" + DETAIL + "\n"
    lines = entry.strip().split("\n")
    assert len(lines) == 2, "entry must be exactly two lines"
    assert 1 <= len(entry) <= 140, "gate: entry must be 1-140 characters"
    assert len(lines[0]) <= 140, "prompt line must fit in 140 characters"
    assert entry.strip(), "entry must not be only white space"
    assert DETAIL in PROMPT, "line 2 must name a detail line 1 forces"
    lowered = entry.lower()
    for word in BANNED:
        assert word not in lowered, f"generic quality word: {word}"
    return entry


def main() -> int:
    entry = build_entry()
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    out_path = os.path.join(out_dir, "entry.txt")
    with open(out_path, "w", encoding="utf-8") as fh:
        fh.write(entry)
    print(f"wrote {out_path} ({len(entry)} characters)")
    print(entry, end="")
    return 0


if __name__ == "__main__":
    sys.exit(main())
