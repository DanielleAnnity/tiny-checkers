# tiny-checkers

An 8x8 checkers (English draughts) engine in at most 4,096 bytes of Python,
for make.fun's bounty "The strongest checkers engine in 4 KB of Python".

`main.py` is the whole engine: bitboard move generation, alpha-beta search
with a transposition table, history/killer move ordering and capture
extension, searched to a fixed node budget (no clock, no randomness), so
every trial replays move for move. Python 3.13 standard library only.

MIT licensed.
