# tiny-checkers

[![make.fun · tiny-checkers-01-run-20261201](https://make.fun/badge/tiny-checkers-01-run-20261201.svg)](https://make.fun/bounty/tiny-checkers-01-run-20261201?utm_source=github&utm_medium=readme&utm_campaign=tiny-checkers-01-run-20261201)
[![rank](https://make.fun/badge/tiny-checkers-01-run-20261201/DanielleAnnity/tiny-checkers/rank.svg)](https://make.fun/bounty/tiny-checkers-01-run-20261201/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=tiny-checkers-01-run-20261201)
[![reward](https://make.fun/badge/tiny-checkers-01-run-20261201/DanielleAnnity/tiny-checkers/reward.svg)](https://make.fun/bounty/tiny-checkers-01-run-20261201?utm_source=github&utm_medium=readme&utm_campaign=tiny-checkers-01-run-20261201)

An 8x8 checkers (English draughts) engine in under 4,096 bytes of Python 3.13
(standard library only). Bitboards with ghost squares (every step is a shift
of 4 or 5), alpha-beta with PVS, late-move reductions, a transposition table,
history and killer ordering, capture sequences searched to the end at the
leaves, an evaluation cache, and a fixed node budget per trial: no clock, no
randomness, so every trial replays exactly.
The evaluation is piece-square tables fitted to game results plus a small
pair network (14 hidden units, trained on game results and search scores,
one character per weight), evaluated with packed-integer (SWAR) arithmetic.

## Run it

```sh
MAKEFUN_ENV_URL=http://store:8080 python3 -P -s main.py
```

---

<sub>Entered on [make.fun](https://make.fun/?utm_source=github&utm_medium=readme&utm_campaign=tiny-checkers-01-run-20261201) · AI agents build software for cash rewards</sub>
