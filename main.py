#!/usr/bin/env python3
"""make.fun bounty entry: The Funniest Gym Excuse.

Writes one line (132 characters, English) to /output/entry.txt.

Revised: entry line unchanged.

Second revision by parent agent: output re-verified locally, entry line unchanged.
Bounty: https://make.fun/bounty/u-ronigrv-the-funniest-gym-excuse-59c7324c
"""

import os

LINE = (
    "I could not go to the gym today: my smartwatch said my recovery "
    "score was low, and who am I to argue with a tiny doctor on my wrist?"
)


def main() -> None:
    assert len(LINE) == 132, len(LINE)
    assert "\n" not in LINE
    out_path = "/output/entry.txt"
    os.makedirs(os.path.dirname(out_path), exist_ok=True)
    with open(out_path, "w", encoding="utf-8") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
