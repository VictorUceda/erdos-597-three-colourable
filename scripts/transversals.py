#!/usr/bin/env python3
"""Independent sets meeting all triangles (PROOF.md, Section 11).

For every graph read from standard input (graph6, e.g. the output of `geng -k n`, the K4-free graphs
on n vertices) decide whether it has an independent set A, possibly empty, that meets every
triangle.  If it has one, G - A is triangle-free, and Theorem B together with Section 9 gives
omega_1^2 -> (omega_1*omega, G)^2 as soon as G - A has a schedule (always the case when G - A has
at most 10 vertices).

  geng -k 8 | python3 transversals.py          # totals, and the list of graphs without such a set
  geng -k 8 | python3 transversals.py minimal  # in addition: which of them are edge-minimal

The script also counts the 3-colourable graphs (a colour class is such a set A).

By Lemma 7.3 of PROOF.md the relation for a graph follows from the relation for its blocks
(maximal 2-connected subgraphs and bridges).  So for every graph without such a set A the script
also reports whether each of its blocks has one ("all blocks have one"); the graphs for which the
relation is not decided by the note are those that have a block without such a set.
"""
import sys

from schedules import read_graph6


def triangles(n, adj):
    result = []
    for a in range(n):
        for b in range(a + 1, n):
            if (adj[a] >> b) & 1:
                common = adj[a] & adj[b]
                for c in range(b + 1, n):
                    if (common >> c) & 1:
                        result.append((1 << a) | (1 << b) | (1 << c))
    return result


def independent_transversal(n, adj, tris):
    """Return a bit mask A (independent, meeting every triangle) or None."""
    def rec(chosen, forbidden, i):
        while i < len(tris) and tris[i] & chosen:
            i += 1
        if i == len(tris):
            return chosen
        candidates = tris[i] & ~forbidden
        while candidates:
            v = (candidates & -candidates).bit_length() - 1
            candidates &= candidates - 1
            found = rec(chosen | (1 << v), forbidden | adj[v], i + 1)
            if found is not None:
                return found
            forbidden |= 1 << v
        return None
    return rec(0, 0, 0)


def three_colourable(n, adj):
    colour = [0] * n

    def rec(v):
        if v == n:
            return True
        used = 0
        for u in range(v):
            if (adj[v] >> u) & 1:
                used |= colour[u]
        for c in (1, 2, 4):
            if not used & c:
                colour[v] = c
                if rec(v + 1):
                    return True
        colour[v] = 0
        return False
    return rec(0)


def has_transversal(n, adj):
    return independent_transversal(n, adj, triangles(n, adj)) is not None


def blocks(n, adj):
    """The blocks of the graph (vertex sets as bit masks), by the usual depth-first search."""
    number = [0] * n
    low = [0] * n
    counter = [0]
    stack = []
    result = []

    def visit(v, parent):
        counter[0] += 1
        number[v] = low[v] = counter[0]
        for w in range(n):
            if not (adj[v] >> w) & 1:
                continue
            if number[w] == 0:
                stack.append((v, w))
                visit(w, v)
                low[v] = min(low[v], low[w])
                if low[w] >= number[v]:
                    mask = 0
                    while True:
                        a, b = stack.pop()
                        mask |= (1 << a) | (1 << b)
                        if (a, b) == (v, w):
                            break
                    result.append(mask)
            elif w != parent and number[w] < number[v]:
                stack.append((v, w))
                low[v] = min(low[v], number[w])

    for v in range(n):
        if number[v] == 0:
            visit(v, -1)
    return result


def connected(mask, adj):
    if mask == 0:
        return True
    seen = mask & -mask
    frontier = seen
    while frontier:
        v = frontier.bit_length() - 1
        frontier &= ~(1 << v)
        new = adj[v] & mask & ~seen
        seen |= new
        frontier |= new
    return seen == mask


def check_blocks(n, adj, bl):
    """Sanity check of the block decomposition, independent of the search that produced it."""
    covered = [0] * n
    for b in bl:
        vs = [v for v in range(n) if (b >> v) & 1]
        assert len(vs) >= 2 and connected(b, adj)
        if len(vs) >= 3:
            assert all(connected(b & ~(1 << v), adj) for v in vs), "a block has a cut vertex"
        for v in vs:
            covered[v] |= adj[v] & b
    assert covered == list(adj), "the blocks do not cover the edges exactly"
    for i in range(len(bl)):
        for j in range(i + 1, len(bl)):
            assert bin(bl[i] & bl[j]).count("1") <= 1, "two blocks share two vertices"


def all_blocks_have_transversal(n, adj):
    bl = blocks(n, adj)
    check_blocks(n, adj, bl)
    for b in bl:
        sub = [adj[v] & b if (b >> v) & 1 else 0 for v in range(n)]
        if not has_transversal(n, sub):
            return False
    return True


def edge_minimal(n, adj):
    """True if deleting any edge produces a graph that has an independent set meeting all triangles."""
    for i in range(n):
        for j in range(i + 1, n):
            if (adj[i] >> j) & 1:
                smaller = list(adj)
                smaller[i] &= ~(1 << j)
                smaller[j] &= ~(1 << i)
                if not has_transversal(n, smaller):
                    return False
    return True


def main(argv):
    want_minimal = len(argv) > 1 and argv[1] == "minimal"
    total = colourable = with_set = 0
    without = []
    for line in sys.stdin:
        g = line.strip()
        if not g:
            continue
        n, adj = read_graph6(g)
        total += 1
        tris = triangles(n, adj)
        a = independent_transversal(n, adj, tris)
        if a is None:
            without.append(g)
        else:
            assert all(not (adj[v] & a) for v in range(n) if (a >> v) & 1), "A is not independent"
            assert all(t & a for t in tris), "A misses a triangle"
            with_set += 1
        if three_colourable(n, adj):
            colourable += 1
            assert a is not None
    reducible = 0
    lines = []
    for g in without:
        n, adj = read_graph6(g)
        tags = []
        if all_blocks_have_transversal(n, adj):
            reducible += 1
            tags.append("all blocks have one")
        if want_minimal:
            if edge_minimal(n, adj):
                tags.append("edge-minimal")
            isolated = sum(1 for v in range(n) if adj[v] == 0)
            if isolated:
                tags.append("isolated vertices: %d" % isolated)
        lines.append("without: %s%s" % (g, "   (" + "; ".join(tags) + ")" if tags else ""))
    print("graphs: %d   3-colourable: %d   with an independent set meeting all triangles: %d   without: %d"
          "   (of these, all blocks have one: %d; some block has none: %d)"
          % (total, colourable, with_set, len(without), reducible, len(without) - reducible))
    for line in lines:
        print(line)


if __name__ == "__main__":
    main(sys.argv)
