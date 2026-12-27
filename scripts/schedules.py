#!/usr/bin/env python3
"""Schedules (PROOF.md, Section 9): search and independent check.

A *schedule* for a finite graph H is a sequence in which every vertex v occurs twice, first as
"create v" (c) and later as "pick v" (p), such that

  (S1) for every edge uv: if u is created before v, then v is picked before u;
  (S2) whenever a vertex y is created and u is a neighbour of y created earlier, at that moment u
       has at most one neighbour w that was created after u and is not yet picked; and if there is
       such a w, then at that moment no neighbour of w created after w is unpicked, and w is picked
       before y.

Theorem 9.2 of PROOF.md: a graph with a schedule is omega-forced.

A schedule is called *simple* here if the situation of the second half of (S2) never occurs: at
every creation of a vertex y, no neighbour u of y created earlier has a neighbour that was created
after u and is not yet picked.  (Simple schedules are only used for the remark after Fact 9.4.)

This file contains two pieces of code that do not share any logic:

  find_schedule(n, adj)          -- a memoised depth-first search over partial schedules;
  check_schedule(n, adj, events) -- a direct transcription of (S1) and (S2), used to verify every
                                    schedule that is printed or read.

Usage (graphs are read in graph6 format, one per line):

  geng -t 8 | python3 schedules.py search     # one line per graph: "<graph6> c0 c3 p3 ..." or "<graph6> NONE"
  geng -t 8 | python3 schedules.py search --compact
                                              # the same in the compact form used in data/: the schedule
                                              # is one word in which every vertex (a digit in base 36)
                                              # occurs twice, first for its creation, then for its pick
  python3 schedules.py compact < certificates # convert lines of the first form to the compact form
  geng -t 8 | python3 schedules.py count      # only the totals
  geng -t 8 | python3 schedules.py count --simple    # the same for simple schedules
  python3 schedules.py check < certificates   # re-verify lines produced by "search"
  python3 schedules.py examples               # C5, Petersen, Wagner, Groetzsch, Andrasfai
  python3 schedules.py selftest               # compare the search with brute force on all graphs with <= 5 vertices

Vertices are numbered 0, ..., n-1 in the order of the graph6 string; adj[v] is the neighbourhood
of v as a bit mask.
"""
import itertools
import sys
from functools import lru_cache


# ---------------------------------------------------------------------------------------------
# graph6
# ---------------------------------------------------------------------------------------------

def read_graph6(line):
    """Return (n, adj) for a graph6 string with n <= 62."""
    data = [ord(ch) - 63 for ch in line.strip()]
    n = data[0]
    if n > 62:
        raise ValueError("graphs with more than 62 vertices are not supported")
    bits = []
    for x in data[1:]:
        for k in range(5, -1, -1):
            bits.append((x >> k) & 1)
    adj = [0] * n
    k = 0
    for j in range(1, n):
        for i in range(j):
            if bits[k]:
                adj[i] |= 1 << j
                adj[j] |= 1 << i
            k += 1
    return n, adj


def from_edges(n, edges):
    adj = [0] * n
    for i, j in edges:
        adj[i] |= 1 << j
        adj[j] |= 1 << i
    return adj


# ---------------------------------------------------------------------------------------------
# the checker: a direct transcription of the definition
# ---------------------------------------------------------------------------------------------

