#!/usr/bin/env python3
"""Admissible orders (PROOF.md, Section 10, Proposition 10.6): independent check.

A linear order < of the vertices of a graph is *admissible* if, when every edge is oriented from
its smaller end to its larger end,

  (L1) no arc x -> y is accompanied by another directed path from x to y, and
  (L2) there are no five distinct vertices u, a, b, c, z with
       u -> a, u -> b, u -> c, a -> z, b -> z, a < c, b < c and c < z.

Proposition 10.6: under CH every omega-forced graph has an admissible order.  The order in which
the vertices are created in a schedule with sinks and couplings is admissible
(Proposition 9.15(b)).

  python3 admissible.py check < certificates   # lines "<graph6> admissible <k> <order>" (the
                                               # output of scripts/admissible.c) or
                                               # "<graph6> <order>": the order, a word in which
                                               # every vertex (a digit in base 36) occurs once,
                                               # smallest vertex first, is checked against (L1)
                                               # and (L2); other lines are counted and skipped
  python3 admissible.py creation < schedules   # lines "<graph6> <word>" as for couplings.py:
                                               # the order of the creations is checked
  python3 admissible.py selftest

The function admissible() is a direct transcription of the definition; it shares no code with
scripts/admissible.c.
"""
import sys
from itertools import permutations

from schedules import from_edges, read_graph6

DIGITS = "0123456789abcdefghijklmnopqrstuvwxyz"


def admissible(n, adj, order):
    """order: list of the vertices, smallest first.  Return None if the order is admissible,
    otherwise a message."""
    if sorted(order) != list(range(n)):
        return "not a linear order of the vertices"
    pos = {v: k for k, v in enumerate(order)}
    out = [[w for w in range(n) if (adj[v] >> w) & 1 and pos[v] < pos[w]] for v in range(n)]
    # (L1): for an arc x -> y, no other out-neighbour of x reaches y
    reach = [set(out[v]) for v in range(n)]
    for v in reversed(order):
        for w in out[v]:
            reach[v] |= reach[w]
    for x in range(n):
        for y in out[x]:
            for z in out[x]:
                if z != y and y in reach[z]:
                    return "(L1) fails: %d -> %d and %d -> %d ~> %d" % (x, y, x, z, y)
    # (L2)
    for u in range(n):
        for a in out[u]:
            for b in out[u]:
                if a >= b:
                    continue
                for c in out[u]:
                    if c in (a, b) or not (pos[a] < pos[c] and pos[b] < pos[c]):
                        continue
                    for z in out[a]:
                        if z in out[b] and z != c and pos[c] < pos[z]:
                            return "(L2) fails for u, a, b, c, z = %d, %d, %d, %d, %d" % (u, a, b, c, z)
    return None


def selftest():
    good = True

    def expect(name, value, wanted):
        nonlocal good
        ok = value == wanted
        good &= ok
        print("%-66s %s%s" % (name, value, "" if ok else "   <-- UNEXPECTED"))

    def count(n, edges):
        adj = from_edges(n, edges)
        return sum(admissible(n, adj, list(p)) is None for p in permutations(range(n)))

    # the triple diamond u -> w1, w2, w3 -> z as an ORDER is not admissible, but K_{2,3} has
    # admissible orders (for instance with the two vertices of degree 3 first)
    k23 = [(0, 2), (0, 3), (0, 4), (1, 2), (1, 3), (1, 4)]
    adj = from_edges(5, k23)
    expect("K_{2,3}, order 0 2 3 4 1 (a triple diamond): admissible?",
           admissible(5, adj, [0, 2, 3, 4, 1]) is None, False)
    expect("K_{2,3}, order 0 1 2 3 4: admissible?", admissible(5, adj, [0, 1, 2, 3, 4]) is None, True)
    # a triangle has no admissible order
    expect("triangle: number of admissible orders", count(3, [(0, 1), (1, 2), (0, 2)]), 0)
    # the directed theta u -> w1 -> z, u -> w2 -> z, u -> a -> b -> z (vertices 0..5 = u, w1, a,
    # w2, b, z): the order of creation of the schedule of PROOF.md is admissible; with a third
    # out-neighbour created between the two middle vertices of a diamond and its top it is not
    theta = [(0, 1), (0, 2), (0, 3), (1, 5), (3, 5), (2, 4), (4, 5)]
    adj = from_edges(6, theta)
    expect("theta, order u w1 a w2 b z: admissible?", admissible(6, adj, [0, 1, 2, 3, 4, 5]) is None, True)
    expect("theta, order u w1 w2 a b z (interposed diamond): admissible?",
           admissible(6, adj, [0, 1, 3, 2, 4, 5]) is None, False)
    print("selftest:", "passed" if good else "FAILED")
    return good


def main(argv):
    mode = argv[1] if len(argv) > 1 else ""
    if mode in ("check", "creation"):
        total = good = skipped = 0
        for line in sys.stdin:
            words = line.split()
            if not words or words[0].startswith("#"):
                continue
            total += 1
            if words[-1] in ("NONE", "bad") or (len(words) > 2 and words[1] in ("NONE", "count")):
                skipped += 1
                continue
            n, adj = read_graph6(words[0])
            word = words[-1]
            if mode == "creation":
                order, seen = [], set()
                for ch in word:
                    v = DIGITS.index(ch)
                    if v not in seen:
                        seen.add(v)
                        order.append(v)
            else:
                order = [DIGITS.index(ch) for ch in word]
            err = admissible(n, adj, order)
            if err is not None:
                print("NOT ADMISSIBLE", words[0], err)
                continue
            good += 1
        print("lines: %d   admissible: %d   skipped: %d   not admissible: %d"
              % (total, good, skipped, total - good - skipped))
        return 0 if total == good + skipped else 1
    if mode == "selftest":
        return 0 if selftest() else 1
    print(__doc__)
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv))
