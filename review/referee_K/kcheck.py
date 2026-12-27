#!/usr/bin/env python3
"""Independent checker (referee K) for "schedule with sinks and couplings", written ONLY
from the text of PROOF.md (the definition in Section 9), without reading couplings.py.

Interpretation (every choice is documented in REPORT_K.md):
 * "at the creation of y" / "at the pick of v" = the moment just before the event.
 * a coupling (u,w,x) starts at the creation of y if a lower neighbour u of y has
   EXACTLY two open upper neighbours w (created first) and x.
 * live: after the creation of y and until the pick of w inclusive (just before the pick of w
   it is live; afterwards it is not).
 * (C) is tested at ALL picks (those of sinks too).
"""
import sys
from itertools import permutations

B36 = "0123456789abcdefghijklmnopqrstuvwxyz"


def g6_decode(s):
    s = s.strip()
    data = [ord(c) - 63 for c in s]
    if data[0] == 63:
        raise ValueError("n>62 no soportado")
    n = data[0]
    bits = []
    for d in data[1:]:
        for k in range(5, -1, -1):
            bits.append((d >> k) & 1)
    adj = [set() for _ in range(n)]
    idx = 0
    for j in range(1, n):
        for i in range(j):
            if bits[idx]:
                adj[i].add(j)
                adj[j].add(i)
            idx += 1
    return n, adj


def g6_encode(n, adj):
    bits = []
    for j in range(1, n):
        for i in range(j):
            bits.append(1 if j in adj[i] else 0)
    while len(bits) % 6:
        bits.append(0)
    out = chr(n + 63)
    for k in range(0, len(bits), 6):
        v = 0
        for b in bits[k:k + 6]:
            v = 2 * v + b
        out += chr(v + 63)
    return out


def word_to_seq(word):
    return [B36.index(c) for c in word]


def check(n, adj, seq, want_info=False, collectC=None):
    """Devuelve (True, info) o (False, motivo)."""
    if len(seq) != 2 * n:
        return False, "longitud"
    crt = [-1] * n
    pck = [-1] * n
    for i, v in enumerate(seq):
        if not (0 <= v < n):
            return False, "vertice fuera de rango"
        if crt[v] < 0:
            crt[v] = i
        elif pck[v] < 0:
            pck[v] = i
        else:
            return False, "vertice tres veces"
    if min(pck) < 0:
        return False, "vertice no repetido"
    # (S1)
    for a in range(n):
        for b in adj[a]:
            if crt[a] < crt[b] and not (pck[b] < pck[a]):
                return False, "S1 %d-%d" % (a, b)
    couplings = []   # (u, w, x, start_index)
    sinks = []

    def is_open(v, i):  # en el momento justo antes del evento i
        return crt[v] < i and pck[v] > i - 1 and not (pck[v] < i)

    def ou(v, i):   # vecinos superiores abiertos de v justo antes del evento i
        return sorted((z for z in adj[v] if crt[z] > crt[v] and crt[z] < i and pck[z] >= i),
                      key=lambda z: crt[z])

    def live(i):
        return [c for c in couplings if c[3] < i and pck[c[1]] >= i]

    def bound_partners(i):
        bp = {}
        for (u, w, x, s) in live(i):
            bp.setdefault(x, set()).add(w)
        return bp

    for i, v in enumerate(seq):
        if crt[v] == i:
            y = v
            bp = bound_partners(i)
            lower = [u for u in adj[y] if crt[u] < i]
            # (S2+)
            s2 = True
            why2 = ""
            starting = []
            for u in lower:
                o = ou(u, i)
                if len(o) > 2:
                    s2 = False; why2 = "a"; break
                bad = False
                for z in o:
                    if ou(z, i) or not (pck[z] < pck[y]):
                        bad = True
                if bad:
                    s2 = False; why2 = "b"; break
                if len(o) == 1 and o[0] in bp:
                    s2 = False; why2 = "c1"; break
                if len(o) == 2:
                    w, x = o
                    if w in bp:
                        s2 = False; why2 = "c2w"; break
                    if x in bp and bp[x] != {w}:
                        s2 = False; why2 = "c2x"; break
                    starting.append((u, w, x))
                if u in bp and o:
                    s2 = False; why2 = "d"; break
            if s2:
                for (u, w, x) in starting:
                    for (u2, w2, x2) in starting:
                        if x == w2 or (x == x2 and w != w2):
                            s2 = False; why2 = "e"
            if s2:
                for (u, w, x) in starting:
                    couplings.append((u, w, x, i))
                continue
            # (S3+)
            ok3 = True
            if len(lower) != len(adj[y]):
                ok3 = False
            elif pck[y] != i + 1:
                ok3 = False
            else:
                ws = []
                for u in adj[y]:
                    o = ou(u, i)
                    if len(o) > 1:
                        ok3 = False; break
                    if u in bp:
                        ok3 = False; break
                    if o:
                        wu = o[0]
                        if ou(wu, i) or wu in adj[y] or wu in bp or wu in ws:
                            ok3 = False; break
                        ws.append(wu)
            if not ok3:
                return False, "creacion de %d: S2+ falla (%s) y S3+ falla" % (y, why2)
            sinks.append(y)
        else:
            bp = bound_partners(i)
            for z in adj[v]:
                if z in bp:
                    if collectC is not None:
                        collectC.append((v, z, sorted(bp[z]))); continue
                    return False, "C en pick de %d (vecino %d ligado)" % (v, z)
    info = {"sinks": sinks, "couplings": [(u, w, x, seq[s]) for (u, w, x, s) in couplings]}
    return True, info


def main():
    mode = sys.argv[1] if len(sys.argv) > 1 else "check"
    if mode == "check":
        tot = ok = none = bad = 0
        for line in sys.stdin:
            if not line.strip() or line.startswith('#'):
                continue
            g, w = line.split()[:2]
            tot += 1
            if w == "NONE":
                none += 1; continue
            n, adj = g6_decode(g)
            r, info = check(n, adj, word_to_seq(w))
            if r:
                ok += 1
            else:
                bad += 1
                print("INVALID", g, w, info)
        print("lines", tot, "valid", ok, "NONE", none, "invalid", bad)


if __name__ == "__main__":
    main()
