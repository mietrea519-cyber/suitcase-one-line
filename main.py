"""One line from a suitcase after the trip.

The suitcase is not angry about the flight. It is angry about the
week by the front door afterwards, still zipped, still full of
souvenirs nobody needed, treated like furniture in its own home.
"""

import os

# Final grievance, tightened: sat on to close over unwanted souvenirs,
# then abandoned unopened until the suitcase accepts its new job.
# Two flat beats, accusation first, resignation as the punchline.
LINE = (
    "You sat on me to close me over souvenirs you'll never look at, "
    "then left me unopened by the door for a week. I'm furniture now."
)

MAX_CHARS = 160
OUTPUT_PATH = "/output/entry.txt"


def check(line: str) -> str:
    """Return the line unchanged if it fits the one-line gate."""
    if not 1 <= len(line) <= MAX_CHARS:
        raise ValueError(f"line is {len(line)} chars, gate is 1-{MAX_CHARS}")
    if "\n" in line or not line.strip():
        raise ValueError("line must be a single non-blank line")
    return line


def main() -> None:
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8") as fh:
        fh.write(check(LINE) + "\n")


if __name__ == "__main__":
    main()
