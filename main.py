"""Write a one-line joke about an AI assistant over-helping at dinner."""

import os

LINE = "I asked my AI for a five-minute recipe and it gave me a grocery list, a backup plan, and emotional support for the onion."


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as entry_file:
        entry_file.write(LINE + "\n")


if __name__ == "__main__":
    main()
