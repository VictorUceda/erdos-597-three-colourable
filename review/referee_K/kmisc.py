#!/usr/bin/env python3
"""Small checks of referee K that in the original round were run as inline fragments (the
same code, gathered here).  Usage: python3 -B kmisc.py <mode> [args]
  sample FILE K SEED     random sample of K lines of FILE (random.seed(SEED); random.sample)
  openorders             are the orders of ../../data/open_14.txt admissible? (kadm)
  creation               are the creation orders of the 758 sequences admissible? (kadm)
  edgedel                the graphs left after deleting the edge of "not minimal (edge a-b)"
  min14cols              the columns of ../../data/minimal_obstructions_14.txt (uses ./korient, labelg)
  relabel                random relabellings (seed 2026) -> relab758.g6, relab_none.g6
  ext15verify FILE       are the orders in the output of admissible.c admissible? (kadm)
"""
import os, sys, random, re, subprocess
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
DATA = os.path.join(HERE, "..", "..", "data")
import kcheck, kadm, gprops


def rows(name):
    return [l.split() for l in open(os.path.join(DATA, name)) if l.strip() and not l.startswith('#')]


def main():
    mode = sys.argv[1]
    if mode == "sample":
        l = open(sys.argv[2]).read().split()
        random.seed(int(sys.argv[4]))
        print('\n'.join(random.sample(l, int(sys.argv[3]))))
    elif mode == "openorders":
        for g, m, c, w in rows("open_14.txt"):
            n, adj = kcheck.g6_decode(g); order = kcheck.word_to_seq(w)
            print(g, len(order) == n, kadm.admissible_order_ok(n, adj, order))
    elif mode == "creation":
        ok = bad = 0
        for r in rows("couplings_14.txt"):
            g, w = r[:2]
            if w == "NONE": continue
            n, adj = kcheck.g6_decode(g); order = []; s = set()
            for v in kcheck.word_to_seq(w):
                if v not in s: order.append(v); s.add(v)
            if kadm.admissible_order_ok(n, adj, order): ok += 1
            else: bad += 1; print("BAD", g)
        print("creation orders admissible:", ok, "not:", bad)
    elif mode == "edgedel":
        for l in open(os.path.join(DATA, "critical_14.txt")):
            if l[0] == '#' or 'not minimal' not in l: continue
            g = l.split()[0]; m = re.search(r'edge (\d+)-(\d+)', l); a, b = int(m.group(1)), int(m.group(2))
            n, adj = kcheck.g6_decode(g)
            assert b in adj[a], (g, a, b)
            adj[a].discard(b); adj[b].discard(a)
            print(kcheck.g6_encode(n, adj))
    elif mode == "min14cols":
        rs = rows("minimal_obstructions_14.txt"); gs = [r[0] for r in rs]
        out = subprocess.run([os.path.join(HERE, 'korient')], input='\n'.join(gs) + '\n', capture_output=True, text=True).stdout.split('\n')
        bad = 0; C = {}
        for r, o in zip(rs, out):
            g, nv, m, chi, typ = r[:5]
            n, adj = kcheck.g6_decode(g); ne = sum(len(a) for a in adj) // 2
            ch = gprops.chromatic(n, adj); cov = 'noncover' if 'cover=0' in o else 'cover'
            ok = (int(nv) == n and int(m) == ne and int(chi) == ch and typ == cov and 'notd=0' in o
                  and gprops.triangle_free(n, adj) and gprops.biconnected(n, adj))
            C[(ch, cov)] = C.get((ch, cov), 0) + 1
            if not ok: bad += 1; print("MISMATCH", r, n, ne, ch, cov)
        print("rows", len(rs), "mismatches", bad, C)
        can = subprocess.run(['labelg', '-q'], input='\n'.join(gs) + '\n', capture_output=True, text=True).stdout.split()
        print("distinct iso classes", len(set(can)))
    elif mode == "relabel":
        rng = random.Random(2026)
        def relabel(g):
            n, adj = kcheck.g6_decode(g); p = list(range(n)); rng.shuffle(p)
            a2 = [set() for _ in range(n)]
            for i in range(n):
                for j in adj[i]: a2[p[i]].add(p[j])
            return kcheck.g6_encode(n, a2)
        rs = rows("couplings_14.txt")
        good = [r[0] for r in rs if r[1] != 'NONE']; none = [r[0] for r in rs if r[1] == 'NONE']
        with open('relab758.g6', 'w') as f:
            for g in good: f.write(relabel(g) + '\n')
        with open('relab_none.g6', 'w') as f:
            for g in none:
                for _ in range(3): f.write(relabel(g) + '\n')
    elif mode == "ext15verify":
        ok = bad = 0
        for l in open(sys.argv[2]):
            g, t, k, o = l.split()
            n, adj = kcheck.g6_decode(g)
            if kadm.admissible_order_ok(n, adj, kcheck.word_to_seq(o)): ok += 1
            else: bad += 1
        print("orders verified by kadm:", ok, "bad", bad)


if __name__ == "__main__":
    main()
