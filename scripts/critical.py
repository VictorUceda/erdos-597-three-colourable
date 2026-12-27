#!/usr/bin/env python3
"""Reduce a list of graphs modulo a list of smaller graphs (PROOF.md, Fact 9.16).

The property "has a Hasse orientation without triple diamond" passes to subgraphs.  So a graph G
has no such orientation as soon as G - v is isomorphic to a graph that is known to have none, for
some vertex v.  This script reads graphs in graph6 format from standard input and prints those
graphs G for which NO vertex-deleted subgraph G - v is isomorphic to a graph of the reference
list; the others are only counted.  The graphs that are printed have to be checked directly
(scripts/orientations.py classify).

  python3 critical.py data/no_sink_schedule_13.txt < bad14.g6 > critical14.g6

The reference list is a file whose lines begin with a graph6 code (lines beginning with '#' are
skipped).  Isomorphism is decided with canonical forms computed by `labelg` from nauty, which
must be on the PATH.
"""
import subprocess
import sys

from schedules import read_graph6


def graph6(n, adj):
    bits = [(adj[i] >> j) & 1 for j in range(1, n) for i in range(j)]
    bits += [0] * (-len(bits) % 6)
    out = [chr(n + 63)]
    for k in range(0, len(bits), 6):
        value = 0
        for b in bits[k:k + 6]:
            value = 2 * value + b
        out.append(chr(value + 63))
    return "".join(out)


def delete_vertex(n, adj, v):
    """the graph G - v, with the remaining vertices renumbered in order"""
    keep = [u for u in range(n) if u != v]
    index = {u: k for k, u in enumerate(keep)}
    new = [0] * (n - 1)
    for u in keep:
        for w in keep:
            if (adj[u] >> w) & 1:
                new[index[u]] |= 1 << index[w]
    return n - 1, new


def canonical(codes):
    if not codes:
        return []
    result = subprocess.run(["labelg", "-q"], input="\n".join(codes) + "\n",
                            capture_output=True, text=True, check=True).stdout.split()
    if len(result) != len(codes):
        raise SystemExit("labelg returned %d graphs for %d" % (len(result), len(codes)))
    return result


def main(argv):
    if len(argv) != 2:
        print(__doc__)
        return 1
    reference = [line.split()[0] for line in open(argv[1])
                 if line.strip() and not line.startswith("#")]
    known = set(canonical(reference))
    graphs = [line.split()[0] for line in sys.stdin if line.strip() and not line.startswith("#")]
    reduced = printed = 0
    for start in range(0, len(graphs), 5000):
        block = graphs[start:start + 5000]
        minors = []
        for code in block:
            n, adj = read_graph6(code)
            minors += [graph6(*delete_vertex(n, adj, v)) for v in range(n)]
        forms = canonical(minors)
        position = 0
        for code in block:
            n = ord(code[0]) - 63
            if any(form in known for form in forms[position:position + n]):
                reduced += 1
            else:
                printed += 1
                print(code)
            position += n
    sys.stderr.write("graphs: %d   reference list: %d   with a vertex-deleted subgraph in the list: %d"
                     "   printed: %d\n" % (len(graphs), len(known), reduced, printed))
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv))
