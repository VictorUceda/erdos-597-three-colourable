#!/usr/bin/env python3
"""Schedules with sinks and couplings (PROOF.md, Section 9, Theorem 9.14): independent check.

A sequence for a finite graph H contains every vertex twice, first as "create v" and later as
"pick v".  A vertex is *open* between its creation and its pick; if uv is an edge and u is
created before v, then u is a *lower neighbour* of v and v is an *upper neighbour* of u.  "At the
creation of y" and "at the pick of v" refer to the moment just before that event.

If at the creation of a vertex y some lower neighbour u of y has exactly two open upper
neighbours, w created before x, then the *coupling* (u, w, x) *starts* at the creation of y.  It
is *live* after the creation of y and until the pick of w, and x is *bound* while a coupling
(u, w, x) is live.

The sequence is a *schedule with sinks and couplings* if (S1) holds, (C) holds at every pick, and
at the creation of every vertex y condition (S2+) or (S3+) holds:

  (S1)  for every edge uv: if u is created before v, then v is picked before u;
  (S2+) for every lower neighbour u of y:
        (a) u has at most two open upper neighbours;
        (b) every open upper neighbour of u has itself no open upper neighbour, and it is picked
            before y;
        (c) if u has exactly one open upper neighbour, this vertex is not bound; if u has two,
            w created before x, then w is not bound, and every live coupling that binds x is of
            the form (u', w, x);
        (d) if u is bound, then u has no open upper neighbour;
        and (e) if couplings (u, w, x) and (u', w', x') start at the creation of y, then
        x != w', and x = x' implies w = w';
  (S3+) all neighbours of y have been created, and y is picked immediately after its creation;
        every neighbour u of y has at most one open upper neighbour w_u; if w_u exists, it has no
        open upper neighbour, it is not adjacent to y and it is not bound; w_u != w_u' for
        distinct neighbours u, u' of y; and no neighbour of y is bound;
  (C)   no neighbour of the picked vertex is bound.

A schedule with sinks (scripts/sinks.py) is the case in which no coupling ever starts.
Theorem 9.14 of PROOF.md: a graph with a schedule with sinks and couplings is omega-forced.

The function check() below is a direct transcription of this definition; it shares no code with
the search program scripts/couplec.c, whose output it verifies.

Usage (graphs in graph6 format):

  python3 couplings.py check < certificates   # lines "<graph6> <word>": in the word every vertex
                                              # (a digit in base 36) occurs twice, first for its
                                              # creation, then for its pick; lines "<graph6> NONE"
                                              # are counted and skipped
  python3 couplings.py explain < certificates # the same, and for every line the couplings and
                                              # the creations at which (S3+) is used
  python3 couplings.py selftest               # examples that must be accepted or rejected
"""
import sys

from schedules import from_compact, from_edges, read_graph6


