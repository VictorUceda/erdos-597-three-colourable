#!/usr/bin/env python3
"""Schedules with sinks (PROOF.md, Section 9, Theorem 9.7): search and independent check.

A *schedule with sinks* for a finite graph H is a sequence in which every vertex v occurs twice,
first as "create v" and later as "pick v", such that (S1) holds and, at the creation of every
vertex y, (S2) or (S3) holds:

  (S1) for every edge uv: if u is created before v, then v is picked before u;
  (S2) every neighbour u of y created earlier has, at that moment, at most one neighbour w that
       was created after u and is not yet picked ("open upper neighbour"); and if there is such a
       w, then no neighbour of w created after w is unpicked at that moment, and w is picked
       before y;
  (S3) all neighbours of y have been created, and y is picked immediately after its creation;
       every neighbour u of y has at that moment at most one open upper neighbour w_u; if w_u
       exists, it has no open upper neighbour at that moment and is not adjacent to y; and
       w_u != w_u' for distinct neighbours u, u' of y.

(S1) and (S2) are the conditions of scripts/schedules.py; a schedule is a schedule with sinks in
which (S2) holds at every creation.  Theorem 9.7 of PROOF.md: a graph with a schedule with sinks
is omega-forced.

This file contains two pieces of code that do not share any logic:

  find(n, adj)          -- a memoised depth-first search;
  check(n, adj, events) -- a direct transcription of (S1), (S2), (S3), used to verify every
                           sequence that is printed or read.

Usage (graphs are read in graph6 format, one per line):

  python3 sinks.py search < graphs.g6   # one line per graph: "<graph6> <word>" or "<graph6> NONE";
                                        # in the word every vertex (a digit in base 36) occurs
                                        # twice, first for its creation, then for its pick
  python3 sinks.py check < certificates # re-verify such lines; the creations at which (S2) fails
                                        # and (S3) holds are reported as sinks
  python3 sinks.py examples             # the two sequences written out in PROOF.md (Fact 9.9), the
                                        # same two graphs in the labelling of data/, and some graphs
  python3 sinks.py selftest             # compare the search with brute force on all graphs with <= 5 vertices

Vertices are numbered 0, ..., n-1 in the order of the graph6 string; adj[v] is the neighbourhood
of v as a bit mask.
"""
import sys
from functools import lru_cache

from schedules import (DIGITS, andrasfai, cycle, from_compact, from_edges, groetzsch, petersen,
                       read_graph6, to_compact, wagner)

# The two graphs of Fact 9.9 of PROOF.md, with the sequences printed there.
H1_EDGES = [(i, (i + d) % 12) for i in range(12) for d in (2, 3)]      # the circulant graph C12(2,3)
H1_TEXT = "c0 c1 c6 c3 c2 c7 c8 c5 p5 p3 c4 p4 c10 p10 c9 c11 p11 p1 p2 p8 p9 p0 p6 p7"
H2_EDGES = [(0, 4), (0, 7), (0, 9), (0, 10), (1, 5), (1, 7), (1, 8), (1, 10), (2, 6), (2, 7), (2, 8),
            (2, 9), (3, 8), (3, 9), (3, 10), (3, 11), (4, 8), (4, 11), (5, 9), (5, 11), (6, 10),
            (6, 11), (7, 11)]
H2_TEXT = "c0 c1 c2 c3 c4 c5 c6 c8 p8 c9 p9 c10 p10 c7 c11 p11 p3 p4 p5 p6 p7 p0 p1 p2"

# The same two graphs as they appear in data/no_schedule_12.txt (graph6), with sequences in that
# labelling.  H2 is labelled there as in PROOF.md; H1 is not: the vertex i of the circulant graph is
# the vertex H1_TO_DATA[i] of the graph6 string.
C12_23 = "K?`FE`wl?{Dg"
SECOND = "K?`@F@wlEcBw"
WORD_C12_23 = "0123645aa688997bb2457013"
WORD_SECOND = "01234568899aa7bb34567012"
H1_TO_DATA = (0, 2, 4, 6, 8, 10, 1, 3, 5, 7, 9, 11)


# ---------------------------------------------------------------------------------------------
# the checker: a direct transcription of the definition
# ---------------------------------------------------------------------------------------------

