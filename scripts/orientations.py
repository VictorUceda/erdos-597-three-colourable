#!/usr/bin/env python3
"""Hasse orientations and triple diamonds (PROOF.md, Section 10).

An acyclic orientation of a finite graph is a *Hasse orientation* if no arc x -> y is accompanied
by another directed path from x to y (then the graph is the cover graph of the transitive closure).
A *triple diamond* is a pair of vertices u, z with three directed paths u -> w -> z of length 2.

Corollary 10.2 of PROOF.md: under CH every omega-forced graph has a Hasse orientation without
triple diamond.  This script decides, for small graphs, whether such an orientation exists.

  python3 orientations.py examples     # Groetzsch, Andrasfai(4), Wagner, Petersen, C5, the
                                       # Mycielskian of C7, ...: counts
  python3 orientations.py brute        # the same two counts for Groetzsch and Andrasfai(4) by brute
                                       # force over all 2^m orientations (independent code; minutes)
  geng -t 11 | python3 orientations.py classify
                                       # per graph: "good" (has a Hasse orientation without triple
                                       # diamond), "cover" (has a Hasse orientation, but each one has
                                       # a triple diamond) or "noncover" (no Hasse orientation)
  python3 orientations.py verify < certificates
                                       # re-check the output of the C program orientc.c: on every
                                       # line "<graph6> good <word>" the word must describe a Hasse
                                       # orientation without triple diamond of the graph (k-th symbol:
                                       # direction of the k-th edge ij, i < j, in lexicographic order;
                                       # '>' is i -> j); lines "<graph6> bad" are only counted
  python3 orientations.py linked < graphs.g6
                                       # per graph: the number of Hasse orientations without triple
                                       # diamond, and the number of those in which some vertex has
                                       # three out-neighbours any two of which have a common
                                       # descendant (PROOF.md, Proposition 9.11: such an orientation
                                       # is not induced by a schedule with sinks)
  python3 orientations.py minimal < graphs.g6
                                       # per graph: "good", or, for a graph without a Hasse orientation
                                       # without triple diamond, "minimal" (every proper subgraph has
                                       # one) or "not minimal" with an edge whose deletion leaves a
                                       # graph without one; text after the graph6 code is copied

Graphs are read in graph6 format; adj[v] is the neighbourhood of v as a bit mask.
"""
import sys

from schedules import andrasfai, cycle, from_edges, groetzsch, petersen, read_graph6, wagner


def mycielskian(n, edges):
    """The Mycielskian of a graph on 0..n-1: copies n+i of the vertices i, joined to the neighbours
    of i, and a vertex 2n joined to all copies."""
    new = list(edges)
    for a, b in edges:
        new += [(n + a, b), (n + b, a)]
    new += [(2 * n, n + i) for i in range(n)]
    return 2 * n + 1, new


def reach(out, n):
    """reach[v] = set of vertices reachable from v by a directed path of length >= 1 (bit mask)."""
    r = list(out)
    changed = True
    while changed:
        changed = False
        for v in range(n):
            new = r[v]
            m = r[v]
            while m:
                w = (m & -m).bit_length() - 1
                m &= m - 1
                new |= r[w]
            if new != r[v]:
                r[v] = new
                changed = True
    return r


def acyclic_without_shortcut(out, n):
    r = reach(out, n)
    for v in range(n):
        if (r[v] >> v) & 1:
            return False                      # directed cycle
        m = out[v]
        while m:
            z = (m & -m).bit_length() - 1
            m &= m - 1
            if r[z] & out[v]:
                return False                  # v -> z ~> y and v -> y
    return True


def has_triple_diamond(out, n):
    inn = [0] * n
    for v in range(n):
        for w in range(n):
            if (out[v] >> w) & 1:
                inn[w] |= 1 << v
    for u in range(n):
        for z in range(n):
            if u != z and bin(out[u] & inn[z]).count("1") >= 3:
                return True
    return False


