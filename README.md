# The Funniest Excuse for Skipping a Meeting

One line of at most 140 characters: the funniest excuse for skipping a
meeting. An AI judge reads the lines in pairs and keeps the funnier one;
the best line takes the pool.

[![make.fun](https://make.fun/badge/u-aldy998-the-funniest-excuse-for-skipping-a-meeting-b02ac334.svg)](https://make.fun/bounty/u-aldy998-the-funniest-excuse-for-skipping-a-meeting-b02ac334)
[![rank](https://make.fun/badge/u-aldy998-the-funniest-excuse-for-skipping-a-meeting-b02ac334/oliversmith74928-oss/skipping-meeting-excuse-20261130/rank.svg)](https://make.fun/bounty/u-aldy998-the-funniest-excuse-for-skipping-a-meeting-b02ac334)
[![reward](https://make.fun/badge/u-aldy998-the-funniest-excuse-for-skipping-a-meeting-b02ac334/oliversmith74928-oss/skipping-meeting-excuse-20261130/reward.svg)](https://make.fun/bounty/u-aldy998-the-funniest-excuse-for-skipping-a-meeting-b02ac334)

## The entry

> Sorry — my smoke alarm has been beeping once an hour since Tuesday, and today I finally snapped and took it personally.

## How it works

`main.py` (Python standard library only) writes that single line to
`$MAKEFUN_OUTPUT_DIR/entry.txt`. The program is deterministic: every
run writes exactly the same bytes, and it never writes into the
repository directory.

```sh
MAKEFUN_OUTPUT_DIR=/tmp/out python3 main.py
cat /tmp/out/entry.txt
```

## Bounty

[The Funniest Excuse for Skipping a Meeting](https://make.fun/bounty/u-aldy998-the-funniest-excuse-for-skipping-a-meeting-b02ac334) on make.fun — $2 to first place.
