#!/usr/bin/env python3
"""Cat Hotel Review: One Line, No Mercy — make.fun entry.

Writes a single one-line hotel review, in a cat's voice, rating its human
the way a guest would rate a hotel stay (food, bed, staff, service),
to /output/entry.txt.

Gate (sealed scorer): /output/entry.txt must be UTF-8 text of 1 to 159
characters, not only white space. The review below is 121 characters.

The line was written for this bounty: the cat genuinely believes the
toilet is a five-star water feature, and the punchline is the staff
flushing it before the cat could enjoy the fountain — a fresh angle
(no knocked glass, no 3am feeding, no cardboard box), with the setup
and the punch inside the one line.
"""

import os
from pathlib import Path

REVIEW = (
    "Food: 5. Bed: 5. Staff: 5. Service: 4. "
    "Toilet water was pristine, but staff flushed it "
    "before I could enjoy the fountain."
)


def main() -> None:
    # The harness runs the program in a sandbox with no network and
    # expects the text at /output/entry.txt. OUTPUT_DIR exists only so
    # the entry can be verified locally without root; the grader uses
    # the default.
    out_dir = Path(os.environ.get("OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    text = REVIEW.strip()
    assert 1 <= len(text) <= 159, f"review is {len(text)} chars, must be 1-159"
    assert text.strip(), "review must not be only white space"
    target = out_dir / "entry.txt"
    target.write_text(text, encoding="utf-8")
    # Read back and verify: a partial or failed write must fail loudly
    # instead of silently leaving a truncated artifact for the scorer.
    written = target.read_text(encoding="utf-8")
    assert written == text, "written output does not match the review"
    print(f"wrote {target} ({len(text)} chars)")


if __name__ == "__main__":
    main()
