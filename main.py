"""One Packet, One Genius Upgrade entry.

Writes the chosen satay-style noodle upgrade sentence to the
output file the grader reads. Standard library only, no network,
no randomness: every run produces byte-identical output.
"""

import os

SENTENCE = (
    "A spoon of peanut butter and a squeeze of lime turns the broth "
    "into a satay-style bowl no packet ever promised."
)


def main() -> None:
    # The gate accepts 1 to 180 UTF-8 characters; stay well inside it.
    assert 1 <= len(SENTENCE) <= 180
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as handle:
        handle.write(SENTENCE)


if __name__ == "__main__":
    main()
