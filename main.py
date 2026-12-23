"""Close-door revenge: button-abuse excuse class.

The elevator stopped between floors because the passenger from 9B
mashed Close Door 14 times, so now his own door stays shut.
First-person machine voice, one line, pure standard library.
"""

import os

LINE = (
    "I stopped between 7 and 8 because 9B pressed Close Door "
    "14 times; congratulations, now his door stays shut."
)


def main():
    text = LINE.strip()
    assert 1 <= len(text) <= 160, len(text)
    assert "\n" not in text and text.startswith("I stopped between")
    assert "9B" in text and "Close Door" in text and "14 times" in text
    assert "between 7 and 8" in text and not text.startswith('"')
    assert len(text.encode("utf-8")) == len(text)
    assert text.endswith("door stays shut.")
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as handle:
        handle.write(text)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