def check(n, adj, events, condition_c=True):
    """events is a list of pairs ('c', v) and ('p', v).  Return (None, info) if the sequence is a
    schedule with sinks and couplings, where info = (couplings, sinks): the list of the couplings
    (u, w, x, y) with the vertex y at whose creation they start, and the list of the vertices at
    whose creation (S2+) fails (and (S3+) holds).  Otherwise return (message, None).
    With condition_c=False condition (C) is not tested; this is used only by the self-test, for
    the remark after Theorem 9.14 that (C) cannot be dropped."""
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

    def lower_neighbours(y):
        return [u for u in range(n) if adjacent(u, y) and created[u] < created[y]]

    def open_uppers(x, t):
        """the upper neighbours of x that are open just before time t, in order of creation"""
        ws = [w for w in range(n) if adjacent(x, w) and created[x] < created[w] < t <= picked[w]]
        return sorted(ws, key=lambda w: created[w])

    # (S1)
    for u in range(n):
        for v in range(n):
            if adjacent(u, v) and created[u] < created[v] and not picked[v] < picked[u]:
                return "(S1) fails for the edge %d-%d" % (u, v), None

    # the couplings, by definition
    couplings = []
    for y in range(n):
        for u in lower_neighbours(y):
            ws = open_uppers(u, created[y])
            if len(ws) == 2:
                couplings.append((u, ws[0], ws[1], y))

    def bound(x, t):
        """is x bound just before time t?"""
        return any(k[2] == x and created[k[3]] < t <= picked[k[1]] for k in couplings)

    def s2plus(y):
        t = created[y]
        for u in lower_neighbours(y):
            ws = open_uppers(u, t)
            if len(ws) > 2:
                return "%d has the open upper neighbours %r" % (u, ws)
            if ws and bound(u, t):
                return "the bound vertex %d has the open upper neighbour %d" % (u, ws[0])
            for v in ws:
                if open_uppers(v, t):
                    return "%d has the open upper neighbour %d" % (v, open_uppers(v, t)[0])
                if not picked[v] < picked[y]:
                    return "%d is not picked before %d" % (v, y)
                if bound(v, t):
                    partners = [k[1] for k in couplings
                                if k[2] == v and created[k[3]] < t <= picked[k[1]]]
                    if not (len(ws) == 2 and v == ws[1] and all(w == ws[0] for w in partners)):
                        return "%d is bound" % v
        starting = [k for k in couplings if k[3] == y]
        for (u, w, x, _) in starting:
            for (u2, w2, x2, _) in starting:
                if x == w2:
                    return "couplings (%d, %d, %d) and (%d, %d, %d) start together" % (u, w, x, u2, w2, x2)
                if x == x2 and w != w2:
                    return "couplings (%d, %d, %d) and (%d, %d, %d) start together" % (u, w, x, u2, w2, x2)
        return None

    def s3plus(y):
        t = created[y]
        if picked[y] != t + 1:
            return "%d is not picked immediately" % y
        seen = []
        for u in range(n):
            if not adjacent(u, y):
                continue
            if not created[u] < t:
                return "the neighbour %d of %d is created later" % (u, y)
            if bound(u, t):
                return "the neighbour %d of %d is bound" % (u, y)
            ws = open_uppers(u, t)
            if len(ws) > 1:
                return "%d has the open upper neighbours %r" % (u, ws)
            for w in ws:
                if open_uppers(w, t):
                    return "%d has the open upper neighbour %d" % (w, open_uppers(w, t)[0])
                if adjacent(w, y):
                    return "%d is adjacent to %d" % (w, y)
                if bound(w, t):
                    return "%d is bound" % w
                if w in seen:
                    return "%d is the open upper neighbour of two neighbours of %d" % (w, y)
                seen.append(w)
        return None

    # (C)
    for v in range(n):
        for z in range(n):
            if condition_c and adjacent(v, z) and bound(z, picked[v]):
                return "(C) fails: %d is picked while its neighbour %d is bound" % (v, z), None

    sinks = []
    for y in range(n):
        e2 = s2plus(y)
        if e2 is None:
            continue
        e3 = s3plus(y)
        if e3 is not None:
            return "at the creation of %d: (S2+) fails (%s) and (S3+) fails (%s)" % (y, e2, e3), None
        sinks.append(y)
    return None, (couplings, sinks)


# The directed theta with paths of lengths 2, 2, 3 (u -> w1 -> z, u -> w2 -> z, u -> a -> b -> z),
# vertices u, w1, a, w2, b, z = 0, ..., 5, with the sequence given in PROOF.md.
THETA_EDGES = [(0, 1), (0, 2), (0, 3), (1, 5), (3, 5), (2, 4), (4, 5)]
THETA_TEXT = "c0 c1 c2 c3 c4 c5 p5 p1 p4 p2 p3 p0"
# The Andrasfai graph And(4) = C11(1,4) as in data/no_schedule_11.txt, with the sequence of the
# remark after Theorem 9.14.
AND4_GRAPH6 = "J?bFF`wN?{?"
AND4_TEXT = "c0 c1 c2 c3 c4 c5 c8 p8 c9 p9 c6 c10 p10 p4 p5 p6 c7 p7 p0 p1 p2 p3"


