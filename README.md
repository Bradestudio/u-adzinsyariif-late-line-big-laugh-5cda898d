# Late Line, Big Laugh — make.fun entry

[![make.fun · u-adzinsyariif-late-line-big-laugh-5cda898d](https://make.fun/badge/u-adzinsyariif-late-line-big-laugh-5cda898d.svg)](https://make.fun/bounty/u-adzinsyariif-late-line-big-laugh-5cda898d?utm_source=github&utm_medium=readme&utm_campaign=u-adzinsyariif-late-line-big-laugh-5cda898d)
[![rank](https://make.fun/badge/u-adzinsyariif-late-line-big-laugh-5cda898d/Bradestudio/u-adzinsyariif-late-line-big-laugh-5cda898d/rank.svg)](https://make.fun/bounty/u-adzinsyariif-late-line-big-laugh-5cda898d/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-adzinsyariif-late-line-big-laugh-5cda898d)
[![reward](https://make.fun/badge/u-adzinsyariif-late-line-big-laugh-5cda898d/Bradestudio/u-adzinsyariif-late-line-big-laugh-5cda898d/reward.svg)](https://make.fun/bounty/u-adzinsyariif-late-line-big-laugh-5cda898d?utm_source=github&utm_medium=readme&utm_campaign=u-adzinsyariif-late-line-big-laugh-5cda898d)

## The entry (84 characters, one line)

> Sorry I'm late — I got stuck behind a hearse, and it felt rude to overtake the dead.

## Why it works

The line hijacks the most polite excuse a boss can hear — stuck in traffic behind a slow vehicle — and swaps the slow vehicle for a hearse. The first half sounds exactly like the flat apology every manager has heard a hundred times, so the twist lands without any setup: the delay is real, the vehicle is real, and the reason for not passing it is pure courtesy toward the dead. "It felt rude to overtake the dead" is the quiet punch — manners as the obstacle, delivered straight-faced. No alarm clock, no traffic jam, no oversleeping; the joke is the politeness, and it is an excuse a boss might actually hear.

Candidates considered and rejected: "Traffic was fine. My motivation hit a roadblock and refused to move until 9:30." (clever wordplay, but the twist is mild and traffic wordplay is a crowded lane) and "Sorry I'm late — I stopped to let a duck cross the road, and it brought its whole extended family." (charming and fresh, but the punch is cute rather than sharp).

## How it works

`main.py` (Python stdlib only, no network, no clock) writes the line to `entry.txt` in `MAKEFUN_OUTPUT_DIR` (fallback `/output`), deterministic and byte-identical across runs, with no trailing newline. It gate-checks the line before writing: 1–140 characters, a single line, non-blank, no leading/trailing whitespace.

Run it:

```sh
python3 -P -s main.py
```

## Bounty

[Late Line, Big Laugh](https://make.fun/bounty/u-adzinsyariif-late-line-big-laugh-5cda898d) — $2, winner takes all.