def check(n, adj, events):
    """events is a list of pairs ('c', v) and ('p', v).  Return (None, sinks) if it is a schedule
    with sinks for the graph, where sinks is the list of the vertices at whose creation (S2) fails
    (and (S3) holds); otherwise return (message, None)."""
    created, picked = {}, {}
    for t, (kind, v) in enumerate(events):
        if not 0 <= v < n or kind not in ("c", "p"):
            return "bad event %r" % ((kind, v),), None
        table = created if kind == "c" else picked
        if v in table:
            return "vertex %d is %s twice" % (v, "created" if kind == "c" else "picked"), None
        table[v] = t
    for v in range(n):
        if v not in created or v not in picked:
            return "vertex %d is missing" % v, None
        if not created[v] < picked[v]:
            return "vertex %d is picked before it is created" % v, None

    def adjacent(a, b):
        return (adj[a] >> b) & 1

    def open_uppers(x, t):
        """the neighbours of x created after x and not yet picked just before time t"""
        return [w for w in range(n) if adjacent(x, w) and created[x] < created[w] < t < picked[w]]

    # (S1)
    for u in range(n):
        for v in range(n):
            if adjacent(u, v) and created[u] < created[v] and not picked[v] < picked[u]:
                return "(S1) fails for the edge %d-%d" % (u, v), None

    def s2(y):
        t = created[y]
        for u in range(n):
            if not (adjacent(u, y) and created[u] < t):
                continue
            w_list = open_uppers(u, t)
            if len(w_list) > 1:
                return "%d has the open upper neighbours %r" % (u, w_list)
            for w in w_list:
                if open_uppers(w, t):
                    return "%d has the open upper neighbour %d" % (w, open_uppers(w, t)[0])
                if not picked[w] < picked[y]:
                    return "%d is not picked before %d" % (w, y)
        return None

    def s3(y):
        t = created[y]
        if picked[y] != t + 1:
            return "%d is not picked immediately" % y
        seen = []
        for u in range(n):
            if not adjacent(u, y):
                continue
            if not created[u] < t:
                return "the neighbour %d of %d is created later" % (u, y)
            w_list = open_uppers(u, t)
            if len(w_list) > 1:
                return "%d has the open upper neighbours %r" % (u, w_list)
            for w in w_list:
                if open_uppers(w, t):
                    return "%d has the open upper neighbour %d" % (w, open_uppers(w, t)[0])
                if adjacent(w, y):
                    return "%d is adjacent to %d" % (w, y)
                if w in seen:
                    return "%d is the open upper neighbour of two neighbours of %d" % (w, y)
                seen.append(w)
        return None

    sinks = []
    for y in range(n):
        e2 = s2(y)
        if e2 is None:
            continue
        e3 = s3(y)
        if e3 is not None:
            return "at the creation of %d: (S2) fails (%s) and (S3) fails (%s)" % (y, e2, e3), None
        sinks.append(y)
    return None, sinks


# ---------------------------------------------------------------------------------------------
# the search
# ---------------------------------------------------------------------------------------------

def find(n, adj):
    """Return a schedule with sinks (list of events) or None.  Memoised search over the states
    (set of picked vertices, open vertices in order of creation, pending "w before y" constraints)."""
    full = (1 << n) - 1

    @lru_cache(maxsize=None)
    def rec(picked, open_seq, pending):
        if picked == full:
            return ()
        open_mask = 0
        for v in open_seq:
            open_mask |= 1 << v
        created = picked | open_mask
        pos = {v: i for i, v in enumerate(open_seq)}
        # pick v
        for v in open_seq:
            if adj[v] & ~created & full:
                continue                      # a neighbour of v is not yet created
            if any((adj[v] >> w) & 1 and pos[w] > pos[v] for w in open_seq):
                continue                      # an upper neighbour of v is still open
            if any(y == v for (_, y) in pending):
                continue                      # somebody has to be picked before v
            rest = rec(picked | (1 << v),
                       tuple(x for x in open_seq if x != v),
                       frozenset(c for c in pending if c[0] != v))
            if rest is not None:
                return (("p", v),) + rest
        # create y
        for y in range(n):
            if (created >> y) & 1 or adj[y] & picked:
                continue
            ok, ws = True, []
            for u in open_seq:
                if not (adj[y] >> u) & 1:
                    continue
                uppers = [w for w in open_seq if (adj[u] >> w) & 1 and pos[w] > pos[u]]
                if len(uppers) > 1:
                    ok = False
                    break
                for w in uppers:
                    if any((adj[w] >> z) & 1 and pos[z] > pos[w] for z in open_seq):
                        ok = False
                    ws.append(w)
                if not ok:
                    break
            if not ok:
                continue
            # an ordinary creation: the vertices of ws have to be picked before y
            rest = rec(picked, open_seq + (y,), pending | frozenset((w, y) for w in ws))
            if rest is not None:
                return (("c", y),) + rest
            # a sink: all neighbours of y are created, the vertices of ws are distinct and not
            # adjacent to y; y is created and picked at once
            if (not (adj[y] & ~created & full) and len(set(ws)) == len(ws)
                    and not any((adj[y] >> w) & 1 for w in ws)):
                rest = rec(picked | (1 << y), open_seq, pending)
                if rest is not None:
                    return (("c", y), ("p", y)) + rest
        return None

    result = rec(0, (), frozenset())
    return None if result is None else list(result)


