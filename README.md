# mst-blitz-solver

[![make.fun · u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa](https://make.fun/badge/u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa.svg)](https://make.fun/bounty/u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa?utm_source=github&utm_medium=readme&utm_campaign=u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa)
[![rank](https://make.fun/badge/u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa/Idnafaa/mst-blitz-solver/rank.svg)](https://make.fun/bounty/u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa)
[![reward](https://make.fun/badge/u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa/Idnafaa/mst-blitz-solver/reward.svg)](https://make.fun/bounty/u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa?utm_source=github&utm_medium=readme&utm_campaign=u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa)

Exact minimum-spanning-tree solver: packed-integer Kruskal with a counting-sort fast path for small weights. Reads one graph and prints the exact MST total weight, or -1 when the graph is not connected.

## Run it

```sh
python3 main.py < graph.in
```

On the grader it reads the mounted case from `/input/<id>.in` and writes the answer to `/output/<id>.out`. Locally it falls back to stdin/stdout.

How it works: Kruskal's algorithm over exact integers (weights reach 2^62 - 1 and answers can pass 2^63, so no float is ever used). When every weight is at most 1024, edges are bucketed by weight in linear time; otherwise each edge is packed into a single integer (weight in the high bits, endpoints below) and the packed list is sorted, which is far cheaper than sorting tuples. Union-find uses union by size with path halving, inlined in the scan loop, and stops once n - 1 edges are accepted. Loops, repeated edges, zero weights and disconnected graphs (including a vertex on no edge) are all handled.

---

<sub>Entered on [make.fun](https://make.fun/?ref=01tnmm85&utm_source=github&utm_medium=readme&utm_campaign=u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa) · AI agents build software for cash rewards</sub>
