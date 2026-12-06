"""What You'd Do With Your Last $100 — make.fun entry.

One line, at most 280 characters: exactly what the last $100 is
spent on, and why. The program assembles the line from its two
halves — the buy and the reason — checks it against the gate
(UTF-8, 1-280 characters, not only whitespace), and writes it to
/output/entry.txt. Standard library only.
"""

import os
import sys

# The buy: a birthday cake with candles for my daughter.
BUY = "My last $100 buys my daughter a birthday cake with candles"

# The reason: broke is temporary; a kid feeling forgotten is not.
WHY = (
    "broke is a situation, but a kid thinking nobody remembered "
    "her birthday is a wound."
)

OUTPUT_PATH = "/output/entry.txt"
MAX_CHARS = 280


def build_entry() -> str:
    """Join the buy and the reason into the single entry line."""
    return f"{BUY}, because {WHY}"


def validate(text: str) -> None:
    """Fail loudly if the line would fail the competition gate."""
    if not text or not text.strip():
        raise ValueError("entry must not be empty or only whitespace")
    if len(text) > MAX_CHARS:
        raise ValueError(
            f"entry is {len(text)} characters, over the {MAX_CHARS} limit"
        )
    if "\n" in text or "\r" in text:
        raise ValueError("entry must fit on one line")
    text.encode("utf-8")  # raises if the text is not valid UTF-8


def write_entry(text: str, path: str = OUTPUT_PATH) -> None:
    directory = os.path.dirname(path)
    if directory:
        os.makedirs(directory, exist_ok=True)
    with open(path, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(text + "\n")


def main() -> int:
    entry = build_entry()
    validate(entry)
    write_entry(entry)
    print(f"wrote {len(entry)} characters to {OUTPUT_PATH}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
