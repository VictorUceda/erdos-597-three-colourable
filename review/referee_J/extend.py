from literal import *
def stable(g,A=(),lo=0):
    if len(A)>1:yield A
    for v in range(lo,len(g)):
        if not g[v].intersection(A): yield from stable(g,A+(v,),v+1)
with open('extensions.g6','w') as f:
    for s,_ in rows('couplings_14'):
        g=decode(s)
        for A in stable(g):
            new=g+[set(A)] # encode takes earlier endpoints from higher vertex's adjacency
            print(encode(new),file=f)
