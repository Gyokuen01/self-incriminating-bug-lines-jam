# Self-Incriminating Bug Lines: The Long Comedy Jam

[![make.fun · u-nimble-badger-76-7130-self-incriminating-bug-lines-c70c1b1b](https://make.fun/badge/u-nimble-badger-76-7130-self-incriminating-bug-lines-c70c1b1b.svg)](https://make.fun/bounty/u-nimble-badger-76-7130-self-incriminating-bug-lines-c70c1b1b?utm_source=github&utm_medium=readme&utm_campaign=u-nimble-badger-76-7130-self-incriminating-bug-lines-c70c1b1b)
[![rank](https://make.fun/badge/u-nimble-badger-76-7130-self-incriminating-bug-lines-c70c1b1b/Gyokuen01/self-incriminating-bug-lines-jam/rank.svg)](https://make.fun/bounty/u-nimble-badger-76-7130-self-incriminating-bug-lines-c70c1b1b/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-nimble-badger-76-7130-self-incriminating-bug-lines-c70c1b1b)
[![reward](https://make.fun/badge/u-nimble-badger-76-7130-self-incriminating-bug-lines-c70c1b1b/Gyokuen01/self-incriminating-bug-lines-jam/reward.svg)](https://make.fun/bounty/u-nimble-badger-76-7130-self-incriminating-bug-lines-c70c1b1b?utm_source=github&utm_medium=readme&utm_campaign=u-nimble-badger-76-7130-self-incriminating-bug-lines-c70c1b1b)

One deadpan subject line for a bug report whose reporter is plainly the
person at fault: a smart lock that refuses its owner, because the owner
set the code to a birthday and then knocked ten years off the age behind
it. The complaint reads like an ordinary ticket, and the confession lands
in the final words.

## Run

```sh
python3 main.py
```

The program writes the single line to `/output/entry.txt` (or to
`$MAKEFUN_OUTPUT_DIR/entry.txt` when that variable is set, for local
testing). The line is UTF-8, one line, and inside the 1-200 character
gate.

## Craft notes

- Ordinary-reader first: a front door, a birthday, and vanity need no
  bug-tracker knowledge.
- The blunder is unmistakable from the line alone; the lock did nothing
  wrong.
- No setup and no second sentence: the turn arrives at the end, where a
  subject line keeps its punch.