def brute_force(n, adj):
    """Try all sequences; only for very small n."""
    def rec(seq, created, picked):
        if len(seq) == 2 * n:
            return check(n, adj, seq)[0] is None
        for v in range(n):
            if not (created >> v) & 1:
                if rec(seq + [("c", v)], created | (1 << v), picked):
                    return True
            elif not (picked >> v) & 1:
                if rec(seq + [("p", v)], created, picked | (1 << v)):
                    return True
        return False

    return rec([], 0, 0)


def has_triangle(n, adj):
    return any((adj[a] >> b) & 1 and adj[a] & adj[b] for a in range(n) for b in range(a))


def to_text(events):
    return " ".join("%s%d" % (k, v) for k, v in events)


# ---------------------------------------------------------------------------------------------

def main(argv):
    mode = argv[1] if len(argv) > 1 else "search"
    if mode == "search":
        total = found = 0
        for line in sys.stdin:
            g = line.split()
            if not g or g[0].startswith("#"):
                continue
            n, adj = read_graph6(g[0])
            total += 1
            s = find(n, adj)
            if s is None:
                print(g[0], "NONE", flush=True)
                continue
            err, _ = check(n, adj, s)
            if err is not None:
                raise AssertionError("the search returned an invalid sequence for %s: %s" % (g[0], err))
            found += 1
            print(g[0], to_compact(s), flush=True)
        print("# graphs: %d   with a schedule with sinks: %d   without: %d" % (total, found, total - found),
              file=sys.stderr)
    elif mode == "check":
        total = good = none = 0
        for line in sys.stdin:
            words = line.split()
            if not words or words[0].startswith("#"):
                continue
            total += 1
            if words[1] == "NONE":
                none += 1
                continue
            n, adj = read_graph6(words[0])
            events = from_compact(words[1])
            err, sinks = check(n, adj, events)
            if err is not None:
                print("INVALID", words[0], err)
            else:
                good += 1
                print(words[0], "valid; sinks:", " ".join(map(str, sinks)) if sinks else "none")
        print("lines: %d   valid schedules with sinks: %d   lines marked NONE: %d   invalid: %d"
              % (total, good, none, total - good - none))
    elif mode == "examples":
        print("The two sequences of Fact 9.9 of PROOF.md:")
        for name, edges, text in (("H1 = C12(2,3)", H1_EDGES, H1_TEXT), ("H2", H2_EDGES, H2_TEXT)):
            adj = from_edges(12, edges)
            events = [(x[0], int(x[1:])) for x in text.split()]
            err, sinks = check(12, adj, events)
            print("%s  (%d edges)" % (name, len(edges)))
            print("   sequence:", text)
            print("   check:", "valid, sinks %r" % sinks if err is None else err)
        # the graph6 strings of data/no_schedule_12.txt are these two graphs
        n, adj = read_graph6(SECOND)
        assert (n, adj) == (12, from_edges(12, H2_EDGES))
        n, adj = read_graph6(C12_23)
        assert adj == from_edges(12, [(H1_TO_DATA[a], H1_TO_DATA[b]) for a, b in H1_EDGES])
        print("The same graphs in the labelling of data/no_schedule_12.txt:")
        for name, g6, word in (("C12(2,3)", C12_23, WORD_C12_23), ("the second graph", SECOND, WORD_SECOND)):
            n, adj = read_graph6(g6)
            events = from_compact(word)
            err, sinks = check(n, adj, events)
            print("%s  %s" % (g6, name))
            print("   sequence:", to_text(events))
            print("   check:", "valid, sinks %r" % sinks if err is None else err)
        print("Other graphs (search):")
        for name, (n, edges) in (("K3", cycle(3)), ("C5", cycle(5)), ("Petersen", petersen()),
                                 ("Wagner", wagner()), ("Groetzsch", groetzsch()),
                                 ("Andrasfai on 11 vertices", andrasfai(4))):
            adj = from_edges(n, edges)
            s = find(n, adj)
            if s is not None:
                assert check(n, adj, s)[0] is None
            print("%-26s %s" % (name, "no schedule with sinks" if s is None else to_text(s)))
    elif mode == "selftest":
        for n in range(1, 6):
            pairs = [(i, j) for i in range(n) for j in range(i + 1, n)]
            bad = with_schedule = with_triangle = 0
            for mask in range(1 << len(pairs)):
                adj = from_edges(n, [pairs[k] for k in range(len(pairs)) if (mask >> k) & 1])
                a = find(n, adj) is not None
                b = brute_force(n, adj)
                bad += a != b
                with_schedule += a
                with_triangle += a and has_triangle(n, adj)
            print("n = %d: %d labelled graphs, %d with a schedule with sinks (%d of them with a triangle), "
                  "%d disagreements between search and brute force"
                  % (n, 1 << len(pairs), with_schedule, with_triangle, bad))
    else:
        print(__doc__)


if __name__ == "__main__":
    main(sys.argv)
