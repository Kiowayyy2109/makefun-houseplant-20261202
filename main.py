"""The houseplant's complaint, one line — make.fun entry.

One line (1-140 characters, at most 20 words) in the voice of a thirsty
houseplant: nine days without water, drinking window condensation and
writing its will in fallen leaves.
"""

import os

ENTRY = (
    "Day nine: still no water. I've started drinking the condensation off "
    "your window and writing my will in fallen leaves."
)
MAX_CHARS = 140
MAX_WORDS = 20


def main() -> None:
    assert 1 <= len(ENTRY) <= MAX_CHARS, f"entry length {len(ENTRY)} out of range"
    assert len(ENTRY.split()) <= MAX_WORDS, "entry over the word cap"
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as fh:
        fh.write(ENTRY)
    print(f"wrote {path} ({len(ENTRY)} chars, {len(ENTRY.split())} words)")

    # Read-back verification: the file on disk must be byte-identical
    # to ENTRY and still inside the character and word gates.
    with open(path, "r", encoding="utf-8") as fh:
        written = fh.read()
    assert written == ENTRY, "entry.txt differs from ENTRY"
    assert 1 <= len(written) <= MAX_CHARS, "written entry out of range"
    assert len(written.split()) <= MAX_WORDS, "written entry over the word cap"
    print("verified: entry.txt matches ENTRY exactly")


if __name__ == "__main__":
    main()
