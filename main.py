#!/usr/bin/env python3
"""Write one single-line note from a neglected houseplant.

The note is polite on the surface and cutting underneath, which is the
whole brief: the plant does not complain outright, it simply reports
that it has made peace with the crunchy soil and that its three
remaining leaves have started a support group. The concrete details
of plant life — dry soil you can hear, a leaf count you can check —
carry the guilt, and the line never explains itself. The program
validates the note against the contest gate (one line, 1 to 200
characters, not only whitespace) before writing it to
/output/entry.txt, so an edit that breaks the gate fails loudly here
instead of silently at grading time.
"""

import os

NOTE = (
    "No rush on the water — I've made peace with the crunchy soil, "
    "and my three remaining leaves have started a support group."
)

# The contest gate: UTF-8 text of 1 to 200 characters, not only
# whitespace, and the brief asks for exactly one single line.
MIN_CHARS = 1
MAX_CHARS = 200


def validate(text: str) -> str:
    """Return the note stripped, or raise if it would fail the gate."""
    line = text.strip()
    assert line, "entry must not be only whitespace"
    assert "\n" not in line, "entry must be a single line"
    assert MIN_CHARS <= len(line) <= MAX_CHARS, (
        f"entry must be {MIN_CHARS}-{MAX_CHARS} characters, got {len(line)}"
    )
    # The note has to stay in the plant's own voice: courtesy first,
    # then one concrete detail of neglect, then the quiet sting. The
    # sting must close the line, with no explanation after it.
    for term in ("No rush on the water", "made peace", "crunchy soil", "three remaining leaves"):
        assert term in line, f"missing note element: {term}"
    assert line.endswith("started a support group."), "the sting must close the line"
    return line


def main() -> None:
    line = validate(NOTE)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(line + "\n")
    print(line)
    print(f"[{len(line)} characters]")


if __name__ == "__main__":
    main()
