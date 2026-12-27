from literal import *
import subprocess,collections
graphs=[]
for n in range(1,9):
    graphs.extend(subprocess.check_output(['/opt/homebrew/bin/geng','-q',str(n)],text=True).split())
def run(cmd):
    r=subprocess.run(cmd.split(),input='\n'.join(graphs)+'\n',text=True,capture_output=True,check=True)
    for s,line in zip(graphs,r.stdout.splitlines(),strict=True):
        t,w,*_=line.split()
        assert t==s
        if w in ('NONE','UNSAT'):yield False
        else:
            audit(decode(s),word(w))
            yield True
sat=list(run('./sat'));cc=list(run('./couplec'))
stats=collections.Counter()
for s,v,c in zip(graphs,sat,cc):
    g=decode(s)
    free=not any(len(g[i]&g[j]&g[k])>=3 for i,j,k in it.combinations(range(len(g)),3))
    tf=not any(g[i]&g[j] for i in range(len(g)) for j in g[i])
    assert v==tf==c
    stats[free,tf]+=1
print('small graphs',len(graphs),'(K33free,tf)',stats)
