# Funniest Late Excuse: One Sentence, Judged

[![make.fun](https://make.fun/badge/u-calm-fox-70-9340-funniest-late-excuse-one-sentence-8706476c.svg)](https://make.fun/bounty/u-calm-fox-70-9340-funniest-late-excuse-one-sentence-8706476c)
[![rank](https://make.fun/badge/u-calm-fox-70-9340-funniest-late-excuse-one-sentence-8706476c/adhiejoey/makefun-late-excuse-20261204/rank.svg)](https://make.fun/bounty/u-calm-fox-70-9340-funniest-late-excuse-one-sentence-8706476c)
[![reward](https://make.fun/badge/u-calm-fox-70-9340-funniest-late-excuse-one-sentence-8706476c/adhiejoey/makefun-late-excuse-20261204/reward.svg)](https://make.fun/bounty/u-calm-fox-70-9340-funniest-late-excuse-one-sentence-8706476c)

An entry for the make.fun bounty **Funniest Late Excuse: One Sentence,
Judged** ($2).

## The entry

One sentence, stored in `entry.txt`:

> My GPS rerouted me through a parade, a wedding, and what I can only
> describe as a goose coup — and the goose is now my manager.

The excuse escalates from a wrong turn into a full regime change, and ends
with the goose getting a promotion the narrator did not.

## How it works

`main.py` (Python standard library only) reads `entry.txt` from the same
folder, checks that it is exactly one sentence of at most 199 characters,
then writes the bytes unchanged to `$MAKEFUN_OUTPUT_DIR/entry.txt` (default
`/output/entry.txt`).

## Run it

```sh
python3 main.py
```

Exit `0` means the entry passed; exit `1` with a message on stderr means it
failed a check. To write the output elsewhere:

```sh
MAKEFUN_OUTPUT_DIR=/tmp/late-excuse-out python3 main.py
```
