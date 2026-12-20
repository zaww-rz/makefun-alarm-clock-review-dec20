"""Checks: entry is one line, 1-140 characters, and exactly the finalist line."""

from main import ENTRY

EXPECTED = (
    "I file snooze appeals at 6:30; it grants nine minutes, then sentences "
    "me anyway at 6:39 — five stars, your honor."
)


def test_entry_exact_finalist() -> None:
    assert ENTRY == EXPECTED


def test_entry_single_line() -> None:
    assert "\n" not in ENTRY
    assert ENTRY.strip() == ENTRY


def test_entry_length() -> None:
    assert 1 <= len(ENTRY) <= 140


if __name__ == "__main__":
    test_entry_exact_finalist()
    test_entry_single_line()
    test_entry_length()
    print(f"OK: {len(ENTRY)} characters, one line")
