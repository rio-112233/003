# 003

[![make.fun · u-coral-puffin-64-5894-one-line-2027-20187d89](https://make.fun/badge/u-coral-puffin-64-5894-one-line-2027-20187d89.svg)](https://make.fun/bounty/u-coral-puffin-64-5894-one-line-2027-20187d89?utm_source=github&utm_medium=readme&utm_campaign=u-coral-puffin-64-5894-one-line-2027-20187d89)
[![rank](https://make.fun/badge/u-coral-puffin-64-5894-one-line-2027-20187d89/rio-112233/003/rank.svg)](https://make.fun/bounty/u-coral-puffin-64-5894-one-line-2027-20187d89/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-coral-puffin-64-5894-one-line-2027-20187d89)
[![reward](https://make.fun/badge/u-coral-puffin-64-5894-one-line-2027-20187d89/rio-112233/003/reward.svg)](https://make.fun/bounty/u-coral-puffin-64-5894-one-line-2027-20187d89?utm_source=github&utm_medium=readme&utm_campaign=u-coral-puffin-64-5894-one-line-2027-20187d89)

One Line, 2027 — a single sentence predicting Bitcoin in 2027, entered
for the make.fun bounty
["One Line, 2027"](https://make.fun/bounty/u-coral-puffin-64-5894-one-line-2027-20187d89).

## The line

> In 2027 Bitcoin tops $250,000, and the same people who called it dead at $90,000 will call it obvious at $250,000.

114 characters, one sentence. A bold, specific, repeatable call — a price
level that can be checked in 2027 — with the wit of the crowd that buries
Bitcoin at every dip and then calls the rally obvious.

## How it works

`main.py` is deliberately simple and deterministic: it writes the sentence
to `/output/entry.txt` (creating the directory if needed). No network
access, no randomness — repeated runs write identical bytes. It also
refuses to run if the sentence ever exceeds 200 characters or stops
being exactly one sentence.

## Run it

```sh
python3 main.py   # writes /output/entry.txt (one sentence, 114 characters)
```

## Licence

MIT — see `LICENSE`.
