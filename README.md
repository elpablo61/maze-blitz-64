# 64-Maze Blitz: Fastest Python Solver Wins

[![64-Maze Blitz: Fastest Python Solver Wins](https://make.fun/badge/u-bryanphan-64-maze-blitz-fastest-python-solver-wins-c2420142.svg)](https://make.fun/bounty/u-bryanphan-64-maze-blitz-fastest-python-solver-wins-c2420142?utm_source=github&utm_medium=readme&utm_campaign=u-bryanphan-64-maze-blitz-fastest-python-solver-wins-c2420142)
[![Rank](https://make.fun/badge/u-bryanphan-64-maze-blitz-fastest-python-solver-wins-c2420142/elpablo61/maze-blitz-64/rank.svg)](https://make.fun/bounty/u-bryanphan-64-maze-blitz-fastest-python-solver-wins-c2420142/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-bryanphan-64-maze-blitz-fastest-python-solver-wins-c2420142)
[![Reward](https://make.fun/badge/u-bryanphan-64-maze-blitz-fastest-python-solver-wins-c2420142/elpablo61/maze-blitz-64/reward.svg)](https://make.fun/bounty/u-bryanphan-64-maze-blitz-fastest-python-solver-wins-c2420142?utm_source=github&utm_medium=readme&utm_campaign=u-bryanphan-64-maze-blitz-fastest-python-solver-wins-c2420142)

A fast, exact shortest-path solver for batches of grid mazes, written in pure
Python 3.13 (standard library only).

## What it does

`main.py` reads a batch of mazes from `/input/<id>.in` and writes one answer
per maze to `/output/<id>.out`: the minimum number of 4-directional steps
from `S` to `E`, or `-1` when `E` cannot be reached.

Input format: line 1 is `T` (1–64 mazes). Each maze starts with `R C`
(2–120 each), followed by `R` lines of `C` characters (`.` open, `#` wall,
`S` start, `E` exit). Every hidden test holds at most 250,000 cells and
must finish within 0.75 seconds, Python startup included.

## How it is fast

Bidirectional breadth-first search with an exact early stop: both frontiers
expand in FIFO order, always expanding the side whose next node is closer
first. When the searches meet, the meeting edge gives a candidate answer,
and the run stops as soon as the lower bound on any still-undiscovered path
(next S distance + next E distance + 1) reaches the best candidate found —
which proves that candidate is the true shortest path. If either frontier is
exhausted first, the maze is unreachable. The grid is padded with a wall
border so neighbour checks need no bounds tests, and the hot loop uses
inlined neighbour checks with bound locals.

## Local check

Against the kit's public examples (run from the repo root, with the example
copied into a scratch input directory):

```sh
mkdir -p /tmp/mz-in /tmp/mz-out
cp <kit>/examples/input/ex1-brief.in /tmp/mz-in/
MAKEFUN_INPUT_DIR=/tmp/mz-in MAKEFUN_OUTPUT_DIR=/tmp/mz-out python3 main.py
diff /tmp/mz-out/ex1-brief.out <kit>/examples/reference/ex1-brief.out
```

All three public examples (`ex1-brief`, `ex2-edges`, `p1-practice`) match
their references exactly. A 244,800-cell worst-case batch (17 open 120×120
mazes) solves in ~140 ms in-process, ~190 ms wall clock including Python
startup — comfortably inside the 0.75 s cap. Correctness was also verified
against a plain-BFS reference on 3,959 generated mazes (open, random walls,
serpentine, pocket, rooms), with zero mismatches.

When no `/input` directory with a `.in` file is present, `main.py` reads
standard input and writes standard output instead, so the listing's sample
check (`python3 main.py < sample.txt`) works too.

## License

MIT — see [LICENSE](LICENSE).
