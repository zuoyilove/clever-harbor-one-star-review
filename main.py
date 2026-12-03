"""One-Star Review, Written by the Cat: one one-star review, ~20 words.

The program writes the review to $MAKEFUN_OUTPUT_DIR/entry.txt
(/output/entry.txt in the grader). Stdlib only: the grader runs in a
bare python:3.13 image with no network and no third-party packages.

Gate (RULES.txt): the scorer wants /output/entry.txt as UTF-8 text of
1 to 130 characters, not only whitespace. This review is 125
characters, 22 words, one sentence, in the cat's voice: the sunny
windowsill (the cat's spot) was taken for a standing desk, and the
owner then ignored the cat for eight hours of video calls about
synergy.
"""

import hashlib
import os

REVIEW = (
    "One star. He replaced my sunny windowsill with a standing desk, "
    "then ignored me for eight hours of video calls about synergy."
)


def main() -> None:
    text = REVIEW
    assert 1 <= len(text) <= 130, f"review is {len(text)} chars, must be 1-130"
    assert text.strip(), "review must not be only whitespace"
    assert 15 <= len(text.split()) <= 25, f"review is {len(text.split())} words"
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write(text)
    raw = text.encode("utf-8")
    print(f"wrote {path} ({len(text)} chars, {len(text.split())} words, "
          f"{len(raw)} bytes, md5={hashlib.md5(raw).hexdigest()})")
    print(text)


if __name__ == "__main__":
    main()
