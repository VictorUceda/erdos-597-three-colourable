from literal import *
from collections import Counter
import sys
def topo(P):
    seen=set()
    res=[]
    while len(seen)<len(P):
        for v in range(len(P)):
            if v not in seen and P[v]<=seen:
                res.append(v);seen.add(v);break
        else:return None
    return res
def extensions(up):
    n=len(up)
    pre=[set() for _ in up]
    for v in range(n):
        for w in up[v]:pre[w].add(v)
    rules=set()
    for N in up:
        for a,b in it.combinations(sorted(N),2):
            for z in up[a]&up[b]:
                for c in N-{a,b,z}:rules.add((a,b,c,z))
    def solve():
        W=topo(pre)
        if W is None:return
        r={v:i for i,v in enumerate(W)}
        for a,b,c,z in rules:
            if max(r[a],r[b])<r[c]<r[z]:
                for u,v in [(c,a),(c,b),(z,c)]:
                    pre[v].add(u)
                    opt=solve()
                    pre[v].remove(u)
                    if opt is not None:return opt
                return
        return W
    return solve()
def inspect(up):
    order=topo([{j for j in range(len(up)) if i in up[j]} for i in range(len(up))])
    assert order
    reach={}
    for v in reversed(order):
        U=up[v]
        far=set().union(*(reach[w] for w in U))
        assert not far&U
        reach[v]=U|far
        for z in far:assert sum(z in up[x] for x in U)<=2
    return any(reach[a]&reach[b] and reach[a]&reach[c] and reach[b]&reach[c] for U in up for a,b,c in it.combinations(U,3))
def example():
    # labels u a b c a' b' c' p q r
    up=[{1,2,3},{4,7,8},{5,7,9},{6,8,9},{9},{8},{7},set(),set(),set()]
    assert inspect(up) and extensions(up) is None
    g=graph(10,[(i,v) for i,U in enumerate(up) for v in U])
    total=good=0
    for p in it.permutations(range(1,10)):
        if all(p.index(i)<p.index(j) for i in range(1,7) for j in up[i]):
            total+=1;good+=legal(g,[0,*p])
    print("10v example",encode(g),total,good)
def analyze(file,full):
    counter=Counter();opened={s:(int(m),int(k)) for s,m,k,_ in rows('open_14')}
    if full:adm={s:(int(k),int(a)) for s,_,k,a in map(str.split,open('adm.out'))}
    for line in open(file):
        s,m,*arcs,k=line.split();m=int(m);k=int(k)
        assert k==len(set(arcs))==len(arcs)>0
        g=decode(s)
        assert sum(map(len,g))==2*m
        linked=passed=0
        counter['graphs']+=1
        for A in arcs:
            up=[set() for _ in g]
            for i,j in zip(word(A[0::2]),word(A[1::2])):up[i].add(j)
            if full:
                assert all(up[i]<=g[i] and all(i not in up[j] for j in up[i]) for i in range(len(g)))
                assert sum(map(len,up))==m
                linked+=bool(inspect(up))
            W=extensions(up)
            if W is not None:
                assert legal(g,W)
                passed+=1
                if not full:break
        assert passed
        if full:
            assert adm[s]==(k,passed)
            counter['linked graphs']+=linked==k
            counter['linked']+=linked;counter['extensions']+=passed;counter['orientations']+=k
            if s in opened:
                assert opened[s]==(m,k) and k==passed
                print('open',s,m,k,linked)
    print(file,counter)
if __name__=='__main__':
    example();analyze('arcs.out',True);analyze('extarcs.out',False)
