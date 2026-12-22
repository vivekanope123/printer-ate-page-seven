"""Write the printer's one-line excuse for jamming again.

Concrete petty detail first (page seven, 11:58, the shaken cyan
cartridge, the bent sheet), a specific machine grudge second, and
the punchline saved for the back half of the line.
"""

import os

LINE = (
    "I ate page 7 at 11:58, light blinking orange, because you "
    "shook my 'empty' cyan, fed me a bent sheet, and whispered "
    "'just this once' like we weren't enemies."
)


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as fh:
        fh.write(LINE + "\n")


if __name__ == "__main__":
    main()
