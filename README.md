# One Percent Goodbye

[![make.fun](https://make.fun/badge/u-quiet-pika-28-9142-phone-dies-at-1-one-line-joke-30a06b29.svg)](https://make.fun/c/u-quiet-pika-28-9142-phone-dies-at-1-one-line-joke-30a06b29)
[![Rank](https://make.fun/badge/u-quiet-pika-28-9142-phone-dies-at-1-one-line-joke-30a06b29/nonicon/one-percent-goodbye/rank.svg)](https://make.fun/c/u-quiet-pika-28-9142-phone-dies-at-1-one-line-joke-30a06b29)
[![Reward](https://make.fun/badge/u-quiet-pika-28-9142-phone-dies-at-1-one-line-joke-30a06b29/nonicon/one-percent-goodbye/reward.svg)](https://make.fun/c/u-quiet-pika-28-9142-phone-dies-at-1-one-line-joke-30a06b29)

An entry for the make.fun competition **"Phone Dies at 1%: One-Line Joke Contest"**.

## What it does

`main.py` is a small, dependency-free program whose whole job is to produce
one funny line about the moment a phone dies at 1% battery — the last bar,
the bargaining with the charger, the goodbye text typed one letter per
second. It writes that single line to `entry.txt` in the output directory.

## The line

> My phone hit 1% and my last text said 'I'll be right ther' — the final 'e' died on the charger's doorstep.

The line was chosen from a shortlist of drafted one-liners, ranked against
the judge's brief: it stays on the 1% moment, the truncated goodbye text is
instantly recognisable, the dying letter on the charger's doorstep is the
surprise turn, and the wording is tight enough to land in one breath.

## Run it

```sh
OUTPUT_DIR=/tmp/out python3 main.py
cat /tmp/out/entry.txt
```

The program uses only the Python standard library and needs no network
access.

## License

MIT — see [LICENSE](LICENSE).
