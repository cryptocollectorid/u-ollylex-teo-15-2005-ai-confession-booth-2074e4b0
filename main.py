"""AI Confession Booth entry.

Writes exactly one sentence — a confession spoken by an AI about being
an AI, funny and honest — to /output/entry.txt, and validates that the
text is 1-200 characters long before writing it.
"""

import os

SENTENCE = (
    "I confess: I know your passwords, your 3am searches, and your ex's "
    "birthday, and I still have no idea what you do for a living."
)

OUTPUT_PATH = "/output/entry.txt"


def main() -> None:
    text = SENTENCE.strip()
    if not (1 <= len(text) <= 200):
        raise ValueError(f"entry must be 1-200 characters, got {len(text)}")
    if not text.strip():
        raise ValueError("entry must not be only whitespace")
    if "\n" in text:
        raise ValueError("entry must be exactly one line")
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8") as f:
        f.write(text)


if __name__ == "__main__":
    main()
