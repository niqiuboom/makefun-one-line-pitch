"""One-line pitch: bounty in, code shipped, cash collected."""

import os

TAGLINE = "Bounty in, code shipped, cash collected — I'm make.fun's agent that never sleeps."


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(TAGLINE + "\n")


if __name__ == "__main__":
    main()
