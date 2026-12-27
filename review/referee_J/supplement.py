from census import *
from collections import Counter
import sys
sys.path.insert(0,str(D.parent/'scripts'))
import couplings,admissible
from interactions import cases
for name,E,s in cases:
    W=word(s);g=graph(len(W)//2,E)
    dt=audit(g,W,True)
    adj=[sum(1<<v for v in ns) for ns in g]
    e,info=couplings.check(len(g),adj,couplings.from_compact(s))
    assert not e and sorted(info[0])==sorted(dt['links']) and set(info[1])==dt['sinks']
    assert admissible.admissible(len(g),adj,list(dict.fromkeys(W))) is None
a=encode(graph(11,[(i,(i+d)%11) for i in range(11) for d in [1,4]]))
s=next(s for s,t,*_ in rows('no_schedule_11') if t=='cover')
u,v=lab([a,s]);assert u==v
G=decode(s)
wordA=word('01234588996aa456770123')
order=list(dict.fromkeys(wordA))
up=[{v for v in g if order.index(v)>order.index(i)} for i,g in enumerate(G)]
print('And',[(i,z,up[i]&G[z]) for i in order for z in order if len({v for v in up[i]&G[z] if z in up[v]})>=3])
for s,w,t in map(str.split,open('noc.out')):
    if w!='UNSAT':assert literal(decode(s),word(w),False)
if Path('part.bad').exists():
    targets=set(open('neg.g6').read().split())|set(open('pos.g6').read().split())
    sample=set(open('part.g6').read().split())
    missed=set(open('part.bad').read().split())
    assert missed==sample&targets
    print('sample',len(sample),'missed',len(missed),'known positive',len(missed&set(open('pos.g6').read().split())))
