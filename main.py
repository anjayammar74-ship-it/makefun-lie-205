"""One-sentence entry: the lie you tell yourself every morning.

Writes the single entry line to /output/entry.txt, exactly as required
by the make.fun bounty (one sentence, no trailing additions).
"""

import os

LINE = (
    "At 7:03, brushing my teeth with the bathroom light still off, "
    "I promise myself I'll answer the 3 texts from Mom before the "
    "kettle clicks off, like yesterday didn't end the same way."
)

OUTPUT_PATH = "/output/entry.txt"


def validate(line: str) -> None:
    """Enforce the bounty rules: one sentence, at most 240 characters.

    The clock time "7:03" contains a colon, not a period, so counting
    sentence-ending periods is safe for this line.
    """
    if len(line) > 240:
        raise ValueError(f"entry too long: {len(line)} chars (max 240)")
    if line.count(".") != 1 or not line.endswith("."):
        raise ValueError("entry must be exactly one sentence ending in '.'")


def main() -> None:
    """Validate the entry line, then write it to the output file."""
    validate(LINE)
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
