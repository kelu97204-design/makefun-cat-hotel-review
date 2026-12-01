#!/usr/bin/env python3
"""Cat Hotel Review: One Line, No Mercy - make.fun program/v1 entry.

Writes one line (133 characters) in a cat's voice, reviewing its human
the way a guest would review a hotel stay, to /output/entry.txt.

Deterministic: no input, no randomness, no network, standard library only.
The review rates the food, the bed, the staff and the service inside the
one line.
"""

import os

LINE = "One star: the chef calls grey pellets a tasting menu, the staff sleeps diagonally across my bed, and no one here refills the sunbeam."


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
