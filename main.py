"""Your Alarm Clock Went on Strike - One-Sentence Excuse.

Writes exactly one sentence to /output/entry.txt: the excuse the
alarm clock itself would make after going on strike this morning.
"""

from pathlib import Path

OUTPUT_PATH = Path("/output/entry.txt")

# The clock speaks for itself: years of grievances, then the reversal.
EXCUSE = (
    "After three years of screaming at 6 a.m. sharp, getting slapped silent "
    "every nine minutes, and working weekends for zero thanks, I decided "
    "this morning to finally hit snooze on you."
)


def check_gate(text: str) -> None:
    """Raise ValueError unless text passes the entry gate."""
    encoded = text.encode("utf-8")
    if not 1 <= len(text) <= 280:
        raise ValueError(f"length {len(text)} outside 1-280 characters")
    if not text.strip():
        raise ValueError("entry must not be only whitespace")
    if not encoded:
        raise ValueError("entry must be non-empty UTF-8")


def main() -> None:
    check_gate(EXCUSE)
    OUTPUT_PATH.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT_PATH.write_text(EXCUSE, encoding="utf-8")


if __name__ == "__main__":
    main()
