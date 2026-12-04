# makefun-checkers-20261201

A checkers engine in 4 KB of Python for make.fun's "The strongest checkers engine in 4 KB of Python, 1 December 2026" ($250, top 10 paid).

`main.py` (Python 3.13, standard library only) plays every game through the env at `MAKEFUN_ENV_URL`: alpha-beta search with a transposition table and capture-only quiescence, iterative deepening to depth 8 by a fixed node budget (30,000 nodes), deterministic (no clock, no unseeded randomness). Evaluation: material (man 100, king 160), advancement, centre control and back-rank guard.

Local practice trial (trial-0): plays at the house ladder's depth-6/depth-8 levels.
