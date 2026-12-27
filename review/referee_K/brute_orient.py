import sys; sys.path.insert(0,'.')
import kcheck, kadm, random
def brute(g):
    n,adj=kcheck.g6_decode(g)
    E=[(i,j) for i in range(n) for j in adj[i] if i<j]
    h=t=0
    for mask in range(1<<len(E)):
        out=[set() for _ in range(n)]
        for k,(a,b) in enumerate(E):
            if mask>>k&1: out[a].add(b)
            else: out[b].add(a)
        ok,why=kadm.hasse_notd(n,out)
        if ok: h+=1; t+=1
        elif why=="tripledpiamond": h+=1
    return g,len(E),t,h
gs=[l.strip() for l in sys.stdin if l.strip()]
for g in gs:
    g,m,t,h=brute(g); print("%s m=%d notd=%d cover=%d"%(g,m,t,h))
