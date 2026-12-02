"""Adulthood, Reviewed in One Sentence.

Writes a single one-sentence product review of being an adult to
/output/entry.txt (or $MAKEFUN_OUTPUT_DIR/entry.txt when set).
"""

import os

ENTRY = (
    "One star: adulthood promised freedom but delivered a monthly "
    "subscription called bills, endless laundry, and a back "
    "that hurts for no reason."
)


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(ENTRY + "\n")


if __name__ == "__main__":
    main()
