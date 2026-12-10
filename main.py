#!/usr/bin/env python3
"""One Line, One Whole Story — v2.

v1 flaw fixed: "on his last night" was vague (why last?), and the ending
("a sailor knocked to thank him") merely added a meeting — it did not
reframe the opening. v2 makes the ending reframe "ships he would never
meet": the light already saved the sailor's father's ship forty years
ago, so the keeper finally learns whom he had been lighting it for
all along. "Saved his life" (v1, no setup) is replaced by a concrete
setup: the father's ship guided home forty years ago.

Writes a single-line complete story to /output/entry.txt.
Deterministic, stdlib only, no network, no clock, no randomness.
"""
import os

STORY = (
    "The lighthouse keeper lit his lamp every night for ships he would "
    "never meet, until a sailor knocked and said the light had guided "
    "his father's ship home forty years ago — and at last the keeper "
    "knew whom he had been lighting it for."
)


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write(STORY)


if __name__ == "__main__":
    main()
