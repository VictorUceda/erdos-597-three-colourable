"""Interval test, independent of the search and of the source programs."""
import itertools as it
from pathlib import Path
D=Path('../../data')
dig='0123456789abcdefghijklmnopqrstuvwxyz'
def rows(name):
    for line in (D/(name+'.txt')).read_text().splitlines():
        if line.strip() and not line.startswith('#'):yield line.split()
def graph(n,E):
    G=[set() for _ in range(n)]
    for v,w in E:G[v].add(w);G[w].add(v)
    return G
def decode(s):
    bits=''.join(format(ord(x)-63,'06b') for x in s[1:])
    n=ord(s[0])-63
    return graph(n,((u,v) for b,(u,v) in zip(bits,((u,v) for v in range(n) for u in range(v))) if b=='1'))
def encode(g):
    bits=''.join(str(int(u in g[v])) for v in range(len(g)) for u in range(v))
    bits+='0'*(-len(bits)%6)
    return chr(len(g)+63)+''.join(chr(63+int(bits[i:i+6],2)) for i in range(0,len(bits),6))
def word(s):return [int(c,36) for c in s]
def literal(g,W,C=True,detail=None):
    if sorted(W)!=sorted(list(range(len(g)))*2):return False
    birth={v:j for j,v in reversed(list(enumerate(W)))}
    pick={v:j for j,v in enumerate(W)}
    order=sorted(birth,key=birth.get)
    if any(pick[v]<pick[w] for v in order for w in g[v] if birth[v]<birth[w]):return False
    def O(u,t):return sorted((v for v in g[u] if birth[u]<birth[v]<t<pick[v]),key=birth.get)
    L={y:{u:O(u,birth[y]) for u in g[y] if birth[u]<birth[y]} for y in order}
    links=[(u,*a,y) for y in order for u,a in L[y].items() if len(a)==2]
    def active(t):return [(u,w,x,y) for u,w,x,y in links if birth[y]<t<=pick[w]]
    sinks=set()
    for y in order:
        t=birth[y];old=active(t)
        B={x for u,w,x,r in old}
        if any(O(w,t) for a in L[y].values() for w in a):return False
        normal=True
        for u,a in L[y].items():
            if len(a)>2:return False
            if any(pick[w]>pick[y] for w in a):normal=False
            if a and (a[0] in B or u in B):normal=False
            if len(a)==2 and any(w!=a[0] and x==a[1] for _,w,x,_ in old):normal=False
        pairs=[a for a in L[y].values() if len(a)==2]
        if any(x==h or (x==k and h!=w) for w,x in pairs for h,k in pairs):normal=False
        if not normal:
            sinks.add(y)
            mids=[w for a in L[y].values() for w in a]
            if pick[y]!=t+1 or g[y]!=L[y].keys() or pairs:return False
            if (g[y]&B or set(mids)&(g[y]|B) or len(mids)!=len(set(mids))):return False
    violations=[(z,x) for z in order for _,w,x,y in active(pick[z]) if z in g[x]]
    if detail is not None:detail.update(sinks=sinks,links=links,violations=violations)
    return not C or not violations
def legal(g,order):
    if sorted(order)!=list(range(len(g))):return False
    rank={v:i for i,v in enumerate(order)}
    up=[{v for v in g[u] if rank[u]<rank[v]} for u in range(len(g))]
    reach={}
    for u in reversed(order):
        far=set().union(*(reach[a] for a in up[u]))
        if up[u]&far:return False
        reach[u]=up[u]|far
        for a,b in it.combinations(up[u],2):
            for z in up[a]&up[b]:
                if any(max(rank[a],rank[b])<rank[c]<rank[z] for c in up[u]):return False
    return True
def audit(g,W,delete=False):
    dt={};assert literal(g,W,detail=dt),(encode(g),W)
    order=list(dict.fromkeys(W));assert legal(g,order)
    links=dt['links'];B=dt['sinks']
    p={v:i for i,v in enumerate(W)}
    c={v:W.index(v) for v in order}
    for u,w,x,y in links:
        assert not B.intersection([u,w,x,y]) and p[w]<p[x]<p[y]
        for t in range(c[y]+1,p[w]+1):
            o=lambda a:{v for v in g[a] if c[a]<c[v]<t<=p[v]}
            assert o(u)=={w,x,y} and len(o(x))<=1 and (t>c[y]+1 or not o(x))
            for i,h,v,j in links:
                if c[j]<t<=p[h]:assert v!=u and (x!=v or w==h)
    if delete:
        for v in order:
            h=lambda a:a-(a>v)
            G=[{h(x) for x in g[u] if x!=v} for u in range(len(g)) if u!=v]
            assert literal(G,[h(x) for x in W if x!=v])
    return dt
if __name__=='__main__':
    theta=graph(6,[(0,1),(0,2),(0,3),(1,5),(3,5),(2,4),(4,5)])
    And=decode(next(s for s,t,*_ in rows('no_schedule_11') if t=='cover'))
    for g,s in [(theta,'012345514230'),(And,'01234588996aa456770123'),(graph(4,[(0,1),(0,2),(1,3)]),'01233120')]:
        dt={}
        print(encode(g),s,literal(g,word(s)),literal(g,word(s),False,dt),dt,legal(g,list(dict.fromkeys(word(s)))))
    import collections
    stats=collections.Counter()
    for s,w in rows('couplings_14'):
        if w=='NONE':continue
        g=decode(s);assert encode(g)==s
        dt=audit(g,word(w),True)
        stats[len(dt['links']),len(dt['sinks'])]+=1
    print(sum(stats.values()),stats)
    for s,m,k,w in rows('open_14'):assert legal(decode(s),word(w))
    print('open orders OK')
