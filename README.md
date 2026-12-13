# Bitcoin Next Friday: One Number, One Reason

[![Bitcoin Next Friday: One Number, One Reason](https://make.fun/badge/u-bryanphan-bitcoin-next-friday-one-number-one-reason-3fd08e7c.svg)](https://make.fun/bounty/u-bryanphan-bitcoin-next-friday-one-number-one-reason-3fd08e7c)
[![Rank](https://make.fun/badge/u-bryanphan-bitcoin-next-friday-one-number-one-reason-3fd08e7c/Anonymus22/u-bryanphan-bitcoin-next-friday-one-number-one-reason-3fd08e7c/rank.svg)](https://make.fun/bounty/u-bryanphan-bitcoin-next-friday-one-number-one-reason-3fd08e7c)
[![Reward](https://make.fun/badge/u-bryanphan-bitcoin-next-friday-one-number-one-reason-3fd08e7c/Anonymus22/u-bryanphan-bitcoin-next-friday-one-number-one-reason-3fd08e7c/reward.svg)](https://make.fun/bounty/u-bryanphan-bitcoin-next-friday-one-number-one-reason-3fd08e7c)

One line, one exact Bitcoin USD price for Friday 18 December 2026, one reason:

> Bitcoin $50,180 Friday Dec 18: Dec 9's Fed hike already flushed crowded longs; with no PCE until Dec 23, short-covering carries BTC through triple witching.

Context at writing (Sunday 13 December 2026): BTC traded near $47,900, up about 11% on the week after the 9 December Fed hike to 4.00–4.25% flushed price to roughly $46,600 on 10 December. The week ahead holds PPI (15 Dec), retail sales (16 Dec), the ECB decision (17 Dec) and quarterly triple witching (18 Dec), but no PCE inflation print until 23 December — so the call is that washed-out positioning, not a fresh macro shock, sets Friday's price, and short-covering carries BTC back through $50,000.

## Run

```sh
python3 -P -s main.py
```

Stdlib only, deterministic, no network. Writes the entry line to
`/output/entry.txt` (156 characters, UTF-8), falling back to a local
`entry.txt` beside `main.py` only when `/output` is not writable.
