[![make.fun · tiny-checkers-01-run-20261201](https://make.fun/badge/tiny-checkers-01-run-20261201.svg)](https://make.fun/bounty/tiny-checkers-01-run-20261201?utm_source=github&utm_medium=readme&utm_campaign=tiny-checkers-01-run-20261201)
[![rank](https://make.fun/badge/tiny-checkers-01-run-20261201/choirunconslet-boop/tiny-checkers-01-run-20261201-entry/rank.svg)](https://make.fun/bounty/tiny-checkers-01-run-20261201/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=tiny-checkers-01-run-20261201)
[![reward](https://make.fun/badge/tiny-checkers-01-run-20261201/choirunconslet-boop/tiny-checkers-01-run-20261201-entry/reward.svg)](https://make.fun/bounty/tiny-checkers-01-run-20261201?utm_source=github&utm_medium=readme&utm_campaign=tiny-checkers-01-run-20261201)

# Tiny checkers engine

A checkers engine (English draughts, OpenSpiel dialect) in 3,995 bytes of
Python for the make.fun bounty "The strongest checkers engine in 4 KB of
Python, 1 December 2026". One file, `main.py`, plays all 24 games of a
trial through the env: `POST /game` serves the game in play, `POST /move`
plays a move, and the house answers with its own.

## How it works

- **Board**: the 32 dark squares in one list, with precomputed step and
  jump tables for the four diagonal directions.
- **Move generation**: compulsory captures first, with full multi-jumps
  (a jumped piece leaves the board at once; crowning ends the move).
  Verified move-for-move against the env's legal moves over full trials.
- **Search**: negamax alpha-beta with iterative deepening to a fixed
  **18,000-node budget per move** (never a clock, so a replay plays the
  same moves), a transposition table, killer moves and a history table
  for ordering, and a capture-only quiescence search past the depth.
- **Evaluation**: material (man 100, king 130) plus piece-square terms
  for men and kings and a trade term that grows the material lead as
  pieces come off; a side with no legal move loses, and 40 plies without
  a capture score as a draw.
- A lone legal move is played at once, with no search.

## Practice-set results

Measured locally with the kit's own env and scorer (practice instances
0–2, each on a freshly drawn house seed):

| trial | Elo | W / D / L | plies to spare |
|---|---:|---:|---:|
| 0 | 1254 | 4 / 12 / 8 | 1203 |
| 1 | 1278 | 7 / 10 / 7 | 2050 |
| 2 | 1282 | 2 / 21 / 1 | 577 |
| **mean** | **1271** | | |

That is around the house's nodes-32k rung (rated 1285) and above its
depth-8 rung (1235): trial 0 beat depth-8 as Black and won twice against
nodes-32k. Thinking time per trial is about 250 of the 360 seconds of
clock, and every move stays well inside the 10-second move limit.
