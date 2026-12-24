#!/usr/bin/env python3
"""Write one punchy excuse for being late to work to entry.txt."""

import os

EXCUSE = (
    "Sorry I'm late \u2014 my alarm clock unionized, demanded weekends off, "
    "and my cat mediated by sitting on my face until negotiations collapsed."
)


def main() -> None:
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(output_dir, exist_ok=True)
    with open(os.path.join(output_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(EXCUSE + "\n")


if __name__ == "__main__":
    main()
