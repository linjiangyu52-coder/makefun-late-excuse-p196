"""Write one excuse for being late to /output/entry.txt.

The entry is a single line, as the competition asks: a program in its
own repository that writes that line, nothing else.
"""

import os

# Specifics do the work: a time, a quoted answer, and a distance that
# makes the cooking impossible to benefit from.
LINE = (
    "Sorry I'm late — Mum rang at 8:04 to ask if I'd eaten, heard "
    "'not yet,' and kept me on speaker while she cooked me breakfast "
    "800 km away."
)

MAX_CHARACTERS = 140
OUTPUT_PATH = "/output/entry.txt"


def check(line: str) -> None:
    if "\n" in line:
        raise ValueError("the excuse must be one line")
    if not line.strip():
        raise ValueError("the excuse must not be blank")
    if len(line) > MAX_CHARACTERS:
        raise ValueError(
            f"line is {len(line)} characters, cap is {MAX_CHARACTERS}"
        )


def main() -> None:
    check(LINE)
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8") as fh:
        fh.write(LINE + "\n")
    print(LINE)
    print(len(LINE), "characters")


if __name__ == "__main__":
    main()
