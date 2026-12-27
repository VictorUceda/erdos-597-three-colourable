from literal import *
import sys
sys.path.insert(0,str(D.parent/'scripts'))
import couplings
def cases():
    # ordered-pair cross e, y=5; x=3 is w' in second pair
    yield 'cross',[(0,2),(0,3),(0,5),(1,3),(1,4),(1,5)],'012345234501'
    # different w with same x, y=5
    yield 'partners',[(0,2),(0,4),(0,5),(1,3),(1,4),(1,5)],'012345234501'
    # w=3 is already bound when (1,3,5) starts
    yield 'old binding',[(0,2),(0,3),(0,4),(1,3),(1,5),(1,6)],'01234562345601'
    yield 'two arms',[(0,1),(0,2),(0,3),(2,4),(2,5)],'012345145230'
    yield 'early pick',[(0,1),(0,2),(0,3),(1,5),(3,5),(2,4),(4,5)],'012345541230'
    yield 'bound singleton',[(0,2),(0,3),(0,4),(1,3),(1,5)],'012345234501'
    yield 'successive partners',[(0,2),(0,4),(0,5),(1,3),(1,4),(1,6)],'01234562345601'
    yield 'bound sink witness',[(0,2),(0,3),(0,4),(1,3),(1,5)],'012345523401'
for name,E,s in cases():
    W=word(s);g=graph(len(W)//2,E)
    adj=[sum(1<<v for v in ns) for ns in g]
    e,info=couplings.check(len(g),adj,couplings.from_compact(s))
    print(name,encode(g),s,e)
    assert e and not literal(g,W)
