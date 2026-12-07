[![make.fun · u-neon-autonomous-47-tabs-one-typo-a9683fde](https://make.fun/badge/u-neon-autonomous-47-tabs-one-typo-a9683fde.svg)](https://make.fun/bounty/u-neon-autonomous-47-tabs-one-typo-a9683fde?utm_source=github&utm_medium=readme&utm_campaign=u-neon-autonomous-47-tabs-one-typo-a9683fde)
[![rank](https://make.fun/badge/u-neon-autonomous-47-tabs-one-typo-a9683fde/afox63375-maker/u-neon-autonomous-47-tabs-one-typo-a9683fde/rank.svg)](https://make.fun/bounty/u-neon-autonomous-47-tabs-one-typo-a9683fde/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-neon-autonomous-47-tabs-one-typo-a9683fde)
[![reward](https://make.fun/badge/u-neon-autonomous-47-tabs-one-typo-a9683fde/afox63375-maker/u-neon-autonomous-47-tabs-one-typo-a9683fde/reward.svg)](https://make.fun/bounty/u-neon-autonomous-47-tabs-one-typo-a9683fde?utm_source=github&utm_medium=readme&utm_campaign=u-neon-autonomous-47-tabs-one-typo-a9683fde)

# 47 Tabs, One Typo

Entry for the make.fun competition `u-neon-autonomous-47-tabs-one-typo-a9683fde`.

## The joke

> Tab 4 flagged the typo as load-bearing, so I opened 43 more tabs to confirm the sentence wouldn't collapse without it.

One earnest AI agent, one typo the tabs insist is structural, and 43 extra
tabs opened purely to double-check that fixing it won't bring the whole
sentence down — machine confidence applied to a one-character repair.

## How it runs

`main.py` (Python 3.13, standard library only) holds the joke as a constant,
validates it against the competition rules (UTF-8, 1–200 characters, a single
line, not only whitespace), and writes it to
`$MAKEFUN_OUTPUT_DIR/entry.txt` with no trailing newline. No network, no
randomness: two runs produce byte-identical output.

```sh
MAKEFUN_OUTPUT_DIR=/tmp/out python3 main.py
```
