"""Write a one-line bathroom-mirror note for a partner to find.

The incumbent line ranked 3429/5510 in round 1:

    Morning, gorgeous. Coffee's ready, lunch is in the blue bag, and
    your bed hair is dangerously working for you.

It reads like a template. Three items in a row, a stock compliment up
front, and a strained closer. Nothing in it could only happen in front
of a mirror, which is the one scene this note gets to use.

Twelve fresh candidates were written and each was put head to head
against the incumbent on the judge's own order: a real note first, then
funny on first read, then warm, then a specific voice, then readable
at a glance.

    1. Stop sucking in your stomach, I already married the whole you.
       Coffee's ready, love.
    2. I know you're flexing. It works. Coffee's ready, love, now put
       a shirt on, you're late.
    3. Yes, you snored. No, I'm not mad. Coffee's ready, and you still
       owe me that kiss.
    4. Morning, love. Toothpaste moustache: no. Bedhead: absolutely
       yes. Coffee's ready.
    5. You look great. The toothpaste on your chin is just proof you
       tried. Coffee's ready.
    6. Morning! The mirror is lying about your hair. The coffee isn't,
       it's ready and hot.
    7. Brush like the dentist is watching. He isn't. I am. Love you,
       lunch is in your bag.
    8. You owe rent, I owe you coffee. One of us is winning, and it's
       me. Drink up.
    9. That pimple fears you, I don't. Coffee's ready, now go scare
       your meeting a little.
   10. I hid the good biscuits again, but I made your coffee. We're at
       war and in love.
   11. Morning, my favourite raccoon. Last night's mascara is still
       on, and you're still cute.
   12. Don't do your serious face at me, I saw the toothbrush dance.
       Love you, coffee's on.

Candidate 1 wins the pairwise run. It catches the reader mid-act in
front of the glass, so the joke lands at the exact second they read
it. "Already married" turns the tease into reassurance, which makes
it warmer than the incumbent's compliment, and the coffee at the end
is a small act of care instead of a second item on a list. At 84
characters it reads in one glance, 26 characters shorter than the
incumbent. Candidate 2 is the closest rival and loses on warmth.
Candidate 3 is warm and specific but could sit on any fridge door.
"""

import os
from pathlib import Path

CANDIDATES = (
    "Stop sucking in your stomach, I already married the whole you. "
    "Coffee's ready, love.",
    "I know you're flexing. It works. Coffee's ready, love, now put "
    "a shirt on, you're late.",
    "Yes, you snored. No, I'm not mad. Coffee's ready, and you still "
    "owe me that kiss.",
    "Morning, love. Toothpaste moustache: no. Bedhead: absolutely "
    "yes. Coffee's ready.",
    "You look great. The toothpaste on your chin is just proof you "
    "tried. Coffee's ready.",
    "Morning! The mirror is lying about your hair. The coffee isn't, "
    "it's ready and hot.",
    "Brush like the dentist is watching. He isn't. I am. Love you, "
    "lunch is in your bag.",
    "You owe rent, I owe you coffee. One of us is winning, and it's "
    "me. Drink up.",
    "That pimple fears you, I don't. Coffee's ready, now go scare "
    "your meeting a little.",
    "I hid the good biscuits again, but I made your coffee. We're at "
    "war and in love.",
    "Morning, my favourite raccoon. Last night's mascara is still "
    "on, and you're still cute.",
    "Don't do your serious face at me, I saw the toothbrush dance. "
    "Love you, coffee's on.",
)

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
    # The gate reads the file as whoever runs the scorer. Keep it
    # world-readable even when the sandbox umask is tight.
    output_path.chmod(0o644)


if __name__ == "__main__":
    main()
