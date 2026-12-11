"""Minimum spanning tree, exact total weight.

Reads one undirected weighted graph and writes the total weight of its
minimum spanning tree, or -1 when the graph is not connected. The grader
mounts the case at /input/<id>.in and collects /output/<id>.out; when
those paths are absent (local runs) it falls back to stdin/stdout.

Method: Kruskal's algorithm, with two speed paths chosen from the input.
Weights are exact Python integers throughout (they reach 2**62 - 1 and
the answer can pass 2**63, so no float is ever used).

* Small weights (every weight <= 1024, e.g. the many-equal-weights
  graphs): edges are bucketed by weight, which orders them in linear
  time instead of paying a comparison sort.
* Otherwise: each edge is packed into one integer, weight in the high
  bits and the two endpoints below it, and the packed list is sorted.
  Sorting bare integers is far cheaper than sorting tuples, and the
  packed order is exactly weight order.

Union-find uses union by size with path halving, inlined in the scan
loop (no per-edge function calls), and stops as soon as n - 1 edges
have been accepted. Loops never join anything; repeated edges are
handled by the scan order; a graph that never reaches n - 1 accepted
edges (including a vertex on no edge, or m == 0 with n > 1) is
disconnected and answers -1. One vertex is connected with answer 0.
"""

import os
import sys


def _kruskal_packed(nums, n):
    ws = nums[4::3]
    us = nums[2::3]
    vs = nums[3::3]
    packed = [(w << 32) | (u << 16) | v for w, u, v in zip(ws, us, vs)]
    packed.sort()
    par = list(range(n))
    size = [1] * n
    total = 0
    taken = 0
    need = n - 1
    for p in packed:
        w = p >> 32
        u = (p >> 16) & 0xFFFF
        v = p & 0xFFFF
        while par[u] != u:
            par[u] = par[par[u]]
            u = par[u]
        while par[v] != v:
            par[v] = par[par[v]]
            v = par[v]
        if u != v:
            if size[u] < size[v]:
                u, v = v, u
            par[v] = u
            size[u] += size[v]
            total += w
            taken += 1
            if taken == need:
                break
    return total if taken == need else -1


def _kruskal_buckets(nums, n, wmax):
    us = nums[2::3]
    vs = nums[3::3]
    ws = nums[4::3]
    buckets = [[] for _ in range(wmax + 1)]
    for u, v, w in zip(us, vs, ws):
        buckets[w].append((u, v))
    par = list(range(n))
    size = [1] * n
    total = 0
    taken = 0
    need = n - 1
    for w, group in enumerate(buckets):
        for u, v in group:
            while par[u] != u:
                par[u] = par[par[u]]
                u = par[u]
            while par[v] != v:
                par[v] = par[par[v]]
                v = par[v]
            if u != v:
                if size[u] < size[v]:
                    u, v = v, u
                par[v] = u
                size[u] += size[v]
                total += w
                taken += 1
                if taken == need:
                    return total
    return total if taken == need else -1


def solve(data):
    nums = list(map(int, data.split()))
    n = nums[0]
    if n == 1:
        return 0
    if len(nums) < 2 or nums[1] == 0:
        return -1
    wmax = max(nums[4::3])
    if wmax <= 1024:
        return _kruskal_buckets(nums, n, wmax)
    return _kruskal_packed(nums, n)


def main():
    in_path = None
    out_path = None
    try:
        names = os.listdir("/input")
    except OSError:
        names = []
    ins = [x for x in names if x.endswith(".in")]
    if ins:
        in_path = "/input/" + ins[0]
        out_path = "/output/" + ins[0][:-3] + ".out"
    elif names:
        in_path = "/input/" + names[0]
        out_path = "/output/" + names[0] + ".out"
    if in_path is not None:
        with open(in_path, "rb") as f:
            data = f.read()
    else:
        data = sys.stdin.buffer.read()
    answer = str(solve(data)) + "\n"
    if out_path is not None:
        os.makedirs("/output", exist_ok=True)
        with open(out_path, "w") as f:
            f.write(answer)
    else:
        sys.stdout.write(answer)


if __name__ == "__main__":
    main()
