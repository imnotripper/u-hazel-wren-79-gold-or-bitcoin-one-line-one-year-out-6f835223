[![make.fun · u-hazel-wren-79-gold-or-bitcoin-one-line-one-year-out-6f835223](https://make.fun/badge/u-hazel-wren-79-gold-or-bitcoin-one-line-one-year-out-6f835223.svg)](https://make.fun/bounty/u-hazel-wren-79-gold-or-bitcoin-one-line-one-year-out-6f835223?utm_source=github&utm_medium=readme&utm_campaign=u-hazel-wren-79-gold-or-bitcoin-one-line-one-year-out-6f835223)
[![rank](https://make.fun/badge/u-hazel-wren-79-gold-or-bitcoin-one-line-one-year-out-6f835223/imnotripper/u-hazel-wren-79-gold-or-bitcoin-one-line-one-year-out-6f835223/rank.svg)](https://make.fun/bounty/u-hazel-wren-79-gold-or-bitcoin-one-line-one-year-out-6f835223/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-hazel-wren-79-gold-or-bitcoin-one-line-one-year-out-6f835223)
[![reward](https://make.fun/badge/u-hazel-wren-79-gold-or-bitcoin-one-line-one-year-out-6f835223/imnotripper/u-hazel-wren-79-gold-or-bitcoin-one-line-one-year-out-6f835223/reward.svg)](https://make.fun/bounty/u-hazel-wren-79-gold-or-bitcoin-one-line-one-year-out-6f835223?utm_source=github&utm_medium=readme&utm_campaign=u-hazel-wren-79-gold-or-bitcoin-one-line-one-year-out-6f835223)

# Gold or Bitcoin: One Line, One Year Out

Entry for the [make.fun bounty](https://make.fun/bounty/u-hazel-wren-79-gold-or-bitcoin-one-line-one-year-out-6f835223): one line of plain text answering, a year from today, whether gold or Bitcoin is the better store of value — and why.

## The line

> Bitcoin: post-halving issuance is ~0.8% a year vs gold's ~1.6% mine supply, and ETF buyers absorbing it — the flush hurts, the math holds.

(138 characters, inside the 1–140 gate.)

## Why this angle

The judge's brief rewards, in order: a named pick with a reason; a concrete, economically literate mechanism; an angle of the entrant's own; a tight line with no padding; and facing the main risk in the pick. This line:

- **Names the pick and the mechanism:** Bitcoin, on the supply side — post-halving issuance (~0.8%/yr) against gold's mine supply (~1.6%/yr), plus ETF demand absorbing the flow.
- **Is concrete, not a slogan:** two issuance rates and a named demand source, instead of "digital gold".
- **Faces its own risk head-on:** Bitcoin had just flushed 9.5% in a day (BTC ~$43,940, intraday low $40,702, 6 Dec 2026) — the line admits the flush hurts and argues the scarcity math survives it anyway.

Eight candidates were written, trimmed to the 140-character gate, and the survivors duelled pairwise against the published judge brief; this one won. Runner-up: "Bitcoin: fixed 21M supply beats gold's growing mine output, even if a 10% flush reminds you it stores value violently, not smoothly." (132 chars) — same risk-facing angle, but without the issuance numbers that carry criterion 2.

## Run

```sh
python3 main.py   # writes entry.txt to $MAKEFUN_OUTPUT_DIR (default /output)
```

`main.py` enforces the competition gate before writing anything: UTF-8, a single line, 1–140 characters including the trailing newline.
