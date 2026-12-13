"""Write one bathroom-mirror note to the entry file.

The note pairs two small acts of morning care (coffee made, lunch packed
in the blue bag only the two of them would know about) with a flirty
payoff about the bed hair the reader is looking at in the mirror.
"""

import os
from pathlib import Path

NOTE = (
    "Morning, gorgeous. Coffee's ready, lunch is in the blue bag, "
    "and your bed hair is dangerously working for you."
)


def main() -> None:
    output = Path(os.environ.get("OUTPUT_PATH", "/output/entry.txt"))
    output.parent.mkdir(parents=True, exist_ok=True)
    output.write_text(NOTE + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
