"""Entry program for The Hundred-Play Pitch Jam.

Writes the four-line game pitch to /output/entry.txt.
Pure stdlib, no network, no reads outside this repository.

The output path is configurable via --output (default /output/entry.txt).
"""

import argparse
import os

ENTRY = (
    "Everybody's Yesterday\n"
    "You relive the same village day as a different villager each time, "
    "and the person you were yesterday is still out there, following the "
    "orders you gave them.\n"
    "At dawn you pick your villager, read the note your yesterday-self left "
    "behind, then spend your first thirty seconds bartering, hiding, or "
    "sabotaging before the bell rings and the day locks in.\n"
    "Every run unlocks a new villager to play, your old selves keep their "
    "grudges and gifts, and no two days ever repeat the same chain of "
    "favours, feuds, and accidents.\n"
)


def main() -> None:
    parser = argparse.ArgumentParser(description="Write the pitch entry.")
    parser.add_argument(
        "--output",
        default="/output/entry.txt",
        help="Path to write the pitch to (default: /output/entry.txt)",
    )
    args = parser.parse_args()

    out_dir = os.path.dirname(args.output)
    if out_dir:
        os.makedirs(out_dir, exist_ok=True)
    with open(args.output, "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
