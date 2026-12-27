#!/usr/bin/env python3
"""One-vertex extensions of triangle-free graphs (PROOF.md, Fact 10.7).

For every graph G of the input (graph6, triangle-free) and every independent set S of G with at
least two elements, print the graph obtained from G by adding a new vertex whose neighbourhood is
S.  The new graph is triangle-free again.  The output contains isomorphic copies; remove them with
`labelg -q | LC_ALL=C sort -u` (nauty).

  python3 extend.py < graphs.g6 > extensions.g6
"""
import sys


def decode(g):
    b = [ord(c) - 63 for c in g]
    n = b[0]
    bits = []
    for x in b[1:]:
        bits += [(x >> i) & 1 for i in range(5, -1, -1)]
    adj = [0] * n
    k = 0
    for j in range(1, n):
        for i in range(j):
            if bits[k]:
                adj[i] |= 1 << j
                adj[j] |= 1 << i
            k += 1
    return n, adj


def encode(n, adj):
    bits = []
    for j in range(1, n):
        for i in range(j):
            bits.append((adj[i] >> j) & 1)
    while len(bits) % 6:
        bits.append(0)
    s = chr(n + 63)
    for i in range(0, len(bits), 6):
        v = 0
        for b in bits[i:i + 6]:
            v = v * 2 + b
        s += chr(v + 63)
    return s


def main():
    out = sys.stdout
    for line in sys.stdin:
        g = line.split()[0] if line.strip() else ""
        if not g or g.startswith("#"):
            continue
        n, adj = decode(g)
        # the independent sets of G, by backtracking:
        # (next vertex, the set, the vertices adjacent to an element of the set)
        stack = [(0, 0, 0)]
        while stack:
            i, S, forbidden = stack.pop()
            if i == n:
                if bin(S).count("1") >= 2:
                    a = adj + [S]
                    for u in range(n):
                        if (S >> u) & 1:
                            a[u] |= 1 << n
                    out.write(encode(n + 1, a) + "\n")
                continue
            stack.append((i + 1, S, forbidden))
            if not (forbidden >> i) & 1:
                stack.append((i + 1, S | (1 << i), forbidden | adj[i]))


if __name__ == "__main__":
    main()
