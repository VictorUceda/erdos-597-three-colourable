#!/usr/bin/env python3
"""K4-free graphs on at most seven vertices and the criterion of Theorem B.

Criterion (PROOF.md, Theorem B, Fact 7.1 and the proof of Corollary E): the relation
w1^2 -> (w1*w, G)^2  holds in ZFC if G has at most seven vertices and an independent set A,
possibly empty, that meets every triangle of G.  (Then G - A is triangle-free; if A is empty and
G has seven vertices, the proof moves one vertex into A, so that G - A has at most six vertices.)

For every n <= 7 this script enumerates all labelled graphs on n vertices (numpy bit tricks),
keeps the K4-free ones, and reports

  * the number of isomorphism classes (expected 1, 2, 4, 10, 29, 120, 685 for n = 1..7);
  * how many classes have chromatic number at most 3 (covered by Theorem A) and exactly 4
    (the graphs that are not 3-colourable are checked to be 4-colourable);
  * for n = 6, the graphs of chromatic number 4, with a check that there is exactly one and that
    it is the wheel W5 (a vertex joined to all vertices of a 5-cycle);
  * the classes that have NO independent set meeting all triangles (the criterion fails).

Expected result: no exception for n <= 6, exactly one for n = 7, the complement of the 7-cycle.

Usage:  python3 seven_vertices.py [n_max]        (default 7; needs numpy; a few seconds)
"""
import itertools
import sys

import numpy as np


def analyse(n):
    pairs = list(itertools.combinations(range(n), 2))
    idx = {p: i for i, p in enumerate(pairs)}
    m = len(pairs)
    masks = np.arange(1 << m, dtype=np.uint32)

    def emask(vs):
        r = 0
        for a, b in itertools.combinations(sorted(vs), 2):
            r |= 1 << idx[(a, b)]
        return np.uint32(r)

    # K4-free labelled graphs
    k4free = np.ones(1 << m, dtype=bool)
    for q in itertools.combinations(range(n), 4):
        em = emask(q)
        k4free &= (masks & em) != em

    # graphs having an independent set A that meets every triangle
    has_tri = {}
    for t in itertools.combinations(range(n), 3):
        em = emask(t)
        has_tri[t] = (masks & em) == em
    covered = np.zeros(1 << m, dtype=bool)
    for r in range(0, n + 1):
        for A in itertools.combinations(range(n), r):
            ok = (masks & emask(A)) == 0 if r >= 2 else np.ones(1 << m, dtype=bool)
            rest = [v for v in range(n) if v not in A]
            for t in itertools.combinations(rest, 3):
                ok &= ~has_tri[t]
            covered |= ok

    # properly 3-colourable labelled graphs
    col3 = np.zeros(1 << m, dtype=bool)
    for c in itertools.product(range(3), repeat=n):
        if n and c[0] != 0:
            continue  # colour classes may be permuted
        mono = 0
        for (a, b), i in idx.items():
            if c[a] == c[b]:
                mono |= 1 << i
        col3 |= (masks & np.uint32(mono)) == 0

    # isomorphism classes of K4-free graphs: orbits of S_n on edge masks
    rows = [[idx[tuple(sorted((p[a], p[b])))] for a, b in pairs] for p in itertools.permutations(range(n))]
    perm_table = np.array(rows, dtype=np.int64).reshape(len(rows), m)
    seen = np.zeros(1 << m, dtype=bool)
    classes = []
    for g in np.nonzero(k4free)[0]:
        if seen[g]:
            continue
        bits = [i for i in range(m) if (int(g) >> i) & 1]
        if bits:
            orbit = np.unique((np.int64(1) << perm_table[:, bits]).sum(axis=1))
        else:
            orbit = np.array([0], dtype=np.int64)
        seen[orbit] = True
        classes.append((int(g), len(orbit)))

    n_classes = len(classes)
    n_col3 = sum(1 for g, _ in classes if col3[g])
    for g, _ in classes:
        if not col3[g]:  # then the chromatic number is exactly 4
            edges = [pairs[i] for i in range(m) if (g >> i) & 1]
            assert any(all(c[a] != c[b] for a, b in edges)
                       for c in itertools.product(range(4), repeat=n)), "not 4-colourable"
    wheel_note = None
    if n == 6:
        # the only K4-free graph of chromatic number 4 on six vertices is the wheel W5
        wheel = sum(1 << idx[e] for e in [(0, 1), (0, 2), (0, 3), (0, 4), (0, 5),
                                           (1, 2), (2, 3), (3, 4), (4, 5), (1, 5)])
        wheel_bits = [i for i in range(m) if (wheel >> i) & 1]
        wheel_orbit = set(int(x) for x in (np.int64(1) << perm_table[:, wheel_bits]).sum(axis=1))
        four = [g for g, _ in classes if not col3[g]]
        assert len(four) == 1 and four[0] in wheel_orbit, "expected exactly the wheel W5"
        wheel_note = (f"    the graph of chromatic number 4 is the wheel W5; "
                      f"edges: {[pairs[i] for i in range(m) if (four[0] >> i) & 1]}")
    exceptions = [(g, size) for g, size in classes if not covered[g]]
    not_col3_not_covered = [g for g, _ in classes if not col3[g] and not covered[g]]
    print(f"n = {n}: K4-free graphs up to isomorphism: {n_classes}; "
          f"3-colourable: {n_col3}; chromatic number 4: {n_classes - n_col3}; "
          f"without independent set meeting all triangles: {len(exceptions)}")
    assert set(g for g, _ in exceptions) == set(not_col3_not_covered), "a 3-colourable graph is always covered"
    if wheel_note:
        print(wheel_note)
    for g, size in exceptions:
        edges = [pairs[i] for i in range(m) if (g >> i) & 1]
        deg = [0] * n
        for a, b in edges:
            deg[a] += 1
            deg[b] += 1
        non_edges = [p for p in pairs if p not in edges]
        print(f"    exception: {len(edges)} edges, degrees {sorted(deg)}, "
              f"{size} labelled copies (automorphism group of order {len(perm_table) // size})")
        print(f"      edges:     {edges}")
        print(f"      non-edges: {non_edges}")
        # is it the complement of a cycle?  (non-edges: 2-regular and connected)
        nb = {v: [w for e in non_edges for w in e if v in e and w != v] for v in range(n)}
        reach, stack = {0}, [0]
        while stack:
            for w in nb[stack.pop()]:
                if w not in reach:
                    reach.add(w)
                    stack.append(w)
        is_cycle_complement = all(len(nb[v]) == 2 for v in range(n)) and len(reach) == n
        if is_cycle_complement:
            print(f"      the non-edges form a cycle of length {n}: the graph is the complement of C{n}")
        if n == 7:
            assert is_cycle_complement, "the exception on seven vertices should be the complement of C7"
    return n_classes, n_classes - n_col3, len(exceptions)


if __name__ == "__main__":
    n_max = int(sys.argv[1]) if len(sys.argv) > 1 else 7
    expected = {1: 1, 2: 2, 3: 4, 4: 10, 5: 29, 6: 120, 7: 685}
    total = 0
    for n in range(1, n_max + 1):
        count, four, exc = analyse(n)
        assert count == expected.get(n, count), (n, count)
        assert exc == (1 if n == 7 else 0) or n > 7, (n, exc)
        total += count
    print(f"total number of K4-free graphs on at most {n_max} vertices: {total}")
