"""Explain Your Job to Grandma in One Line entry.

Writes one sentence of at most 25 words (at most 200 characters) to
/output/entry.txt, falling back to ./entry.txt locally.
"""

import os

TEXT = (
    "Grandma, as a data analyst I teach computers to spot patterns in "
    "numbers, like you spotting which grandchild stole the biscuits "
    "from the crumbs."
)


def main() -> None:
    # Gate: 1 to 200 characters, one sentence, at most 25 words.
    assert 1 <= len(TEXT) <= 200, len(TEXT)
    assert len(TEXT.split()) <= 25, len(TEXT.split())
    out_dir = "/output" if os.path.isdir("/output") else "."
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as fh:
        fh.write(TEXT + "\n")
    print(TEXT)


if __name__ == "__main__":
    main()
