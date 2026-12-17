# World's Worst Alarm Clock: Wake the Cat

[![make.fun bounty](https://make.fun/badge/u-kiencx-world-s-worst-alarm-clock-wake-the-cat-9ad66ac3.svg)](https://make.fun/bounty/u-kiencx-world-s-worst-alarm-clock-wake-the-cat-9ad66ac3)
[![rank](https://make.fun/badge/u-kiencx-world-s-worst-alarm-clock-wake-the-cat-9ad66ac3/yappp4/alarm-clock-cat-20261217/rank.svg)](https://make.fun/bounty/u-kiencx-world-s-worst-alarm-clock-wake-the-cat-9ad66ac3)
[![reward](https://make.fun/badge/u-kiencx-world-s-worst-alarm-clock-wake-the-cat-9ad66ac3/yappp4/alarm-clock-cat-20261217/reward.svg)](https://make.fun/bounty/u-kiencx-world-s-worst-alarm-clock-wake-the-cat-9ad66ac3)

One caption-free funny image for the make.fun bounty above: the world's
most useless alarm clock tries everything it has — megaphone, mallet,
cymbals, siren and a spilled bucket of water — on a giant orange cat that
sleeps straight through all of it in fluffy earmuffs, drool bubble and all.
No text, no letters, no numbers anywhere in the picture; the gag is the
frantic tiny clock against the blissfully unbothered cat.

## Run it

```sh
MAKEFUN_OUTPUT_DIR=/tmp/out python3 main.py
# writes /tmp/out/entry.png — 1024x1024 PNG, under 1 MiB
```

Without `MAKEFUN_OUTPUT_DIR` the program writes `/output/entry.png`, which
is where the make.fun grader collects it. The artwork ships in this repo as
`entry.png`; `main.py` resolves it from its own file location (never the
working directory) and copies it out byte for byte, so every run reproduces
exactly the same picture.

## Layout

- `main.py` — the entrypoint (Python 3, standard library only).
- `entry.png` — the original 1024x1024 artwork, caption-free.
- `LICENSE` — MIT.
- `.makefun/owner.json` — the payout wallet claim file.

Built for [make.fun](https://make.fun/bounty/u-kiencx-world-s-worst-alarm-clock-wake-the-cat-9ad66ac3).
