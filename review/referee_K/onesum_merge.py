import sys,random,subprocess; sys.path.insert(0,'.')
import kcheck,kadm
gs=open('g_tc7.g6').read().split()+open('g_tc8.g6').read().split()+open('g_t6.g6').read().split()
out=subprocess.run(['./admissible'],input='\n'.join(gs)+'\n',capture_output=True,text=True).stdout.split('\n')
pool=[]
for l in out:
    w=l.split()
    if len(w)==4 and w[1]=='admissible':
        n,adj=kcheck.g6_decode(w[0]); order=kcheck.word_to_seq(w[3])
        assert kadm.admissible_order_ok(n,adj,order)
        pool.append((n,adj,order))
rng=random.Random(9); tests=fails=0
for _ in range(20000):
    (n1,a1,o1),(n2,a2,o2)=rng.choice(pool),rng.choice(pool)
    # random relabel/order kept; choose gluing vertices
    v1=rng.randrange(n1); v2=rng.randrange(n2)
    # vertices of H: H1 as 0..n1-1, H2 vertices mapped: v2->v1, others -> n1+...
    mp={}; k=n1
    for x in range(n2):
        if x==v2: mp[x]=v1
        else: mp[x]=k; k+=1
    N=k; adj=[set() for _ in range(N)]
    for x in range(n1):
        for y in a1[x]: adj[x].add(y)
    for x in range(n2):
        for y in a2[x]: adj[mp[x]].add(mp[y])
    p1=o1.index(v1); p2=o2.index(v2)
    A=o1[p1+1:]; Bq=[mp[x] for x in o2[p2+1:]]; M=[]
    while A or Bq:
        if A and (not Bq or rng.random()<0.5): M.append(A.pop(0))
        else: M.append(Bq.pop(0))
    order=o1[:p1]+[mp[x] for x in o2[:p2]]+[v1]+M
    assert sorted(order)==list(range(N))
    tests+=1
    if not kadm.admissible_order_ok(N,adj,order): fails+=1; print("FAIL")
print("pool",len(pool),"one-sum tests",tests,"failures",fails)
