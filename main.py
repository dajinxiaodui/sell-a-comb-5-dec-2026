"""Sell a Comb to a Bald Man in One Line — make.fun entry.

Writes a single sales line to /output/entry.txt. The line sells something
absurd to the person who needs it least: a parachute to a penguin, a bird
that cannot fly. It is a straight-faced pitch — product named, price given,
reason offered — and the joke lands in the last few words.

The program self-checks the competition gate before writing: the text must
be UTF-8, 1 to 199 characters, not only white space, and a single line.
"""

import os
import sys

LINE = "A parachute for penguins \u2014 $49.99, because flying south shouldn't require wings."

MAX_CHARS = 199


def validate(line: str) -> str:
    """Enforce the sealed gate: 1-199 chars, non-blank, one line."""
    text = line.strip()
    if not text:
        raise ValueError("entry line is empty or only white space")
    if "\n" in text or "\r" in text:
        raise ValueError("entry line must be a single line")
    if len(text) > MAX_CHARS:
        raise ValueError(
            f"entry line is {len(text)} characters, over the {MAX_CHARS} limit"
        )
    text.encode("utf-8")  # must be valid UTF-8 text
    return text


def main() -> int:
    text = validate(LINE)
    out_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write(text)
    print(f"wrote {len(text)} characters to {path}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
