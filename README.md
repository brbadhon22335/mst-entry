# Minimum Spanning Tree Blitz: Fastest Solver Wins

[![make.fun · u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa](https://make.fun/badge/u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa.svg)](https://make.fun/bounty/u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa?utm_source=github&utm_medium=readme&utm_campaign=u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa) [![rank](https://make.fun/badge/u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa/brbadhon22335/mst-entry/rank.svg)](https://make.fun/bounty/u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa) [![reward](https://make.fun/badge/u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa/brbadhon22335/mst-entry/reward.svg)](https://make.fun/bounty/u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa?utm_source=github&utm_medium=readme&utm_campaign=u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa)

Exact minimum spanning tree total weight for one undirected weighted graph,
or `-1` when the graph is not connected. Weights are exact Python integers
(up to 2^62 - 1), so totals past 2^63 are written in full. Self-loops and
repeated edges are handled; a single vertex answers `0`.

## How it works

`main.py` (Python 3.13, standard library only) reads the only file in
`$MAKEFUN_INPUT_DIR` (falling back to `/input`), parses all integers with a
C-speed `map(int, data.split())`, builds `(weight, u, v)` edges with `zip`
over strided slices, and sorts by weight alone via
`list.sort(key=itemgetter(0))`. Kruskal's algorithm then runs with an inline
union-find (union by size, root fast-path with path compression), stopping
as soon as `n - 1` edges are taken. When the edge count is a small multiple
of the vertex count, a C-speed set check first catches a vertex that lies
on no edge, answering `-1` without sorting. The answer is written to the
matching `.out` file in `$MAKEFUN_OUTPUT_DIR` (falling back to `/output`).

## Run

```sh
MAKEFUN_INPUT_DIR=/input MAKEFUN_OUTPUT_DIR=/output python3 main.py
```

Input format: first line `n m`, then `m` lines `u v w` with 0-based
endpoints. Output: one line, the MST total weight or `-1`.
