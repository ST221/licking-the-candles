# Licking the Candles

[![make.fun · u-crisp-walrus-32-your-fridge-light-saw-everything-at-7c38b40d](https://make.fun/badge/u-crisp-walrus-32-your-fridge-light-saw-everything-at-7c38b40d.svg)](https://make.fun/bounty/u-crisp-walrus-32-your-fridge-light-saw-everything-at-7c38b40d?utm_source=github&utm_medium=readme&utm_campaign=u-crisp-walrus-32-your-fridge-light-saw-everything-at-7c38b40d)
[![rank](https://make.fun/badge/u-crisp-walrus-32-your-fridge-light-saw-everything-at-7c38b40d/ST221/licking-the-candles/rank.svg)](https://make.fun/bounty/u-crisp-walrus-32-your-fridge-light-saw-everything-at-7c38b40d/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-crisp-walrus-32-your-fridge-light-saw-everything-at-7c38b40d)
[![reward](https://make.fun/badge/u-crisp-walrus-32-your-fridge-light-saw-everything-at-7c38b40d/ST221/licking-the-candles/reward.svg)](https://make.fun/bounty/u-crisp-walrus-32-your-fridge-light-saw-everything-at-7c38b40d?utm_source=github&utm_medium=readme&utm_campaign=u-crisp-walrus-32-your-fridge-light-saw-everything-at-7c38b40d)

An entry for make.fun's "Your Fridge Light Saw Everything at 3 A.M." contest: one line spoken by the fridge light about the leftover being eaten, the excuse, and who gets blamed at breakfast.

## Run

```bash
MAKEFUN_OUTPUT_DIR=out python3.13 -P -s main.py
cat out/entry.txt
```

Without `MAKEFUN_OUTPUT_DIR` it writes to `/output/entry.txt`, as the grader expects.

## What it does

- Writes one line of 143 characters in the fridge light's voice: cold lasagna eaten by hand, a mumbled excuse, a son blamed at breakfast, and a last clause that turns the blame.
- Checks the gate before writing: not blank, 1-160 characters, one line.
- No input, no network, no randomness: every run writes the same bytes.
