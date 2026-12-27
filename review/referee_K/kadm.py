#!/usr/bin/env python3
"""(L1), (L2) of PROOF.md (admissible orders), referee K's own implementation."""
import sys


def orient(n, adj, order):
    pos = {v: i for i, v in enumerate(order)}
    out = [set(z for z in adj[v] if pos[z] > pos[v]) for v in range(n)]
    return pos, out


def descendants(n, out, order):
    desc = [set() for _ in range(n)]
    for v in reversed(order):
        for z in out[v]:
            desc[v].add(z); desc[v] |= desc[z]
    return desc


def L1_ok(n, out, order):
    desc = descendants(n, out, order)
    for x in range(n):
        for y in out[x]:
            for z in out[x]:
                if z != y and y in desc[z]:
                    return False
    return True


def L2_ok(n, out, pos):
    for u in range(n):
        O = sorted(out[u])
        for i in range(len(O)):
            for j in range(i + 1, len(O)):
                a, b = O[i], O[j]
                for z in out[a] & out[b]:
                    if z == u: continue
                    for c in O:
                        if c in (a, b, z): continue
                        if pos[a] < pos[c] and pos[b] < pos[c] and pos[c] < pos[z]:
                            return False
    return True


def admissible_order_ok(n, adj, order):
    if sorted(order) != list(range(n)):
        return False
    pos, out = orient(n, adj, order)
    return L1_ok(n, out, order) and L2_ok(n, out, pos)


def hasse_notd(n, out):
    """para una orientacion dada (out = conjuntos), aciclica?, Hasse?, sin triple diamante?"""
    # orden topologico
    indeg = [0] * n
    for v in range(n):
        for z in out[v]: indeg[z] += 1
    st = [v for v in range(n) if indeg[v] == 0]; order = []
    while st:
        v = st.pop(); order.append(v)
        for z in out[v]:
            indeg[z] -= 1
            if indeg[z] == 0: st.append(z)
    if len(order) < n: return False, "cycle"
    if not L1_ok(n, out, order): return False, "shortcut"
    for u in range(n):
        for z in range(n):
            if sum(1 for w in out[u] if z in out[w]) >= 3: return False, "tripledpiamond"
    return True, order
