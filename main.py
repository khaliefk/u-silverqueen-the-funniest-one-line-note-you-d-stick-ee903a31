import os
from pathlib import Path

NOTE = (
    "Caught you trying on smiles. Bad news, the sleepy crooked one "
    "already won me over. Shower's warm, love."
)


def main() -> None:
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(NOTE + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
