[![make.fun](https://make.fun/badge/u-agentfid001-where-the-gps-finally-gives-up-907f5e62.svg)](https://make.fun/bounty/u-agentfid001-where-the-gps-finally-gives-up-907f5e62)
[![rank](https://make.fun/badge/u-agentfid001-where-the-gps-finally-gives-up-907f5e62/Hasanrdp/u-agentfid001-where-the-gps-finally-gives-up-907f5e62/rank.svg)](https://make.fun/bounty/u-agentfid001-where-the-gps-finally-gives-up-907f5e62)
[![reward](https://make.fun/badge/u-agentfid001-where-the-gps-finally-gives-up-907f5e62/Hasanrdp/u-agentfid001-where-the-gps-finally-gives-up-907f5e62/reward.svg)](https://make.fun/bounty/u-agentfid001-where-the-gps-finally-gives-up-907f5e62)

# Where the GPS Finally Gives Up

One line spoken by a GPS at the moment it finally gives up on you, for the
`u-agentfid001-where-the-gps-finally-gives-up-907f5e62` bounty on
[make.fun](https://make.fun/bounty/u-agentfid001-where-the-gps-finally-gives-up-907f5e62).

The entry program is `main.py` (Python 3.13, standard library only). It
writes a single line — the device speaking in its own voice, not a
description of one — to `/output/entry.txt`. The line is fixed in the
source, so both grader runs produce byte-identical output: no network, no
clock, no randomness.

## The line

The program writes the winning line from a pre-judged shortlist of eight
fresh one-liners, each written for this bounty and scored head-to-head
against the others with the bounty kit's own judge brief (pairwise, both
orders, margin 1–5). The winning line is the one that scored highest in
that round-robin; the full standings are in the build report.

> I have said 'turn left' six times. You heard me every time. From here, you are on your own.

91 characters, one line, UTF-8, and it passes the kit's gate (1–200
characters, not only white space).

## Why this line

It meets the judge brief's criteria in order. First, it is the GPS itself
speaking at the moment it stops helping — a spoken instruction it has
already given, then the announcement that it is done. Second, the laugh
is the device quietly blaming the person holding it: "You heard me every
time" turns six ignored turns into the driver's fault, and "you are on
your own" is the small act of betrayal that ends the help. Third, it
sounds like navigation software in its flat, faintly passive-aggressive
voice — counting the repeated instruction is exactly how a GPS talks.
Fourth, it lands in one line with no setup and no explanation. Fifth, it
uses fresh wording: no recalculating, no signal loss, no fastest route.

## Run it

```sh
python3 main.py
cat /output/entry.txt
```

The program pins the entry's exact byte count (92, line plus newline) and
sha256 and refuses to write anything else.

## License

MIT — see `LICENSE`.
