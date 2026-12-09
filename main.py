#!/usr/bin/env python3
"""Your Cat's One-Line Review of Your Life Choices.

Writes one line (<=199 characters) to /output/entry.txt: the review
a cat would write about its human's life choices, in the cat's own voice.

The cat's verdict: two stars. Its human quit his job to "find himself,"
found only cheaper kibble, and mistook the 3 a.m. zoomies for a cry for
help. They were, in fact, a performance review.
"""

import os

LINE = (
    "Two stars. He quit his job to 'find himself,' found only cheaper "
    "kibble, and calls my 3 a.m. zoomies a cry for help. "
    "They were a performance review."
)


def main() -> None:
    # One line only: no newline, no trailing space, 1-199 characters.
    assert "\n" not in LINE, "entry must be a single line"
    assert LINE == LINE.strip(), "entry must not have leading/trailing space"
    assert 1 <= len(LINE) <= 199, f"line is {len(LINE)} characters"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)
    print(f"wrote {len(LINE)} characters to /output/entry.txt")


if __name__ == "__main__":
    main()
