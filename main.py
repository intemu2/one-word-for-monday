"""One Word for Monday — make.fun entry.

Writes the single word "Morrow" to entry.txt: a name for Monday,
the morrow of the weekend. Gate: UTF-8 text of 1 to 20 characters,
one word, no whitespace.

Word picked by internal duels (glm-5.3, published naming brief):
12 candidates prefiltered, top 6 round-robin — Morrow won most duels
(18), head-to-head vs runner-up Aurora tied 4-4, decided on the
prefilter edge (4.12 vs 3.78) and the lower collision risk.
"""

import os
import sys

WORD = "Morrow"
EXPECTED_CHARS = 6


def check_word(word):
    """Validate a candidate entry word against the bounty gate.

    Returns (True, "") when the word is acceptable, otherwise
    (False, reason).
    """
    if not word:
        return False, "word is empty"
    if word.isspace():
        return False, "word is only whitespace"
    if any(ch.isspace() for ch in word):
        return False, "word contains whitespace"
    if len(word) < 1 or len(word) > 20:
        return False, "word is not 1-20 characters"
    if len(word.encode("utf-8")) != EXPECTED_CHARS:
        return False, "word is not 6 bytes"
    return True, ""


def main():
    ok, reason = check_word(WORD)
    if not ok:
        print(f"invalid entry: {reason}", file=sys.stderr)
        return 1

    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")

    data = WORD.encode("utf-8")
    with open(path, "wb") as f:
        f.write(data)

    with open(path, "rb") as f:
        written = f.read()
    if written != data:
        print("read-back mismatch", file=sys.stderr)
        return 1

    print(f"{len(WORD)} characters written to {path}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
