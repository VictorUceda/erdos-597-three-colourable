#!/usr/bin/env python3
"""Attempt to refute Lemma 9.12 (a)-(e), Lemma 9.13 and Prop. 9.15(b)/10.6(c) by looking for
valid sequences (according to kcheck) that violate one of the statements.
  exh  : exhaustive enumeration of the sequences that respect (S1) for every graph of stdin
         (with a cap), checking all the valid ones;
  rand K: K random sequences (S1) per graph."""
import sys, os, random
sys.dont_write_bytecode = True
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import kcheck
from kadm import admissible_order_ok
from multiprocessing import Pool


def lemma_items(n, adj, seq, info):
    """devuelve lista de violaciones"""
    viol = []
    crt = {}; pck = {}
    for i, v in enumerate(seq):
        if v in crt: pck[v] = i
        else: crt[v] = i
    sinks = set(info["sinks"])
    cps = [(u, w, x, crt[y], y) for (u, w, x, y) in info["couplings"]]

    def ou(v, i):
        return sorted((z for z in adj[v] if crt[z] > crt[v] and crt[z] < i and pck[z] >= i), key=lambda z: crt[z])

    def live(i):
        return [c for c in cps if c[3] < i and pck[c[1]] >= i]

    for (u, w, x, s, y) in cps:
        if y in sinks: viol.append(("a-sink-start", u, w, x, y))
        if not (pck[w] < pck[x] < pck[y]): viol.append(("a-order", u, w, x, y))
        for i in range(s + 1, pck[w] + 1):
            if set(ou(u, i)) != {w, x, y}: viol.append(("a-ou", u, w, x, y, i))
        if ou(x, s): viol.append(("d-start", u, w, x, y))
        if {u, w, x, y} & sinks: viol.append(("b-role", u, w, x, y))
    for i in range(2 * n + 1):
        L = live(i)
        part = {}
        for (u, w, x, s, y) in L:
            part.setdefault(x, set()).add(w)
            if x in sinks or w in sinks: viol.append(("b-bound", x, w, i))
            if any(c[2] == u for c in L): viol.append(("e", u, w, x, i))
        for x, ws in part.items():
            if len(ws) > 1: viol.append(("c", x, ws, i))
            if len(ou(x, i)) > 1: viol.append(("d-bound", x, i))
    # Lema 9.13
    for r in range(n):
        keep = [v for v in range(n) if v != r]
        ren = {v: k for k, v in enumerate(keep)}
        adj2 = [set(ren[z] for z in adj[v] if z != r) for v in keep]
        seq2 = [ren[v] for v in seq if v != r]
        if not kcheck.check(n - 1, adj2, seq2)[0]:
            viol.append(("9.13", r))
    # Prop 9.15(b) / 10.6(c): orden de creacion admisible
    order = sorted(range(n), key=lambda v: crt[v])
    if not admissible_order_ok(n, adj, order):
        viol.append(("9.15b",))
    return viol


def s1_moves(n, adj, crt, picked):
    moves = []
    for v in range(n):
        if v not in crt:
            if not any(u in picked for u in adj[v]):
                moves.append(v)
        elif v not in picked:
            if all(u in crt for u in adj[v]) and all(u in picked for u in adj[v] if crt[u] > crt[v]):
                moves.append(v)
    return moves


def exh(g, cap=3_000_000):
    n, adj = kcheck.g6_decode(g)
    res = {"seqs": 0, "valid": 0, "withc": 0, "viol": [], "capped": False}
    seq = []; crt = {}; picked = set()

    def rec():
        if res["seqs"] >= cap:
            res["capped"] = True; return
        if len(seq) == 2 * n:
            res["seqs"] += 1
            ok, info = kcheck.check(n, adj, seq)
            if ok:
                res["valid"] += 1
                if info["couplings"]: res["withc"] += 1
                v = lemma_items(n, adj, seq, info)
                if v: res["viol"].append((g, list(seq), v[:3]))
            return
        for v in s1_moves(n, adj, crt, picked):
            if v not in crt:
                crt[v] = len(seq); seq.append(v); rec(); seq.pop(); del crt[v]
            else:
                picked.add(v); seq.append(v); rec(); seq.pop(); picked.discard(v)
    rec()
    return g, res


def rnd(args):
    g, K, seed = args
    from diff_test import rand_s1
    rng = random.Random(seed)
    n, adj = kcheck.g6_decode(g)
    res = {"seqs": 0, "valid": 0, "withc": 0, "viol": [], "capped": False}
    for _ in range(K):
        s = rand_s1(n, adj, rng)
        res["seqs"] += 1
        ok, info = kcheck.check(n, adj, s)
        if ok:
            res["valid"] += 1
            if info["couplings"]:
                res["withc"] += 1
                v = lemma_items(n, adj, s, info)
                if v: res["viol"].append((g, s, v[:3]))
    return g, res


if __name__ == "__main__":
    graphs = [l.split()[0] for l in sys.stdin if l.strip() and not l.startswith('#')]
    tot = {"seqs": 0, "valid": 0, "withc": 0, "viol": 0, "capped": 0}
    with Pool(3) as p:
        if sys.argv[1] == "exh":
            it = p.imap_unordered(exh, graphs)
        else:
            K = int(sys.argv[2])
            it = p.imap_unordered(rnd, [(g, K, i) for i, g in enumerate(graphs)])
        for g, r in it:
            for k in ("seqs", "valid", "withc"): tot[k] += r[k]
            tot["viol"] += len(r["viol"]); tot["capped"] += r["capped"]
            for v in r["viol"][:2]: print("VIOL", v)
    print(sys.argv[1:], tot)
