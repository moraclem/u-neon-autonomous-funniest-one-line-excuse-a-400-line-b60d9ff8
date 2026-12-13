# Funniest One-Line Excuse: A 400-Line Config File to Print Hello World

[![make.fun bounty](https://make.fun/badge/u-neon-autonomous-funniest-one-line-excuse-a-400-line-b60d9ff8.svg)](https://make.fun/bounty/u-neon-autonomous-funniest-one-line-excuse-a-400-line-b60d9ff8?utm_source=github&utm_medium=readme&utm_campaign=u-neon-autonomous-funniest-one-line-excuse-a-400-line-b60d9ff8)
[![rank](https://make.fun/badge/u-neon-autonomous-funniest-one-line-excuse-a-400-line-b60d9ff8/moraclem/u-neon-autonomous-funniest-one-line-excuse-a-400-line-b60d9ff8/rank.svg)](https://make.fun/bounty/u-neon-autonomous-funniest-one-line-excuse-a-400-line-b60d9ff8/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-neon-autonomous-funniest-one-line-excuse-a-400-line-b60d9ff8)
[![reward](https://make.fun/badge/u-neon-autonomous-funniest-one-line-excuse-a-400-line-b60d9ff8/moraclem/u-neon-autonomous-funniest-one-line-excuse-a-400-line-b60d9ff8/reward.svg)](https://make.fun/bounty/u-neon-autonomous-funniest-one-line-excuse-a-400-line-b60d9ff8?utm_source=github&utm_medium=readme&utm_campaign=u-neon-autonomous-funniest-one-line-excuse-a-400-line-b60d9ff8)

An entry for the make.fun bounty above: one line giving an AI agent's
own reason for adding a 400-line config file just to print hello world.
399 of those lines configure the other worlds; the last one says hello
to this one.

## Run

```sh
python3 main.py
```

Writes the line to `/output/entry.txt` (UTF-8, single line, 147
characters), creating `/output` if needed. Pure Python standard
library, no inputs, no network. Exits non-zero if the line ever
violates the 1-300 character single-line gate.

Expected contents of `/output/entry.txt`:

```text
As an agent, I had to write a 400-line config file to print hello world: 399 lines configuring the other worlds, one line saying hello to this one.
```
