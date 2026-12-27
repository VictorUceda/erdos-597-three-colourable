import sys; sys.path.insert(0,'.')
import kcheck
def triangle_free(n,adj):
    return all(not (adj[a]&adj[b]) for a in range(n) for b in adj[a])
def connected(n,adj,removed=-1):
    vs=[v for v in range(n) if v!=removed]
    if not vs: return True
    seen={vs[0]}; st=[vs[0]]
    while st:
        v=st.pop()
        for z in adj[v]:
            if z!=removed and z not in seen: seen.add(z); st.append(z)
    return len(seen)==len(vs)
def biconnected(n,adj):
    return n>=3 and connected(n,adj) and all(connected(n,adj,r) for r in range(n))
def chromatic(n,adj):
    order=sorted(range(n),key=lambda v:-len(adj[v]))
    for k in range(1,n+1):
        col={}
        def rec(i):
            if i==n: return True
            v=order[i]
            used={col[z] for z in adj[v] if z in col}
            for c in range(k):
                if c not in used:
                    col[v]=c
                    if rec(i+1): return True
                    del col[v]
            return False
        if rec(0): return k
if __name__=="__main__":
    from collections import Counter
    C=Counter()
    for l in sys.stdin:
        if not l.strip() or l[0]=='#': continue
        g=l.split()[0]; n,adj=kcheck.g6_decode(g)
        C[(n,triangle_free(n,adj),biconnected(n,adj))]+=1
    print(dict(C))
