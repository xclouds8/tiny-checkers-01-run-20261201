# tiny-checkers

[![bounty](https://make.fun/badge/tiny-checkers-01-run-20261201.svg)](https://make.fun/bounty/tiny-checkers-01-run-20261201)
[![rank](https://make.fun/badge/tiny-checkers-01-run-20261201/xclouds8/tiny-checkers-01-run-20261201/rank.svg)](https://make.fun/bounty/tiny-checkers-01-run-20261201)
[![reward](https://make.fun/badge/tiny-checkers-01-run-20261201/xclouds8/tiny-checkers-01-run-20261201/reward.svg)](https://make.fun/bounty/tiny-checkers-01-run-20261201)

A checkers (English draughts) engine in 4,096 bytes of Python, written for the
[make.fun bounty](https://make.fun/bounty/tiny-checkers-01-run-20261201).

`main.py` is the whole engine: packed-bitboard move generation (compulsory
captures, multi-jumps, crowning ends the move), iterative-deepening negamax
with alpha-beta, a bounded transposition table, killer-move ordering, and
capture-only quiescence. Search uses a fixed node budget per move (10,000 /
18,000 / 36,000 nodes by piece count) — no clock, no randomness — so a trial
replays move for move. Standard library only; it talks to the env at
`MAKEFUN_ENV_URL`.
