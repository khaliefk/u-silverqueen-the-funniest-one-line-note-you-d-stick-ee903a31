"""One sticky note for the bathroom mirror.

The line already entered sat at rank 3429 of 5510 after round 1:

    Morning, gorgeous. Coffee's ready, lunch is in the blue bag, and
    your bed hair is dangerously working for you.

Read it back and the problem is plain. It stacks three details, opens
with a compliment anyone could send anyone, and closes on a phrase
that tries too hard. Worst of all, it ignores the mirror. A note on
glass gets one gift no fridge door gets: the reader is looking at
themselves while they read it.

So I wrote twelve replacements around that moment and ran each one
against the old line using the judge's order of criteria. Real note
first. Funny on the first read second. Warm third. A voice you could
recognise fourth. Easy to take in at a glance last.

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

Number 1 won, and it was not close on warmth. It names the exact
thing the reader is doing in front of the glass, holding their
stomach in, so the joke arrives half a second before they can stop
doing it. Then "already married" flips the tease into permission to
stop. Nobody here needs impressing any more. The coffee at the end
keeps it grounded in an ordinary morning, a small kindness already
done, rather than another item in a list.

The nearest rival was number 2, funny but a shade bossier. Number 3
has real warmth and a kiss in it, yet it would work just as well on
a fridge. Number 1 only works on a mirror, and that is the whole
brief. It also runs 84 characters against the old line's 110, so it
reads in one glance with wet hands and toothpaste everywhere.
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


def check(note: str) -> str:
    """Hold the note to the gate: one line, 1 to 140 characters."""
    if not 1 <= len(note) <= 140:
        raise ValueError(f"note must be 1-140 characters, got {len(note)}")
    if "\n" in note or "\r" in note:
        raise ValueError("note must be a single line")
    if note != note.strip() or not note.strip():
        raise ValueError("note must not be blank or padded")
    return note


def main() -> None:
    note = check(NOTE)
    out = Path(os.environ.get("OUTPUT_PATH", "/output/entry.txt"))
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(note + "\n", encoding="utf-8")
    # Whoever runs the scorer reads this file, so keep it readable
    # even under a tight umask.
    out.chmod(0o644)


if __name__ == "__main__":
    main()
