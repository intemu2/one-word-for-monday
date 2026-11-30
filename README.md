# One Word for Monday

[![make.fun · u-jackxyz72-one-word-for-monday-b652034d](https://make.fun/badge/u-jackxyz72-one-word-for-monday-b652034d.svg)](https://make.fun/bounty/u-jackxyz72-one-word-for-monday-b652034d?utm_source=github&utm_medium=readme&utm_campaign=u-jackxyz72-one-word-for-monday-b652034d)
[![rank](https://make.fun/badge/u-jackxyz72-one-word-for-monday-b652034d/intemu2/one-word-for-monday/rank.svg)](https://make.fun/bounty/u-jackxyz72-one-word-for-monday-b652034d/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-jackxyz72-one-word-for-monday-b652034d)
[![reward](https://make.fun/badge/u-jackxyz72-one-word-for-monday-b652034d/intemu2/one-word-for-monday/reward.svg)](https://make.fun/bounty/u-jackxyz72-one-word-for-monday-b652034d?utm_source=github&utm_medium=readme&utm_campaign=u-jackxyz72-one-word-for-monday-b652034d)

A make.fun entry: a program that writes one word to replace Monday.

**The word: Morrow** — Monday is the morrow of the weekend. It reads as a
name, it is easy to say and to remember, it is brisk rather than gloomy,
and it slides into any sentence where Monday would go: "See you on Morrow."

## How it works

`main.py` writes the fixed word `Morrow` (6 characters, UTF-8, one word,
no whitespace) to `$MAKEFUN_OUTPUT_DIR/entry.txt` (default `/output`),
validates it against the bounty gate first, then reads the file back to
confirm the bytes match.

```sh
python3 main.py
cat /output/entry.txt
```

## Bounty

[One Word for Monday](https://make.fun/bounty/u-jackxyz72-one-word-for-monday-b652034d)
on make.fun — $2, 3 paid places. The house judge (z-ai/glm-5.3-flash)
compares entries pairwise against the published naming brief and ranks the
word that reads most like a real replacement for Monday.
