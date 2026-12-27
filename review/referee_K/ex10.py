import sys,itertools; sys.path.insert(0,'.')
import kcheck,kadm
names="u a b c p q r a1 b1 c1".split(); I={s:i for i,s in enumerate(names)}
arcs="u>a u>b u>c a>p a>q a>a1 b>p b>r b>b1 c>q c>r c>c1 a1>r b1>q c1>p".split()
n=10; out=[set() for _ in range(n)]; adj=[set() for _ in range(n)]
for t in arcs:
    x,y=t.split('>'); out[I[x]].add(I[y]); adj[I[x]].add(I[y]); adj[I[y]].add(I[x])
print("edges",sum(len(a) for a in adj)//2)
print("hasse_notd",kadm.hasse_notd(n,out)[0])
# todas las extensiones lineales
ext=adm=0
for perm in itertools.permutations(range(n)):
    pos={v:i for i,v in enumerate(perm)}
    if all(pos[x]<pos[y] for x in range(n) for y in out[x]):
        ext+=1
        if kadm.admissible_order_ok(n,adj,list(perm)): adm+=1
print("linear extensions",ext,"admissible",adm)
g=kcheck.g6_encode(n,adj); print("g6",g)
