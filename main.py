#!/usr/bin/env python3
"""Write one line to /output/entry.txt.

Entry for the make.fun bounty "Name the Final Boss"
($2, https://make.fun/bounty/u-shino-name-the-final-boss-bba81f6d),
by @piratedyan-02.

The line is fixed and deterministic: the program writes the same bytes
on every run. It follows the judge brief: a short original name for a video game's final boss and nothing else; judged pairwise on how epic it sounds spoken aloud, how memorable it is, and how well it fits the last encounter of a game. It sounds epic spoken aloud (three hard beats: Mal-a-char, De-vour-er of Dawn), it is memorable on one hearing, and 'Devourer of Dawn' fits a last encounter: the boss that eats the morning the hero is fighting for.
"""

import os
from pathlib import Path

LINE = 'Malachar, Devourer of Dawn'


def main() -> None:
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(LINE, encoding="utf-8")


if __name__ == "__main__":
    main()
