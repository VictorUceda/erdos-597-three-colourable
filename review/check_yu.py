# Finite sanity checks for Report N.  The "uncountable" sides are replaced by finite sets.
# Usage: python3 check_yu.py [directory containing couplings_14.txt and open_14.txt]
import sys, itertools
from collections import defaultdict

class G:
    def __init__(s): s.adj=defaultdict(set); s.n=0; s.col={}; s.kinds=defaultdict(list)
    def v(s,c=None):
        i=s.n; s.n+=1; s.adj[i]; s.col[i]=c; return i
    def e(s,u,w,kind=''):
        assert u!=w; s.adj[u].add(w); s.adj[w].add(u); s.kinds[kind].append((u,w))
    def edges(s): return [(u,w) for u in s.adj for w in s.adj[u] if u<w]
def improper(g): return [(u,w) for u,w in g.edges() if g.col[u]==g.col[w]]
def has_K4(g):
    for u,w in g.edges():
        c=g.adj[u]&g.adj[w]
        if any(g.adj[z]&c for z in c): return True
    return False
def has_octahedron(g):               # not necessarily induced K_{2,2,2}
    for u in g.adj:
        second=set().union(*[g.adj[w] for w in g.adj[u]]) if g.adj[u] else set()
        for v in second:
            if v<=u: continue
            c=g.adj[u]&g.adj[v]
            if len(c)<4: continue
            for a,b in itertools.combinations(c,2):
                if len((g.adj[a]&g.adj[b]&c))>=2: return True
    return False
def bipartite(adj,drop=()):
    col={}
    for r in adj:
        if r in col or r in drop: continue
        col[r]=0; st=[r]
        while st:
            u=st.pop()
            for w in adj[u]:
                if w in drop: continue
                if w not in col: col[w]=1-col[u]; st.append(w)
                elif col[w]==col[u]: return False
    return True
def colourings(adj,k):
    V=list(adj); out=0; c={}
    def rec(i):
        nonlocal out
        if out: return
        if i==len(V): out=1; return
        for x in range(k):
            if all(c.get(w)!=x for w in adj[V[i]]):
                c[V[i]]=x; rec(i+1); c.pop(V[i],None)
    rec(0); return bool(out)
def contains(g,h,order):              # subgraph embedding, backtracking
    m={}
    def rec(i):
        if i==len(order): return True
        x=order[i]; nb=[m[y] for y in h[x] if y in m]
        cand=set.intersection(*[g.adj[z] for z in nb]) if nb else set(g.adj)
        for z in cand:
            if z not in m.values():
                m[x]=z
                if rec(i+1): return True
                del m[x]
        return False
    return rec(0)

# T+ as in yu2.tex, coloured as in PROOF.md
def Tplus(M,N,copies,gadgets):
    g=G(); x=g.v(0)
    for m in range(1,M+1):
        for _ in range(copies):
            A=[g.v(1) for _ in range(m)]; B=[g.v(2) for _ in range(N)]
            for u in A:
                g.e(x,u,'x-finite side')
                for w in B: g.e(u,w,'base of T')
            for w in B: g.e(x,w,'x-large side')
        for _ in range(gadgets):
            ends=[]
            for (fin,big) in ((2,0),(0,2)):
                a=g.v(1); g.e(x,a,'x-cone vertex')
                A=[g.v(fin) for _ in range(m)]; B=[g.v(big) for _ in range(N)]
                for u in A:
                    g.e(a,u,'cone vertex-finite side')
                    for w in B: g.e(u,w,'base of gadget')
                for w in B: g.e(a,w,'cone vertex-large side')
                ends.append(B[0])
            g.e(ends[0],ends[1],'pq')
    return g
t=Tplus(3,5,2,2)
print('T+ truncated:',t.n,'vertices; edge kinds:',{k:len(v) for k,v in t.kinds.items()})
print('  edges with equal colours:',len(improper(t)),' K4:',has_K4(t),' octahedron:',has_octahedron(t))
# the seven-vertex graph
h=defaultdict(set)
for u,w in ['xa','ap','pq','qb','bx','ua','up','vq','vb']: h[u].add(w); h[w].add(u)
print('7-vertex graph: 2-colourable',colourings(h,2),' 3-colourable',colourings(h,3),
      ' bipartite after one deletion',any(bipartite(h,(z,)) for z in h),
      ' after deleting a,b',bipartite(h,('a','b')),' contained in T+:',contains(t,h,list('xapqbuv')))

# F_r as in yu3.tex, truncated: H_k has a_0..a_{k-1} and B_0..B_{k-1} of size N
def F(g,root,r,k,N,copies,cones):
    c=g.col[root]; o=[z for z in range(3) if z!=c]
    for b in range(r):
        for _ in range(copies):
            A=[g.v(o[0]) for _ in range(k)]; B=[[g.v(o[1]) for _ in range(N)] for _ in range(k)]
            for i in range(k):
                for n in range(i,k):
                    for w in B[n]: g.e(A[i],w)
            vs=A+[w for bb in B for w in bb]
            cones.append((root,vs))
            for w in vs: g.e(root,w)
            for w in vs: F(g,w,b,k,N,copies,cones)
f=G(); cones=[]; F(f,f.v(0),3,3,2,1,cones)
print('F_3 truncated:',f.n,'vertices; edges with equal colours:',len(improper(f)),' K4:',has_K4(f),' octahedron:',has_octahedron(f))
tt=defaultdict(set)                    # two disjoint triangles joined by an edge
for u,w in ['ab','bc','ca','ad','de','ef','fd']: tt[u].add(w); tt[w].add(u)
print('  two triangles joined by an edge in F_3:',contains(f,tt,list('abcdef')),
      ' bipartite after one deletion:',any(bipartite(tt,(z,)) for z in tt))
f1=G(); cs=[]; F(f1,f1.v(0),1,3,3,3,cs)
kk=defaultdict(set)                    # K_{1,3,3} inside F_1
for i in range(3):
    kk['r'].add('p%d'%i); kk['p%d'%i].add('r'); kk['r'].add('q%d'%i); kk['q%d'%i].add('r')
    for j in range(3): kk['p%d'%i].add('q%d'%j); kk['q%d'%j].add('p%d'%i)
print('  K_{1,3,3} in F_1:',contains(f1,kk,['r']+['p%d'%i for i in range(3)]+['q%d'%i for i in range(3)]))
d=defaultdict(set)                     # two copies of K4-e glued at a vertex of degree 2
for u,w in ['ca','cb','ab','ae','be','cf','cg','fg','fh','gh']: d[u].add(w); d[w].add(u)
print('  one-sum of two K4-e at degree-2 vertices in F_3:',contains(f,d,list('cabefgh')))

# task 6
if len(sys.argv)>1:
    D=sys.argv[1]
    none=[l.rstrip('\n').split(' ')[0] for l in open(D+'/couplings_14.txt') if l.rstrip('\n').endswith(' NONE')]
    op=[l.split() for l in open(D+'/open_14.txt') if not l.startswith('#')]
    def edges(s):
        b=''.join(format(ord(ch)-63,'06b') for ch in s[1:]); return b.count('1'), ord(s[0])-63
    print('NONE lines:',len(none),' same strings, same order as open_14.txt:',none==[o[0] for o in op])
    print('  14 vertices and the stated number of edges:',all(edges(o[0])==(int(o[1]),14) for o in op))
