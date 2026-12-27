from literal import *
import sys,random,collections,subprocess
sys.path.insert(0,str(D.parent/'scripts'))
import couplings,admissible
random.seed(597)
count=collections.Counter()
def verify(g,W,kind):
    dt={}
    truth=literal(g,W,detail=dt)
    adj=[sum(1<<v for v in ns) for ns in g]
    compact=''.join(dig[v] for v in W)
    e,info=couplings.check(len(g),adj,couplings.from_compact(compact))
    assert truth==(e is None),(encode(g),W,truth,e)
    if truth:
        assert sorted(info[0])==sorted(dt['links']) and set(info[1])==dt['sinks']
        audit(g,W)
    order=list(dict.fromkeys(W))
    ok=legal(g,order)
    assert (admissible.admissible(len(g),adj,order) is None)==ok
    count[kind,truth]+=1
known=dict(rows('couplings_14'))
for s,w in known.items():
    if w=='NONE':continue
    g=decode(s);W=word(w)
    verify(g,W,'given')
    for j in range(len(W)-1):
        m=W.copy();m[j],m[j+1]=m[j+1],m[j]
        if m!=W:verify(g,m,'swap')
    for v in range(len(g)):
        i=max(i for i,x in enumerate(W) if x==v)
        for j in range(W.index(v)+1,len(W)):
            if j==i:continue
            m=W.copy();m.insert(j,m.pop(i));verify(g,m,'move pick')
    for _ in range(10):
        u,v=random.sample(range(len(g)),2)
        g[u]^={v};g[v]^={u}
        verify(g,W,'edge flip')
        g[u]^={v};g[v]^={u}
print('mutations',count,flush=True)
for _ in range(50000):
    n=random.randrange(3,10)
    W=list(range(n))*2;random.shuffle(W)
    if _%2:
        first=list(range(n));random.shuffle(first)
        W=first+first[::-1]
    g=graph(n,[e for e in it.combinations(range(n),2) if random.random()<.30])
    verify(g,W,'random')
for s,w,t in map(str.split,open('positives.out')):
    assert (w=='UNSAT')==(known[s]=='NONE')
    if w!='UNSAT':verify(decode(s),word(w),'sat')
assert {s for s,w,t in map(str.split,open('simple.out')) if w=='UNSAT'}==set(known)
assert {s for s,w,t in map(str.split,open('bad2.out')) if w=='UNSAT'}==set(open('bad.g6').read().split())
print('final',count,'total',sum(count.values()))