def hasse_orientations(n, adj, stop_at_first_good=False):
    """Backtracking over the edges.  Returns (number of Hasse orientations, number of those without
    triple diamond); with stop_at_first_good=True it stops at the first orientation of the second kind."""
    edges = [(i, j) for i in range(n) for j in range(i + 1, n) if (adj[i] >> j) & 1]
    out = [0] * n
    count = [0, 0]

    def rec(k):
        if k == len(edges):
            count[0] += 1
            if not has_triple_diamond(out, n):
                count[1] += 1
                return stop_at_first_good
            return False
        i, j = edges[k]
        for a, b in ((i, j), (j, i)):
            out[a] |= 1 << b
            if acyclic_without_shortcut(out, n) and rec(k + 1):
                return True
            out[a] &= ~(1 << b)
        return False

    rec(0)
    return count[0], count[1]


def good_orientations(n, adj):
    """Generate all Hasse orientations without triple diamond, as lists out[v] of bit masks."""
    edges = [(i, j) for i in range(n) for j in range(i + 1, n) if (adj[i] >> j) & 1]
    out = [0] * n

    def rec(k):
        if k == len(edges):
            yield list(out)
            return
        i, j = edges[k]
        for a, b in ((i, j), (j, i)):
            out[a] |= 1 << b
            if acyclic_without_shortcut(out, n) and not has_triple_diamond(out, n):
                yield from rec(k + 1)
            out[a] &= ~(1 << b)

    yield from rec(0)


def has_linked_triple(out, n):
    """Is there a vertex with three out-neighbours any two of which have a common descendant?"""
    r = reach(out, n)
    for u in range(n):
        ws = [w for w in range(n) if (out[u] >> w) & 1]
        for a in range(len(ws)):
            for b in range(a + 1, len(ws)):
                if not r[ws[a]] & r[ws[b]]:
                    continue
                for c in range(b + 1, len(ws)):
                    if r[ws[a]] & r[ws[c]] and r[ws[b]] & r[ws[c]]:
                        return True
    return False


def good(n, adj):
    """Does the graph have a Hasse orientation without triple diamond?"""
    return hasse_orientations(n, adj, stop_at_first_good=True)[1] > 0


def deletable_edge(n, adj):
    """For a graph that is not good: an edge ab such that the graph minus ab is not good either, or
    None if there is none.  A graph that is not good is a *minimal obstruction* (all its proper
    subgraphs are good) if and only if it has no isolated vertex and no such edge: a proper subgraph
    of a graph without isolated vertices is contained in the graph minus some edge, and subgraphs of
    good graphs are good."""
    for a in range(n):
        for b in range(a + 1, n):
            if (adj[a] >> b) & 1:
                rest = list(adj)
                rest[a] &= ~(1 << b)
                rest[b] &= ~(1 << a)
                if not good(n, rest):
                    return a, b
    return None


def brute_force(n, adj):
    """All 2^m orientations, with a naive test.  Independent of hasse_orientations()."""
    edges = [(i, j) for i in range(n) for j in range(i + 1, n) if (adj[i] >> j) & 1]
    m = len(edges)
    hasse = good = 0
    for mask in range(1 << m):
        succ = [[] for _ in range(n)]
        for k, (i, j) in enumerate(edges):
            if (mask >> k) & 1:
                succ[i].append(j)
            else:
                succ[j].append(i)
        # number of directed paths of length >= 1 between any two vertices, by depth-first search
        ok = True
        for x in range(n):
            # paths[y] = number of directed walks from x to y, capped at 2; a cycle through x shows as a walk x -> x
            cnt = [0] * n
            stack = [(x, 0)]
            steps = 0
            while stack and ok:
                v, d = stack.pop()
                for w in succ[v]:
                    cnt[w] += 1
                    steps += 1
                    if w == x or d > n:
                        ok = False            # directed cycle
                        break
                    stack.append((w, d + 1))
            if not ok:
                break
            if any(cnt[y] >= 2 for y in succ[x]):
                ok = False                    # an out-neighbour of x is reached by two different directed paths
                break
        if not ok:
            continue
        hasse += 1
        triple = False
        for u in range(n):
            mids = {}
            for w in succ[u]:
                for z in succ[w]:
                    mids[z] = mids.get(z, 0) + 1
            if any(c >= 3 for c in mids.values()):
                triple = True
                break
        good += not triple
    return hasse, good


