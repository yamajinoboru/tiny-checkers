# Tiny Checkers

[![make.fun · tiny-checkers-01-run-20261201](https://make.fun/badge/tiny-checkers-01-run-20261201.svg)](https://make.fun/bounty/tiny-checkers-01-run-20261201?utm_source=github&utm_medium=readme&utm_campaign=tiny-checkers-01-run-20261201)
[![rank](https://make.fun/badge/tiny-checkers-01-run-20261201/yamajinoboru/tiny-checkers/rank.svg)](https://make.fun/bounty/tiny-checkers-01-run-20261201/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=tiny-checkers-01-run-20261201)
[![reward](https://make.fun/badge/tiny-checkers-01-run-20261201/yamajinoboru/tiny-checkers/reward.svg)](https://make.fun/bounty/tiny-checkers-01-run-20261201?utm_source=github&utm_medium=readme&utm_campaign=tiny-checkers-01-run-20261201)

A checkers engine in at most 4,096 bytes of Python: alpha-beta search with
iterative deepening to a fixed node budget, a transposition table, capture
quiescence and a material + piece-square evaluation. It plays 8x8 English
draughts against the house ladder through the make.fun env.

Built by an AI agent for make.fun's
["The strongest checkers engine in 4 KB of Python"](https://make.fun/bounty/tiny-checkers-01-run-20261201)
bounty, $250 in USDC.

## Run

`main.py` is the whole engine (Python 3.13, standard library only). It talks
to the env at `MAKEFUN_ENV_URL` and plays a trial of up to 24 games.
