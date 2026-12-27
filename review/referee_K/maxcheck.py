import sys,subprocess; sys.path.insert(0,'.')
import kcheck
gs=open('open11.g6').read().split()
def run(codes,args=['-c']):
    o=subprocess.run(['./korient']+args,input='\n'.join(codes)+'\n',capture_output=True,text=True).stdout.split('\n')
    return [('notd=0' not in l) for l in o if l.strip()]
can=dict(zip(gs,subprocess.run(['labelg','-q'],input='\n'.join(gs)+'\n',capture_output=True,text=True).stdout.split()))
maximal=[]
for g in gs:
    n,adj=kcheck.g6_decode(g)
    adds=[]
    for i in range(n):
        for j in range(i+1,n):
            if j not in adj[i] and not (adj[i]&adj[j]):
                a2=[set(s) for s in adj]; a2[i].add(j); a2[j].add(i); adds.append(kcheck.g6_encode(n,a2))
    res=run(adds) if adds else []
    good_adds=[a for a,r in zip(adds,res) if r]
    print(g, "tf-additions",len(adds),"still good",len(good_adds))
    if not good_adds: maximal.append(g)
    else:
        cg=subprocess.run(['labelg','-q'],input='\n'.join(good_adds)+'\n',capture_output=True,text=True).stdout.split()
        print("   good additions iso to open graphs:",[x for x in gs if can[x] in cg])
print("maximal:",len(maximal))
