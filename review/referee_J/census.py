from literal import *
import subprocess,collections
def pipe(cmd,S):
    out=subprocess.run(cmd.split(),input=''.join(s+'\n' for s in S),text=True,capture_output=True,check=True)
    return out.stdout.splitlines()
def cy(S):
    return [int(line.split()[-1]) for line in pipe('./cycles',S)]
def lab(S):return pipe('/opt/homebrew/bin/labelg -q',S)
def all14(g):
    assert len(g)==14 and not any(g[v]&g[w] for v in range(14) for w in g[v])
    for v in range(14):
        seen={v};queue=[int(v==0)]
        while queue:
            t=queue.pop()
            if t not in seen:
                seen.add(t);queue.extend(g[t]-seen)
        assert len(seen)==14
def edge_flips(G,add=False):
    for u,v in it.combinations(range(len(G)),2):
        if (v in G[u])==add:continue
        if add and G[u]&G[v]:continue
        G[u]^={v};G[v]^={u}
        yield (u,v),encode(G)
        G[u]^={v};G[v]^={u}
def minimal():
    small=set(open('bad.g6').read().split())-{s for s,*_ in rows('minimal_obstructions_14')}
    crit={s:t for s,cls,*t in rows('critical_14')}
    assert len(small)==1853 and len(crit)==4290
    assert not any(cy(small))
    proper={}
    for s in sorted(small|crit.keys()):
        g=decode(s)
        if all(g):
            for e,h in edge_flips(g):proper[s,e]=h
    good=dict(zip(proper,cy(proper.values()),strict=True))
    non=set(s for (s,e),k in good.items() if not k)
    iso={s for s in small|crit.keys() if not all(decode(s))}
    minimal=small|crit.keys()
    minimal-=non|iso
    for s,t in crit.items():
        if t[0]=='minimal':
            assert s in minimal
        else:
            assert not good[s,tuple(map(int,t[-1].strip(')').split('-')))]
    print('tested deletions',len(good),'of minimal 14',sum(1 for s,e in good if s in minimal and s in crit),'minimal by n',collections.Counter(ord(s[0])-63 for s in minimal))
    assert minimal=={s for name in ['minimal_obstructions','minimal_obstructions_14'] for s,*_ in rows(name)}
    for s,n,m,chi,cover,*_ in rows('minimal_obstructions_14'):
        g=decode(s);assert int(m)*2==sum(map(len,g))
        def can3(rest,used):
            if not rest:return True
            v=max(rest,key=lambda x:(len(g[x]-rest),len(g[x])))
            return any(can3(rest-{v},{**used,v:k}) for k in range(3) if all(used[w]!=k for w in g[v]-rest))
        assert can3(set(range(14)),{})==(chi=='3')
def open_graphs():
    opens=[s for s,*_ in rows('open_14')]
    assert set(opens)=={s for s,w in rows('couplings_14') if w=='NONE'}
    bigger=[(s,e,t) for s in opens for e,t in edge_flips(decode(s),True)]
    wins=[item for item,k in zip(bigger,cy(t for s,e,t in bigger)) if k]
    print('open',len(opens),'extensions',len(bigger),'remain good',len(wins))
    canonical=dict(zip(lab(opens),opens))
    for (s,e,t),h in zip(wins,lab(t for s,e,t in wins)):print('extension',s,e,canonical.get(h,'other'))
    print('nonmaximal',len(set(s for s,e,t in wins)))
def validate14():
    neg=open('neg.g6').read().split();pos=open('pos.g6').read().split()
    assert len(set(lab(neg+pos)))==len(neg+pos)==122023
    for s in neg+pos:all14(decode(s))
    assert all(int(k)==0 and h==s for (h,m,k),s in zip(map(str.split,open('neg.out')),neg,strict=True))
    kinds={s:('noncover','cover')[int(k)] for s,m,k in map(str.split,open('cover.out'))}
    print('cover',collections.Counter(kinds.values()))
    for s,k,*_ in rows('critical_14'):assert kinds[s]==k
    for s,n,m,c,k in rows('minimal_obstructions_14'):assert kinds[s]==k
if __name__=='__main__':minimal();open_graphs();validate14()
