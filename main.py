"""Roast Your Wi-Fi — one line, no mercy.

Writes a single savage one-liner about my Wi-Fi to /output/entry.txt.
The line must be exactly one line, 1-180 characters, no trailing newline.
"""

import os

LINE = (
    "My Wi-Fi shows full bars the way a coward shows confidence, "
    "then drops me mid-sentence and pretends it never knew me."
)

MAX_LEN = 180

OUTPUT_PATH = "/output/entry.txt"


def main() -> None:
    """Validate the line and write it to the output file."""
    if not LINE:
        raise ValueError("line must not be empty")
    if len(LINE) > MAX_LEN:
        raise ValueError(f"line is {len(LINE)} chars, max is {MAX_LEN}")
    if "\n" in LINE or "\r" in LINE:
        raise ValueError("line must be a single line")

    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8", newline="") as f:
        f.write(LINE)
    os.chmod(OUTPUT_PATH, 0o644)
    print(f"Wrote {len(LINE)} chars to {OUTPUT_PATH}")


if __name__ == "__main__":
    main()
