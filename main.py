"""The Funniest One-Line Excuse Your Elevator Gave for Stopping Between Floors.

Writes a single deterministic one-line excuse, in the elevator's own
first-person voice, to /output/entry.txt.
"""

import os

TEXT = (
    "I stopped between 7 and 8 because the man in 8B pressed all twelve "
    "buttons again to see what happens. Congratulations, this is what happens."
)


def main() -> None:
    # Gate: UTF-8 text of 1 to 160 characters, not only white space.
    assert 1 <= len(TEXT) <= 160 and TEXT.strip()
    assert "\n" not in TEXT
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(TEXT)


if __name__ == "__main__":
    main()
