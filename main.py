"""Your Umbrella Broke in the Rain — make.fun entry.

One sentence, the excuse the umbrella itself would give.
"""

import os
from pathlib import Path

LINE = (
    "In my defense, you only ever open me when the sky is already "
    "winning, and today it brought a sideways gust, a bus-stop puddle, "
    "and your 9 a.m. meeting as backup."
)


def write_entry() -> None:
    """Write the judged line to entry.txt in the output directory."""
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    try:
        out_dir.mkdir(parents=True, exist_ok=True)
        (out_dir / "entry.txt").write_text(LINE + "\n", encoding="utf-8")
    except OSError:
        pass


def main() -> None:
    write_entry()
    print("☂️ " + LINE)


if __name__ == "__main__":
    main()
