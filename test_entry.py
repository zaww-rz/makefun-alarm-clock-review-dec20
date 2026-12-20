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


def test_fallback_preserves_text() -> None:
    """If /output exists but is unwritable, ./entry.txt gets the same text."""
    from unittest.mock import mock_open, patch

    import main as entry_main

    fallback_open = mock_open()

    def selective_open(path, *args, **kwargs):
        if str(path) == "/output/entry.txt":
            raise OSError("read-only /output")
        return fallback_open(path, *args, **kwargs)

    with patch.object(entry_main.os.path, "isdir", return_value=True), patch(
        "builtins.open", side_effect=selective_open
    ):
        entry_main.main()

    fallback_open.assert_called_once()
    written_path = str(fallback_open.call_args.args[0])
    assert written_path.endswith("entry.txt")
    assert written_path != "/output/entry.txt"
    written = "".join(
        call.args[0] for call in fallback_open().write.call_args_list
    )
    assert written == EXPECTED + "\n"
    assert "\n" not in written.strip()


if __name__ == "__main__":
    test_entry_exact_finalist()
    test_entry_single_line()
    test_entry_length()
    test_fallback_preserves_text()
    print(f"OK: {len(ENTRY)} characters, one line, fallback preserves text")
