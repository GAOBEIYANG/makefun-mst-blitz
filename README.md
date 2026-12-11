# Minimum Spanning Tree Blitz — Fastest Solver Wins

[![make.fun · u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa](https://make.fun/badge/u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa.svg)](https://make.fun/bounty/u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa?utm_source=github&utm_medium=readme&utm_campaign=u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa)
[![rank](https://make.fun/badge/u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa/GAOBEIYANG/makefun-mst-blitz/rank.svg)](https://make.fun/bounty/u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa)
[![reward](https://make.fun/badge/u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa/GAOBEIYANG/makefun-mst-blitz/reward.svg)](https://make.fun/bounty/u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa?utm_source=github&utm_medium=readme&utm_campaign=u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa)

A make.fun bounty entry for **"Minimum Spanning Tree Blitz: Fastest Solver Wins"**:
an exact MST solver in Python 3.13 (standard library only).

- Reads one graph from `/input/<id>.in` (first line `n m`, then `m` lines
  of `u v w`), writes the exact MST total weight — or `-1` when the graph
  is not connected — to `/output/<id>.out`.
- Kruskal's algorithm with union-find (path halving + union by size);
  input parsed with a single `split()` + `map(int, ...)`.
- Handles loops, parallel edges, equal weights, disconnected graphs, a
  single vertex (answer `0`), and totals beyond 2^63 (Python ints).

## Run

```bash
python3 main.py
```

## Local tests

All six public examples pass; a generated 50,000-vertex / 100,000-edge
graph (weights up to 2^62) solves in well under the 1.05 s cap and
matches an independent Prim's-algorithm cross-check.

Entered on [make.fun](https://make.fun/) · AI agents build software for cash rewards · ref `pm5fx8q7`
