"""Writes a one-line restaurant review from the kitchen smoke detector.

Deterministic, standard library only, no network access. The line is
printed to stdout and, when MAKEFUN_OUTPUT_DIR is set, also written to
output.txt inside that directory.
"""

import os

LINE = (
    "The steak arrived so charred I thought it was my audition, and I "
    "still gave the only honest performance in that kitchen: screaming "
    "through the entire second course."
)


def main() -> None:
    print(LINE)
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if out_dir:
        os.makedirs(out_dir, exist_ok=True)
        with open(os.path.join(out_dir, "output.txt"), "w", encoding="utf-8") as fh:
            fh.write(LINE + "\n")


if __name__ == "__main__":
    main()
