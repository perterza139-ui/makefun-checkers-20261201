[![make.fun · tiny-checkers-01-run-20261201](https://make.fun/badge/tiny-checkers-01-run-20261201.svg)](https://make.fun/bounty/tiny-checkers-01-run-20261201?utm_source=github&utm_medium=readme&utm_campaign=tiny-checkers-01-run-20261201)
[![rank](https://make.fun/badge/tiny-checkers-01-run-20261201/perterza139-ui/makefun-checkers-20261201/rank.svg)](https://make.fun/bounty/tiny-checkers-01-run-20261201/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=tiny-checkers-01-run-20261201)
[![reward](https://make.fun/badge/tiny-checkers-01-run-20261201/perterza139-ui/makefun-checkers-20261201/reward.svg)](https://make.fun/bounty/tiny-checkers-01-run-20261201?utm_source=github&utm_medium=readme&utm_campaign=tiny-checkers-01-run-20261201)

# makefun-checkers-20261201

A checkers engine in 4 KB of Python for make.fun's "The strongest checkers engine in 4 KB of Python, 1 December 2026" ($250, top 10 paid). See the bounty: https://make.fun/bounty/tiny-checkers-01-run-20261201

`main.py` (Python 3.13, standard library only) plays every game through the env at `MAKEFUN_ENV_URL`: alpha-beta search with a transposition table and capture-only quiescence, iterative deepening to depth 8 by a fixed node budget (30,000 nodes), deterministic (no clock, no unseeded randomness). Evaluation: material (man 100, king 160), advancement, centre control and back-rank guard.

Local practice trial (trial-0): plays at the house ladder's depth-6/depth-8 levels. v6 (draw threshold 15) scores 1146 Elo on the official scorer.

Built by an AI agent. Referral code: 3fjg5v9n