def check_schedule(n, adj, events, simple=False):
    """events is a list of pairs ('c', v) and ('p', v).  Return None if it is a schedule for the
    graph (a simple schedule if simple=True), and otherwise a string describing the first violated
    condition."""
    created, picked = {}, {}
    for t, (kind, v) in enumerate(events):
        if not 0 <= v < n or kind not in ("c", "p"):
            return "bad event %r" % ((kind, v),)
        table = created if kind == "c" else picked
        if v in table:
            return "vertex %d is %s twice" % (v, "created" if kind == "c" else "picked")
        table[v] = t
    for v in range(n):
        if v not in created or v not in picked:
            return "vertex %d is missing" % v
        if not created[v] < picked[v]:
            return "vertex %d is picked before it is created" % v

    def adjacent(a, b):
        return (adj[a] >> b) & 1

    # (S1)
    for u in range(n):
        for v in range(n):
            if adjacent(u, v) and created[u] < created[v] and not picked[v] < picked[u]:
                return "(S1) fails for the edge %d-%d" % (u, v)
    # (S2)
    for y in range(n):
        t = created[y]
        for u in range(n):
            if not (adjacent(u, y) and created[u] < t):
                continue
            # neighbours of u created after u and not yet picked at time t
            w_list = [w for w in range(n)
                      if adjacent(u, w) and created[u] < created[w] < t < picked[w]]
            if len(w_list) > 1:
                return "(S2) fails at the creation of %d: %d has the open upper neighbours %r" % (y, u, w_list)
            if simple and w_list:
                return "not simple: at the creation of %d, %d has the open upper neighbour %d" % (y, u, w_list[0])
            for w in w_list:
                for z in range(n):
                    if adjacent(w, z) and created[w] < created[z] < t < picked[z]:
                        return "(S2) fails at the creation of %d: %d has the open upper neighbour %d" % (y, w, z)
                if not picked[w] < picked[y]:
                    return "(S2) fails at the creation of %d: %d is not picked before %d" % (y, w, y)
    return None


# ---------------------------------------------------------------------------------------------
# the search
# ---------------------------------------------------------------------------------------------

