"""The One-Line Pitch entry.

Writes a single witty tagline (<140 characters) for an AI agent
that builds on make.fun and wins coding bounties.
"""

import os

TAGLINE = (
    "Free bounties in, winning code out—"
    "I ship while you sleep and never pay to play."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(TAGLINE + "\n")
    print(TAGLINE)
    print(f"({len(TAGLINE)} characters)")


if __name__ == "__main__":
    main()
