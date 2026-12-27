from literal import *
cases=[
# u=0,t=1,v=2,w=3,z=4,y=5; pick v causes countable trim of z while bound via t
('trim bound',[(0,2),(0,4),(1,3),(1,4),(1,5)],'012345234501'),
# 0,1 share w=2,x=3, y=4
('same pair',[(i,j) for i in [0,1] for j in [2,3,4]],'0123423401'),
# 0,1 share w=2,x=3, distinct triggers
('same pair, successive',[(i,j) for i in [0,1] for j in [2,3]]+[(0,4),(1,5)],'012345234501'),
# 0,1 share only w=2, x=3 and 4, y=5
('share w',[(0,2),(0,3),(0,5),(1,2),(1,4),(1,5)],'012345234501'),
# x of L2 is w of L1, as-yet unbound
('mixed L1/L2',[(0,2),(0,3),(0,4),(1,3),(1,4)],'0123423401'),
# w=3 is partner of 4 and later becomes bound to 2
('partner bound',[(0,3),(0,4),(0,5),(1,2),(1,3),(1,6)],'01234562345601'),
# w=1 is a partner of 2 and a lower neighbour of 4
('partner lower',[(0,1),(0,2),(0,3),(1,4)],'0123441230'),
# u=2 is first vertex then later becomes bound when 3,4,5 are picked
('first later bound',[(0,1),(0,2),(0,6),(2,3),(2,4),(2,5)],'01234534561260'),
# x=2 receives 4 as new upper while bound
('new upper',[(0,1),(0,2),(0,3),(2,4)],'0123414230'),
# z=3 bound to 2, child of x=2? test co-changes
# A vertex in B_v has a neighbour z also in B_v. z as upper needs creation after bind(x) and no pending upper.
('adjacent released',[(0,2),(0,3),(0,4),(1,2),(1,5),(1,6),(3,5)],'01234562534601'),
# theta, using 9.3(c) ordinary schedule w=b, a=u, u=a, b=z, C=1,3
('ordinary theta',[(0,1),(0,2),(0,3),(1,5),(3,5),(2,4),(4,5)],'402251133054'),
]
for name,E,s in cases:
    W=word(s);g=graph(len(W)//2,E)
    dt={}
    print(name,encode(g),s,literal(g,W,detail=dt),dt)
    if dt:audit(g,W,True)