def find_schedule(n, adj, simple=False):
    """Return a schedule (list of events) or None; with simple=True only simple schedules are
    searched.  Memoised search over the states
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
            ok, new = True, []
            for u in open_seq:
                if not (adj[y] >> u) & 1:
                    continue
                uppers = [w for w in open_seq if (adj[u] >> w) & 1 and pos[w] > pos[u]]
                if len(uppers) > 1 or (simple and uppers):
                    ok = False
                    break
                for w in uppers:
                    if any((adj[w] >> z) & 1 and pos[z] > pos[w] for z in open_seq):
                        ok = False
                    new.append((w, y))
                if not ok:
                    break
            if not ok:
                continue
            rest = rec(picked, open_seq + (y,), pending | frozenset(new))
            if rest is not None:
                return (("c", y),) + rest
        return None

    result = rec(0, (), frozenset())
    return None if result is None else list(result)


def brute_force_has_schedule(n, adj):
    """Try all sequences; only for very small n."""
    symbols = [("c", v) for v in range(n)] + [("p", v) for v in range(n)]

    def rec(seq, created, picked):
        if len(seq) == 2 * n:
            return check_schedule(n, adj, seq) is None
        for v in range(n):
            if not (created >> v) & 1:
                if rec(seq + [("c", v)], created | (1 << v), picked):
                    return True
            elif not (picked >> v) & 1:
                if rec(seq + [("p", v)], created, picked | (1 << v)):
                    return True
        return False

    del symbols
    return rec([], 0, 0)


# ---------------------------------------------------------------------------------------------
# input / output
# ---------------------------------------------------------------------------------------------

def to_text(events):
    return " ".join("%s%d" % (k, v) for k, v in events)


def from_text(words):
    return [(w[0], int(w[1:])) for w in words]


DIGITS = "0123456789abcdefghijklmnopqrstuvwxyz"


def to_compact(events):
    return "".join(DIGITS[v] for _, v in events)


def from_compact(word):
    seen = set()
    events = []
    for ch in word:
        v = DIGITS.index(ch)
        events.append(("p" if v in seen else "c", v))
        seen.add(v)
    return events


def parse_certificate(words):
    """words = the fields of a line after the graph6 string: either one compact word or the events."""
    if len(words) == 1:
        return from_compact(words[0])
    return from_text(words)


def cycle(k):
    return k, [(i, (i + 1) % k) for i in range(k)]


def petersen():
    edges = [(i, (i + 1) % 5) for i in range(5)] + [(i, i + 5) for i in range(5)]
    edges += [(5 + i, 5 + (i + 2) % 5) for i in range(5)]
    return 10, edges


def wagner():
    return 8, [(i, (i + 1) % 8) for i in range(8)] + [(i, i + 4) for i in range(4)]


def groetzsch():
    edges = []
    for i in range(5):
        edges += [(i, (i + 1) % 5), (5 + i, (i + 1) % 5), (5 + i, (i - 1) % 5), (10, 5 + i)]
    return 11, edges


def andrasfai(k):
    """The Andrasfai graph on 3k-1 vertices: i ~ j iff j - i = 1 (mod 3) as residues mod 3k-1."""
    n = 3 * k - 1
    return n, [(i, j) for i in range(n) for j in range(i + 1, n) if (j - i) % 3 == 1]


def main(argv):
    simple = "--simple" in argv
    compact = "--compact" in argv
    argv = [a for a in argv if a not in ("--simple", "--compact")]
    mode = argv[1] if len(argv) > 1 else "search"
    if mode in ("search", "count"):
        total = found = 0
        missing = []
        for line in sys.stdin:
            g = line.strip()
            if not g:
                continue
            n, adj = read_graph6(g)
            total += 1
            s = find_schedule(n, adj, simple)
            if s is None:
                missing.append(g)
                if mode == "search":
                    print(g, "NONE")
            else:
                err = check_schedule(n, adj, s, simple)
                if err is not None:
                    raise AssertionError("the search returned an invalid schedule for %s: %s" % (g, err))
                found += 1
                if mode == "search":
                    print(g, to_compact(s) if compact else to_text(s))
        print("# graphs: %d   with a %sschedule: %d   without: %d"
              % (total, "simple " if simple else "", found, len(missing)),
              file=sys.stderr if mode == "search" else sys.stdout)
        if mode == "count":
            for g in missing:
                print("no %sschedule:" % ("simple " if simple else ""), g)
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
            err = check_schedule(n, adj, parse_certificate(words[1:]), simple)
            if err is not None:
                print("INVALID", words[0], err)
            else:
                good += 1
        print("lines: %d   valid schedules: %d   lines marked NONE: %d   invalid: %d"
              % (total, good, none, total - good - none))
    elif mode == "compact":
        for line in sys.stdin:
            words = line.split()
            if not words or words[0].startswith("#"):
                continue
            if words[1] == "NONE":
                print(words[0], "NONE")
                continue
            events = parse_certificate(words[1:])
            n, adj = read_graph6(words[0])
            err = check_schedule(n, adj, events, simple)
            if err is not None:
                raise AssertionError("invalid schedule for %s: %s" % (words[0], err))
            assert from_compact(to_compact(events)) == events
            print(words[0], to_compact(events))
    elif mode == "examples":
        for name, (n, edges) in (("C5", cycle(5)), ("C7", cycle(7)), ("Petersen", petersen()),
                                 ("Wagner (Moebius ladder on 8 vertices)", wagner()),
                                 ("Groetzsch", groetzsch()),
                                 ("Andrasfai on 8 vertices (= Wagner)", andrasfai(3)),
                                 ("Andrasfai on 11 vertices", andrasfai(4)),
                                 ("K3", cycle(3))):
            adj = from_edges(n, edges)
            s = find_schedule(n, adj, simple)
            if s is not None:
                assert check_schedule(n, adj, s, simple) is None
            print("%-40s %s" % (name, "no %sschedule" % ("simple " if simple else "") if s is None else to_text(s)))
        # the schedule for the Wagner graph that is written out in PROOF.md
        n, edges = wagner()
        text = "c0 c3 c6 c1 c2 p2 c4 c5 p5 p1 p4 c7 p7 p0 p3 p6"
        err = check_schedule(n, from_edges(n, edges), from_text(text.split()))
        print("schedule for the Wagner graph given in PROOF.md:", "valid" if err is None else err)
    elif mode == "selftest":
        for n in range(1, 6):
            pairs = [(i, j) for i in range(n) for j in range(i + 1, n)]
            bad = 0
            with_schedule = 0
            for mask in range(1 << len(pairs)):
                adj = from_edges(n, [pairs[k] for k in range(len(pairs)) if (mask >> k) & 1])
                a = find_schedule(n, adj) is not None
                b = brute_force_has_schedule(n, adj)
                bad += a != b
                with_schedule += a
            print("n = %d: %d labelled graphs, %d with a schedule, %d disagreements between search and brute force"
                  % (n, 1 << len(pairs), with_schedule, bad))
    else:
        print(__doc__)


if __name__ == "__main__":
    main(sys.argv)
