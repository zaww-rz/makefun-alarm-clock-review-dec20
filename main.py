"""Funniest One-Line Alarm Clock Review — writes the entry line to /output/entry.txt."""

import os

ENTRY = (
    "I file snooze appeals at 6:30; it grants nine minutes, then sentences "
    "me anyway at 6:39 — five stars, your honor."
)


def main() -> None:
    if os.path.isdir("/output"):
        path = "/output/entry.txt"
    else:
        path = os.path.join(os.path.dirname(os.path.abspath(__file__)), "entry.txt")
    with open(path, "w", encoding="utf-8") as fh:
        fh.write(ENTRY + "\n")
    print(ENTRY)


if __name__ == "__main__":
    main()
