"""Write a one-line bathroom-mirror note for a partner to find."""

import os
from pathlib import Path

# Drafts considered for the mirror. The winner had to do three jobs in
# one breath: say something kind, prove breakfast and lunch were handled,
# and tease the reader about the hair they are staring at right now.
CANDIDATES = (
    "Morning, gorgeous. Coffee's ready, lunch is in the blue bag, and "
    "your bed hair is dangerously working for you.",
    "Morning, love. Coffee is hot, your lunch is packed, and that "
    "pillow hairstyle deserves its own fan club.",
    "Hey, sleepyhead. Breakfast is handled, lunch is waiting, and "
    "your hair is winning an argument with gravity.",
    "Good morning, beautiful. Coffee first, lunch is ready, and "
    "yes, the bed hair is absolutely part of the look.",
)

# The blue bag is the detail that makes it feel lived-in rather than
# generic, and "dangerously working for you" turns a messy reflection
# into a compliment instead of an apology.
NOTE = CANDIDATES[0]


def validate(note: str) -> str:
    """Gate the note: exactly one line, between 1 and 140 characters."""
    if not 1 <= len(note) <= 140:
        raise ValueError(f"note must be 1-140 characters, got {len(note)}")
    if "\n" in note or "\r" in note:
        raise ValueError("note must be a single line")
    if note != note.strip():
        raise ValueError("note must not have surrounding whitespace")
    return note


def main() -> None:
    note = validate(NOTE)
    output_path = Path(os.environ.get("OUTPUT_PATH", "/output/entry.txt"))
    output_path.parent.mkdir(parents=True, exist_ok=True)
    output_path.write_text(note + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
