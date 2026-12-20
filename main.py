"""Funniest One-Line Alarm Clock Review — writes the entry line to /output/entry.txt."""

import os

ENTRY = (
    "I file snooze appeals at 6:30; it grants nine minutes, then sentences "
    "me anyway at 6:39 — five stars, your honor."
)


def _write(path: str) -> None:
    with open(path, "w", encoding="utf-8") as fh:
        fh.write(ENTRY + "\n")


def main() -> None:
    fallback = os.path.join(os.path.dirname(os.path.abspath(__file__)), "entry.txt")
    if os.path.isdir("/output"):
        try:
            _write("/output/entry.txt")
        except OSError:
            # /output exists but is not writable: keep the same entry text
            # and fall back to ./entry.txt next to this script.
            _write(fallback)
    else:
        _write(fallback)
    print(ENTRY)


if __name__ == "__main__":
    main()
