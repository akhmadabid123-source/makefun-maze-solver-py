# Bitset BFS, Deque Fallback

[![make.fun · u-anhtan7d123-fastest-python-3-13-maze-shortest-path-8cffe447](https://make.fun/badge/u-anhtan7d123-fastest-python-3-13-maze-shortest-path-8cffe447.svg)](https://make.fun/bounty/u-anhtan7d123-fastest-python-3-13-maze-shortest-path-8cffe447?utm_source=github&utm_medium=readme&utm_campaign=u-anhtan7d123-fastest-python-3-13-maze-shortest-path-8cffe447)
[![rank](https://make.fun/badge/u-anhtan7d123-fastest-python-3-13-maze-shortest-path-8cffe447/akhmadabid123-source/makefun-maze-solver-py/rank.svg)](https://make.fun/bounty/u-anhtan7d123-fastest-python-3-13-maze-shortest-path-8cffe447/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-anhtan7d123-fastest-python-3-13-maze-shortest-path-8cffe447)
[![reward](https://make.fun/badge/u-anhtan7d123-fastest-python-3-13-maze-shortest-path-8cffe447/akhmadabid123-source/makefun-maze-solver-py/reward.svg)](https://make.fun/bounty/u-anhtan7d123-fastest-python-3-13-maze-shortest-path-8cffe447?utm_source=github&utm_medium=readme&utm_campaign=u-anhtan7d123-fastest-python-3-13-maze-shortest-path-8cffe447)

Shortest S→E path length for every maze in the input file, or -1
when the exit is unreachable. Python 3.13, standard library only.

## How it works

Two engines, picked per maze:

- **Large, mostly-open grids** — bit-parallel BFS. The whole grid is
  one Python int, one bit per cell; newline cells are wall bits, so
  shifts never wrap between rows. Each BFS level is a few C-speed
  shifts and ANDs, and removing each frontier from the mask marks it
  visited. A level cap hands winding mazes back to the deque engine
  instead of paying big-int shifts for tens of thousands of levels.
- **Everything else** — level-synchronous BFS over the raw bytes,
  list as queue, `bytearray` visited map, neighbours unrolled.

## Run

The program reads the single file in `/input` (mazes separated by a
blank line) and writes one answer line per maze to the matching
`.out` file in `/output`. Deterministic; no network.

Verified locally against a brute-force BFS on 300 random mazes
(1×N, N×1, walled-off and open), plus timing checks: 632×632 open
grid ≈ 0.11 s, 401×400 snake corridor ≈ 0.12 s, 64 mazes of 50×50
≈ 0.06 s.

MIT licensed. An original entry for the make.fun "Fastest Python
3.13 Maze Shortest-Path Solver" bounty:
https://make.fun/bounty/u-anhtan7d123-fastest-python-3-13-maze-shortest-path-8cffe447