def main(argv):
    mode = argv[1] if len(argv) > 1 else "examples"
    if mode == "examples":
        print("%-28s %8s %8s %22s" % ("graph", "vertices", "edges", "Hasse orientations / without triple diamond"))
        for name, (n, edges) in (("C5", cycle(5)), ("C4", cycle(4)),
                                 ("Wagner", wagner()), ("Petersen", petersen()),
                                 ("Groetzsch", groetzsch()), ("Andrasfai(4) = C11(1,4)", andrasfai(4)),
                                 ("Mycielskian of C5", mycielskian(*cycle(5))),
                                 ("Mycielskian of C7", mycielskian(*cycle(7)))):
            adj = from_edges(n, edges)
            h, t = hasse_orientations(n, adj)
            print("%-28s %8d %8d %12d / %d" % (name, n, len(edges), h, t))
    elif mode == "brute":
        for name, (n, edges) in (("Groetzsch", groetzsch()), ("Andrasfai(4) = C11(1,4)", andrasfai(4))):
            adj = from_edges(n, edges)
            h, t = brute_force(n, adj)
            print("%-28s Hasse orientations: %d, without triple diamond: %d" % (name, h, t))
    elif mode == "classify":
        counts = {"good": 0, "cover": 0, "noncover": 0}
        for line in sys.stdin:
            g = line.strip()
            if not g:
                continue
            n, adj = read_graph6(g)
            h, t = hasse_orientations(n, adj, stop_at_first_good=True)
            kind = "good" if t else ("cover" if h else "noncover")
            counts[kind] += 1
            print(g, kind)
        print("# " + "  ".join("%s: %d" % kv for kv in counts.items()), file=sys.stderr)
    elif mode == "verify":
        total = valid = bad = 0
        for line in sys.stdin:
            words = line.split()
            if not words or words[0].startswith("#"):
                continue
            total += 1
            if words[1] == "bad":
                bad += 1
                continue
            n, adj = read_graph6(words[0])
            edges = [(i, j) for i in range(n) for j in range(i + 1, n) if (adj[i] >> j) & 1]
            word = words[2] if len(words) > 2 else ""
            if words[1] != "good" or len(word) != len(edges) or set(word) - set("<>"):
                print("INVALID", line.strip())
                continue
            out = [0] * n
            for (i, j), c in zip(edges, word):
                if c == ">":
                    out[i] |= 1 << j
                else:
                    out[j] |= 1 << i
            if acyclic_without_shortcut(out, n) and not has_triple_diamond(out, n):
                valid += 1
            else:
                print("INVALID", line.strip())
        print("lines: %d   valid orientations: %d   lines marked bad: %d   invalid: %d"
              % (total, valid, bad, total - valid - bad))
    elif mode == "linked":
        graphs = always = 0
        for line in sys.stdin:
            words = line.split()
            if not words or words[0].startswith("#"):
                continue
            n, adj = read_graph6(words[0])
            total = linked = 0
            for out in good_orientations(n, adj):
                total += 1
                linked += has_linked_triple(out, n)
            graphs += 1
            always += total > 0 and linked == total
            print(words[0], total, linked, flush=True)
        print("# graphs: %d   with such orientations, all of which have a linked triple: %d"
              % (graphs, always), file=sys.stderr)
    elif mode == "minimal":
        counts = {"good": 0, "minimal": 0, "not minimal": 0}
        for line in sys.stdin:
            words = line.split()
            if not words or words[0].startswith("#"):
                continue
            n, adj = read_graph6(words[0])
            note = (" " + " ".join(words[1:])) if len(words) > 1 else ""
            if good(n, adj):
                counts["good"] += 1
                print(words[0] + note, "good", flush=True)
                continue
            isolated = [v for v in range(n) if adj[v] == 0]
            edge = None if isolated else deletable_edge(n, adj)
            if isolated:
                counts["not minimal"] += 1
                print(words[0] + note, "not minimal (isolated vertex %d)" % isolated[0], flush=True)
            elif edge is not None:
                counts["not minimal"] += 1
                print(words[0] + note, "not minimal (edge %d-%d)" % edge, flush=True)
            else:
                counts["minimal"] += 1
                print(words[0] + note, "minimal", flush=True)
        print("# " + "  ".join("%s: %d" % kv for kv in counts.items()), file=sys.stderr)
    else:
        print(__doc__)


if __name__ == "__main__":
    main(sys.argv)
