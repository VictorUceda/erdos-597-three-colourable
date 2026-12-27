import sys; sys.path.insert(0,'.')
import kcheck
for g in open('all769.g6').read().split():
    n,adj=kcheck.g6_decode(g)
    # conjuntos independientes de tamano >= 2
    res=[]
    def rec(i,S,forb):
        if i==n:
            if len(S)>=2: res.append(list(S))
            return
        rec(i+1,S,forb)
        if i not in forb:
            S.append(i); rec(i+1,S,forb|adj[i]); S.pop()
    rec(0,[],set())
    for S in res:
        a2=[set(a) for a in adj]+[set(S)]
        for v in S: a2[v].add(n)
        print(kcheck.g6_encode(n+1,a2))
