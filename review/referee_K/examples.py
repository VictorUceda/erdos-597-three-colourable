import sys; sys.path.insert(0,'.')
from kcheck import *
# teta dirigida: u=0,w1=1,a=2,w2=3,b=4,z=5
E=[(0,1),(0,2),(0,3),(1,5),(3,5),(2,4),(4,5)]
adj=[set() for _ in range(6)]
for a,b in E: adj[a].add(b); adj[b].add(a)
nm={'u':0,'w1':1,'a':2,'w2':3,'b':4,'z':5}
seq=[nm[t] for t in "u w1 a w2 b z z w1 b a w2 u".split()]
print("theta", check(6,adj,seq))
# variante: b picked before w1
seq2=[nm[t] for t in "u w1 a w2 b z z b w1 a w2 u".split()]
print("theta b antes de w1", check(6,adj,seq2))
# And(4) en etiquetado de no_schedule_11
g="J?bFF`wN?{?"
n,adj=g6_decode(g)
print("And4 circulante?", all(adj[i]=={(i+1)%11,(i-1)%11,(i+4)%11,(i-4)%11} for i in range(11)))
w="c0 c1 c2 c3 c4 c5 c8 p8 c9 p9 c6 c10 p10 p4 p5 p6 c7 p7 p0 p1 p2 p3".split()
seq=[int(t[1:]) for t in w]
print("And4 seq", check(n,adj,seq))
print([sorted(a) for a in adj])
cc=[]
print("And4 sin C:", check(n,adj,seq,collectC=cc), "fallos de C:", cc)
