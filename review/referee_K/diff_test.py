#!/usr/bin/env python3
"""Differential test: kcheck.check (referee K) against scripts/couplings.py check.
Mode 'mut': mutations of the 758 valid sequences.  Mode 'rand N': random sequences that
respect (S1) for triangle-free graphs (read from stdin in graph6)."""
import sys, random, os
sys.dont_write_bytecode = True
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "scripts"))
import kcheck
import couplings
from multiprocessing import Pool


def to_bits(adj):
    return [sum(1 << j for j in a) for a in adj]


def events_of(seq):
    seen = set(); ev = []
    for v in seq:
        ev.append(('p' if v in seen else 'c', v)); seen.add(v)
    return ev


def both(n, adj, bits, seq):
    a = kcheck.check(n, adj, seq)[0]
    err, _ = couplings.check(n, bits, events_of(seq))
    return a, err is None


def mutate(seq, rng):
    s = list(seq)
    k = rng.randrange(4)
    L = len(s)
    if k == 0:   # intercambiar dos eventos adyacentes
        i = rng.randrange(L - 1); s[i], s[i + 1] = s[i + 1], s[i]
    elif k == 1:  # mover un pick antes o despues
        v = rng.choice(s)
        idx = [i for i, x in enumerate(s) if x == v][1]
        x = s.pop(idx)
        j = rng.randrange(L)
        s.insert(j, x)
    elif k == 2:  # intercambiar dos vertices (renombrar en la palabra)
        a, b = rng.sample(sorted(set(s)), 2)
        s = [b if x == a else a if x == b else x for x in s]
    else:  # dos mutaciones adyacentes
        for _ in range(2):
            i = rng.randrange(L - 1); s[i], s[i + 1] = s[i + 1], s[i]
    return s


def job_mut(args):
    seed, items, reps = args
    rng = random.Random(seed)
    stats = [0, 0, 0]   # total, ambos validos, desacuerdos
    dis = []
    for g, w in items:
        n, adj = kcheck.g6_decode(g); bits = to_bits(adj)
        base = kcheck.word_to_seq(w)
        for _ in range(reps):
            s = mutate(base, rng)
            a, b = both(n, adj, bits, s)
            stats[0] += 1
            if a and b: stats[1] += 1
            if a != b:
                stats[2] += 1; dis.append((g, s, a, b))
    return stats, dis


def rand_s1(n, adj, rng):
    while True:
        crt = {}; picked = set(); seq = []
        ok = True
        while len(seq) < 2 * n:
            moves = []
            for v in range(n):
                if v not in crt:
                    if not any(u in picked for u in adj[v]):
                        moves.append(v)
                elif v not in picked:
                    if all(u in crt for u in adj[v]) and all(u in picked for u in adj[v] if crt[u] > crt[v]):
                        moves.append(v)
            if not moves:
                ok = False; break
            v = rng.choice(moves)
            if v not in crt: crt[v] = len(seq)
            else: picked.add(v)
            seq.append(v)
        if ok:
            return seq


def job_rand(args):
    seed, graphs, reps = args
    rng = random.Random(seed)
    stats = [0, 0, 0]; dis = []
    for g in graphs:
        n, adj = kcheck.g6_decode(g); bits = to_bits(adj)
        for _ in range(reps):
            s = rand_s1(n, adj, rng)
            a, b = both(n, adj, bits, s)
            stats[0] += 1
            if a and b: stats[1] += 1
            if a != b:
                stats[2] += 1; dis.append((g, s, a, b))
    return stats, dis


def main():
    mode = sys.argv[1]
    if mode == "mut":
        reps = int(sys.argv[2])
        items = []
        for line in open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "data", "couplings_14.txt")):
            if line.startswith('#'): continue
            g, w = line.split()[:2]
            if w != "NONE": items.append((g, w))
        chunks = [(i, items[i::12], reps) for i in range(12)]
        f = job_mut
    else:
        reps = int(sys.argv[2])
        graphs = [l.strip() for l in sys.stdin if l.strip()]
        chunks = [(100 + i, graphs[i::12], reps) for i in range(12)]
        f = job_rand
    tot = [0, 0, 0]; alld = []
    with Pool(3) as p:
        for st, d in p.imap_unordered(f, chunks):
            for i in range(3): tot[i] += st[i]
            alld += d
    print(mode, "total", tot[0], "valid_in_both", tot[1], "disagreements", tot[2])
    for d in alld[:20]:
        print("DIS", d)


if __name__ == "__main__":
    main()
