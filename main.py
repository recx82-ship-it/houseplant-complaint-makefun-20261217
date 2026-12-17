"""Write the houseplant's one-line complaint to /output/entry.txt."""

import os

LINE = (
    "hey. day seven, no water. i've gone from 'low-maintenance' to "
    "'crispy', so unless the aesthetic is haunted windowsill, hydrate "
    "me now."
)


def main() -> None:
    """Write the houseplant's text where the grader expects it, and print it."""
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as entry:
        entry.write(LINE)
    print(LINE)


if __name__ == "__main__":
    main()
