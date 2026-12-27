import sys,random; sys.dont_write_bytecode=True
import os; HERE=os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0,HERE); sys.path.insert(0,os.path.join(HERE,'..','..','scripts'))
import kcheck,kadm,admissible
rng=random.Random(7); tot=dis=acc=0
gs=open('g_t7.g6').read().split()+open('g_t8.g6').read().split()+open('g_tc9.g6').read().split()[:600]
for g in gs:
    n,adj=kcheck.g6_decode(g); bits=[sum(1<<j for j in a) for a in adj]
    for _ in range(150):
        o=list(range(n)); rng.shuffle(o)
        a=kadm.admissible_order_ok(n,adj,o); b=admissible.admissible(n,bits,o) is None
        tot+=1; acc+=a
        if a!=b: dis+=1; print("DIS",g,o,a,b)
print("orders",tot,"admissible",acc,"disagreements",dis)
