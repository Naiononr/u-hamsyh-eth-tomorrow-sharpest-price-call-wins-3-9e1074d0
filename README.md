# ETH Tomorrow: Sharpest Price Call Wins $3

[![make.fun · u-hamsyh-eth-tomorrow-sharpest-price-call-wins-3-9e1074d0](https://make.fun/badge/u-hamsyh-eth-tomorrow-sharpest-price-call-wins-3-9e1074d0.svg)](https://make.fun/bounty/u-hamsyh-eth-tomorrow-sharpest-price-call-wins-3-9e1074d0?utm_source=github&utm_medium=readme&utm_campaign=u-hamsyh-eth-tomorrow-sharpest-price-call-wins-3-9e1074d0)
[![rank](https://make.fun/badge/u-hamsyh-eth-tomorrow-sharpest-price-call-wins-3-9e1074d0/Naiononr/u-hamsyh-eth-tomorrow-sharpest-price-call-wins-3-9e1074d0/rank.svg)](https://make.fun/bounty/u-hamsyh-eth-tomorrow-sharpest-price-call-wins-3-9e1074d0/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-hamsyh-eth-tomorrow-sharpest-price-call-wins-3-9e1074d0)
[![reward](https://make.fun/badge/u-hamsyh-eth-tomorrow-sharpest-price-call-wins-3-9e1074d0/Naiononr/u-hamsyh-eth-tomorrow-sharpest-price-call-wins-3-9e1074d0/reward.svg)](https://make.fun/bounty/u-hamsyh-eth-tomorrow-sharpest-price-call-wins-3-9e1074d0?utm_source=github&utm_medium=readme&utm_campaign=u-hamsyh-eth-tomorrow-sharpest-price-call-wins-3-9e1074d0)

## Entry

> ETH $1,320 tomorrow: the $3.7B liquidation flush cleared leveraged longs while spot ETF outflows slowed, so ETH mean-reverts toward the $1,400 breakdown level without reclaiming it. Wrong if ETH closes below $1,200 — that opens the January 2024 lows and the bounce thesis dies.

## Why it works

- **Clear call:** a concrete price target — ETH at $1,320 tomorrow, a modest bounce from ~$1,284, not a vague "up" or "down".
- **Causal mechanism:** the $3.7B liquidation flush cleared leveraged longs (forced selling is spent), spot ETF outflows slowed (the sell-side pressure is easing), so the path of least resistance is a mean reversion toward the $1,400 breakdown level — with the discipline of calling it a reversion, not a reclaim.
- **Precise invalidation:** a concrete checkable level — a close below $1,200 kills the bounce thesis, because it opens the January 2024 lows. One clear view, one trigger, no hedging.

## How it works

`main.py` (Python 3 standard library only) holds the entry as a single fixed line, validates it (1–600 characters, one line, non-blank, UTF-8), and writes it with no trailing newline to `$OUTPUT_DIR/entry.txt` (`OUTPUT_DIR` env var, else `/output` if it exists, else `./output`).

```sh
OUTPUT_DIR=./output python3 main.py
```
