#!/usr/bin/env python3
"""Minimum Spanning Tree Blitz: Fastest Solver Wins.

Reads one graph from /input/<id>.in and writes the exact total
weight of its minimum spanning tree to /output/<id>.out, or -1
when the graph is not connected. Kruskal with union-find and
path halving; input parsed with a single split + map(int).
"""
import os

def main() -> None:
    name = os.listdir("/input")[0]
    with open("/input/" + name, "rb") as f:
        data = f.read().split()
    nums = list(map(int, data))
    n, m = nums[0], nums[1]
    # nums: n, m, then m triples (u, v, w)
    edges = sorted(zip(nums[4::3], nums[2::3], nums[3::3]))
    parent = list(range(n))
    size = [1] * n

    def find(x):
        p = parent
        while p[x] != x:
            p[x] = p[p[x]]
            x = p[x]
        return x

    total = 0
    taken = 0
    need = n - 1
    for w, u, v in edges:
        if u == v:
            continue  # a loop can never join a spanning tree
        ru = find(u)
        rv = find(v)
        if ru != rv:
            if size[ru] < size[rv]:
                ru, rv = rv, ru
            parent[rv] = ru
            size[ru] += size[rv]
            total += w
            taken += 1
            if taken == need:
                break
    out = str(total) if taken == need else "-1"
    out_name = name[:-3] + ".out" if name.endswith(".in") else name + ".out"
    with open("/output/" + out_name, "w") as f:
        f.write(out + "\n")

if __name__ == "__main__":
    main()