def selftest():
    def run(name, n, edges, text, expect_valid, message=None, condition_c=True, expect_info=None):
        """edges is a list of edges or a graph6 string; message is a text that the reason of the
        rejection must contain; expect_info is the expected pair (couplings, sinks)"""
        adj = read_graph6(edges)[1] if isinstance(edges, str) else from_edges(n, edges)
        events = [(x[0], int(x[1:])) for x in text.split()]
        err, info = check(n, adj, events, condition_c)
        ok = (err is None) == expect_valid
        if message is not None:
            ok = ok and err is not None and message in err
        if expect_info is not None:
            ok = ok and info == expect_info
        print("%-58s %s%s" % (name, "valid" if err is None else "invalid: " + err,
                              "" if ok else "   <-- UNEXPECTED"))
        if err is None:
            print("   couplings (u, w, x; started by y):", info[0], "  sinks:", info[1])
        return ok

    good = True
    # In this sequence b = 4, a neighbour of the bound vertex a = 2, is picked immediately after
    # w1 = 1: the coupling (u, w1, a) is live until the pick of w1 and no longer.
    good &= run("theta(2,2,3), the sequence of PROOF.md", 6, THETA_EDGES, THETA_TEXT, True,
                expect_info=([(0, 1, 2, 3)], []))
    # the same with a and w1 picked in the other order: the first of the two coupled vertices
    # must be picked first
    good &= run("theta(2,2,3), w1 picked after a", 6, THETA_EDGES,
                "c0 c1 c2 c3 c4 c5 p5 p4 p2 p1 p3 p0", False)
    # the same with only b picked before w1: (C) fails, and nothing else does
    good &= run("theta(2,2,3), b picked before w1", 6, THETA_EDGES,
                "c0 c1 c2 c3 c4 c5 p5 p4 p1 p2 p3 p0", False,
                message="(C) fails: 4 is picked while its neighbour 2 is bound")
    good &= run("   the same sequence without condition (C)", 6, THETA_EDGES,
                "c0 c1 c2 c3 c4 c5 p5 p4 p1 p2 p3 p0", True, condition_c=False)
    # The remark after Theorem 9.14: the Andrasfai graph And(4), numbered as in
    # data/no_schedule_11.txt, with a sequence that violates (C) and nothing else.
    good &= run("And(4), the sequence of PROOF.md", 11, AND4_GRAPH6, AND4_TEXT, False,
                message="(C) fails: 10 is picked while its neighbour 5 is bound")
    good &= run("   the same sequence without condition (C)", 11, AND4_GRAPH6, AND4_TEXT, True,
                condition_c=False, expect_info=([(0, 4, 5, 6)], [8]))
    # (S2+)(e), first half: the couplings (0, 1, 2) and (3, 2, 4) start at the creation of 5, and
    # the bound vertex of the first is the partner of the second.  Nothing else fails.
    good &= run("(e): x = w' for two couplings starting together", 6,
                [(0, 1), (0, 2), (3, 2), (3, 4), (5, 0), (5, 3)],
                "c0 c3 c1 c2 c4 c5 p1 p2 p4 p5 p0 p3", False,
                message="(S2+) fails (couplings (0, 1, 2) and (3, 2, 4) start together)")
    # (S2+)(e), second half: the couplings (0, 2, 4) and (1, 3, 4) start at the creation of 5; they
    # bind the same vertex and have different partners.  Nothing else fails.
    good &= run("(e): x = x' and w != w' for two such couplings", 6,
                [(0, 2), (0, 4), (1, 3), (1, 4), (5, 0), (5, 1)],
                "c0 c1 c2 c3 c4 c5 p2 p3 p4 p5 p0 p1", False,
                message="(S2+) fails (couplings (0, 2, 4) and (1, 3, 4) start together)")
    # triple diamond u -> w1, w2, w3 -> z: z is an upper neighbour of the bound vertex w2
    td = [(0, 1), (0, 2), (0, 3), (1, 4), (2, 4), (3, 4)]
    good &= run("triple diamond", 5, td, "c0 c1 c2 c3 c4 p4 p1 p2 p3 p0", False)
    # a shortcut: u -> a -> b and u -> b (a triangle)
    good &= run("triangle", 3, [(0, 1), (1, 2), (0, 2)], "c0 c1 c2 p2 p1 p0", False)
    # three diamonds on the out-neighbours x1, x2, x3 of u (vertices 1, 2, 3), tops 4, 5, 6
    three = [(0, 1), (0, 2), (0, 3), (1, 4), (2, 4), (1, 5), (3, 5), (2, 6), (3, 6)]
    good &= run("three diamonds, z23 created after the pick of x1", 7, three,
                "c0 c1 c2 c4 p4 c3 c5 p5 p1 c6 p6 p2 p3 p0", True)
    good &= run("three diamonds, z23 created while x2 is bound", 7, three,
                "c0 c1 c2 c4 p4 c3 c5 p5 c6 p6 p1 p2 p3 p0", False)
    # a lower neighbour with three open upper neighbours is never allowed
    star = [(0, 1), (0, 2), (0, 3), (0, 4), (1, 5), (3, 5), (4, 5)]
    good &= run("three open upper neighbours at a creation", 6, star,
                "c0 c1 c2 c3 c4 c5 p5 p1 p2 p3 p4 p0", False)
    print("selftest:", "passed" if good else "FAILED")
    return good


def main(argv):
    mode = argv[1] if len(argv) > 1 else ""
    if mode in ("check", "explain"):
        total = good = none = with_couplings = 0
        for line in sys.stdin:
            words = line.split()
            if not words or words[0].startswith("#"):
                continue
            total += 1
            if words[1] == "NONE":
                none += 1
                continue
            n, adj = read_graph6(words[0])
            err, info = check(n, adj, from_compact(words[1]))
            if err is not None:
                print("INVALID", words[0], err)
                continue
            good += 1
            with_couplings += bool(info[0])
            if mode == "explain":
                print(words[0], "valid; couplings (u, w, x; started by y):",
                      " ".join("(%d,%d,%d;%d)" % k for k in info[0]) or "none",
                      "; sinks:", " ".join(map(str, info[1])) or "none")
        print("lines: %d   valid: %d   of these with a coupling: %d   lines marked NONE: %d   invalid: %d"
              % (total, good, with_couplings, none, total - good - none))
        return 0 if total == good + none else 1
    if mode == "selftest":
        return 0 if selftest() else 1
    print(__doc__)
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv))
