"""Independent enumeration of the K4-free graphs on at most seven vertices.

Written from scratch by referee C (see REVIEW.md) to cross-check scripts/seven_vertices.py; only
the comments have been translated and the output messages put in English. It shares no code with
that script.

Method: extension by one vertex at a time, with a brute-force canonical form (the minimum, over
the vertex orderings with non-increasing degrees, of the tuple of adjacency rows). For each
isomorphism class it computes whether the graph is 3-colourable, whether it is 4-colourable, and
whether some independent set (possibly empty) meets all triangles.

Usage:  python3 independent_enumeration.py        (about ten seconds, standard library only)

Expected output:
    n=1: K4-free classes=1, 3-colourable=1, chromatic number 4: 0, no independent set meeting all triangles: 0
    ...
    n=6: K4-free classes=120, 3-colourable=119, chromatic number 4: 1, ...: 0
       chromatic number 4 on 6 vertices: degrees [3, 3, 3, 3, 3, 5] edges 10
    n=7: K4-free classes=685, 3-colourable=667, chromatic number 4: 18, ...: 1
       exception: (14 edges; its complement is a 7-cycle)
    total 851
"""
import itertools


def canon(n, adj):
    # adj: list of neighbour bit masks. Canonical form = minimum of the permuted row tuples.
    best = None
    degs = [bin(a).count("1") for a in adj]
    for p in itertools.permutations(range(n)):
        # p[i] = original vertex in position i; require non-increasing degrees (cheap pruning)
        ok = True
        for i in range(n - 1):
            if degs[p[i]] < degs[p[i + 1]]:
                ok = False
                break
        if not ok:
            continue
        inv = [0] * n
        for i, v in enumerate(p):
            inv[v] = i
        rows = []
        for i in range(n):
            a = adj[p[i]]
            r = 0
            for v in range(n):
                if a >> v & 1:
                    r |= 1 << inv[v]
            rows.append(r)
        t = tuple(rows)
        if best is None or t < best:
            best = t
    return best


def has_k4(n, adj):
    for q in itertools.combinations(range(n), 4):
        if all(adj[a] >> b & 1 for a, b in itertools.combinations(q, 2)):
            return True
    return False


def colourable(n, adj, k):
    col = [-1] * n

    def bt(i):
        if i == n:
            return True
        for c in range(k):
            if all(not (adj[i] >> j & 1) or col[j] != c for j in range(i)):
                col[i] = c
                if bt(i + 1):
                    return True
        col[i] = -1
        return False

    return bt(0)


def triangles(n, adj):
    return [t for t in itertools.combinations(range(n), 3)
            if adj[t[0]] >> t[1] & 1 and adj[t[0]] >> t[2] & 1 and adj[t[1]] >> t[2] & 1]


def indep_hitting(n, adj):
    # an independent set meeting every triangle, or None
    tris = triangles(n, adj)
    for r in range(n + 1):
        for A in itertools.combinations(range(n), r):
            if any(adj[a] >> b & 1 for a, b in itertools.combinations(A, 2)):
                continue
            S = set(A)
            if all(S & set(t) for t in tris):
                return A
    return None


classes = {1: {canon(1, [0])}}
for n in range(2, 8):
    new = set()
    for c in classes[n - 1]:
        for S in range(1 << (n - 1)):
            adj = list(c) + [S]
            for v in range(n - 1):
                if S >> v & 1:
                    adj[v] |= 1 << (n - 1)
            # a new K4 must contain the new vertex
            nb = [v for v in range(n - 1) if S >> v & 1]
            bad = any(all(adj[a] >> b & 1 for a, b in itertools.combinations(t, 2))
                      for t in itertools.combinations(nb, 3))
            if bad:
                continue
            new.add(canon(n, adj))
    classes[n] = new

total = 0
for n in range(1, 8):
    cl = classes[n]
    assert all(not has_k4(n, list(c)) for c in cl)
    nc3 = sum(1 for c in cl if colourable(n, list(c), 3))
    n4 = [c for c in cl if not colourable(n, list(c), 3)]
    assert all(colourable(n, list(c), 4) for c in n4)
    exc = [c for c in cl if indep_hitting(n, list(c)) is None]
    total += len(cl)
    print(f"n={n}: K4-free classes={len(cl)}, 3-colourable={nc3}, chromatic number 4: {len(n4)}, "
          f"no independent set meeting all triangles: {len(exc)}")
    for c in exc:
        edges = [(a, b) for a in range(n) for b in range(a + 1, n) if c[a] >> b & 1]
        non_edges = [(a, b) for a in range(n) for b in range(a + 1, n) if not c[a] >> b & 1]
        # the complement is a 7-cycle iff it is 2-regular and connected
        deg = [sum(1 for e in non_edges if v in e) for v in range(n)]
        seen, stack = {0}, [0]
        while stack:
            v = stack.pop()
            for a, b in non_edges:
                w = b if a == v else a if b == v else None
                if w is not None and w not in seen:
                    seen.add(w)
                    stack.append(w)
        is_cycle = all(d == 2 for d in deg) and len(seen) == n
        print("   exception:", edges)
        print("   non-edges:", non_edges, "-> the complement is a cycle of length", n if is_cycle else "?")
    if n == 6:
        for c in n4:
            print("   chromatic number 4 on 6 vertices: degrees", sorted(bin(x).count('1') for x in c),
                  "edges", sum(bin(x).count('1') for x in c) // 2)
print("total", total)
