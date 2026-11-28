"""Independent recount for the reading of 2026-11-28: written without looking at friendship.py or arrow.py.
Friendship: brute force over every graph on n<=7 vertices. CKRD: three rounds of the extension from a ring of five.
Arrow: three proposals, one monotone family per unordered pair, transitivity checked over all realisable triples
of "who prefers the first of the pair". Then Condorcet cycle counts and Black single-peakedness.
Run: python3 lines/two-theorems-of-dictatorship/independent_check.py   (about 15 seconds)"""
import itertools, sys
from collections import Counter
# --- friendship: brute force over all graphs, n<=7
def friendship(n):
    pairs=list(itertools.combinations(range(n),2)); out=[]
    for m in range(1<<len(pairs)):
        adj=[0]*n
        for i,(a,b) in enumerate(pairs):
            if m>>i&1: adj[a]|=1<<b; adj[b]|=1<<a
        if all(bin(adj[a]&adj[b]).count('1')==1 for a,b in pairs):
            out.append(adj)
    return out
for n in range(1,8):
    gs=friendship(n); full=(1<<n)-1
    uni=sum(any(g[v]|1<<v==full for v in range(n)) for g in gs)
    print('friendship n=%d: %d graphs, %d with universal friend'%(n,len(gs),uni))
# --- CKRD extension from C5
def ext(adj):
    V=sorted(adj); new=dict((k,set(v)) for k,v in adj.items()); nxt=max(V)+1
    for u,v in itertools.combinations(V,2):
        if not adj[u]&adj[v]:
            new[nxt]={u,v}; new[u].add(nxt); new[v].add(nxt); nxt+=1
    return new
g={i:{(i+1)%5,(i-1)%5} for i in range(5)}; sizes=[5]
for r in range(3):
    old=g; g=ext(g); sizes.append(len(g))
    assert all(len(g[u]&g[v])<=1 for u,v in itertools.combinations(g,2))
    assert all(len(g[u]&g[v])==1 for u,v in itertools.combinations(old,2))
print('CKRD rounds', sizes)
# --- Arrow, 3 proposals: pairs ab, bc, ca; f(S)=1 means first of pair wins
def monotone(v):
    subsets=range(1<<v); fs=[]
    for m in range(1<<(1<<v)):
        if all(not(m>>s&1) or (m>>t&1) for s in subsets for t in subsets if s&t==s): fs.append(m)
    return fs
for v in range(1,5):
    F=monotone(v); full=(1<<v)-1
    # voter vectors (ab,bc,ca) excluding all-equal
    vecs=[x for x in itertools.product((0,1),repeat=3) if len(set(x))>1]
    trip=set()
    for prof in itertools.product(vecs,repeat=v):
        S=[sum(1<<i for i in range(v) if prof[i][k]) for k in range(3)]; trip.add(tuple(S))
    trip=list(trip)
    good=[]
    for f1 in F:
        for f2 in F:
            forb={}
            for S1,S2,S3 in trip:
                x=f1>>S1&1
                if (f2>>S2&1)==x: forb.setdefault(S3,set()).add(x)
            for f3 in F:
                if all((f3>>S3&1) not in xs for S3,xs in forb.items()): good.append((f1,f2,f3))
    kinds=Counter(); dicts=0; sov=0
    for f1,f2,f3 in good:
        outs={(f1>>a&1,f2>>b&1,f3>>c&1) for a,b,c in trip}
        kinds[len(outs)]+=1
        if len(outs)==6:
            sov+=1
            if any(all((f>>S&1)==((S>>i)&1) for f in (f1,f2,f3) for S in range(1<<v)) for i in range(v)): dicts+=1
    print('arrow v=%d: monotone=%d, transitive rules=%d, by #rankings %s, sovereign=%d dictators=%d'%(v,len(F),len(good),dict(kinds),sov,dicts))
    print('   two proposals, sovereign (nonconstant monotone):',len(F)-2)
import itertools
def maj_transitive(prof,w):
    v=len(prof); pos=[{x:r.index(x) for x in r} for r in prof]
    beats=lambda a,b: sum(p[a]<p[b] for p in pos)*2>v
    return not any(beats(a,b) and beats(b,c) and beats(c,a) for a,b,c in itertools.permutations(range(w),3))
for v in (3,5):
    P=list(itertools.permutations(range(3)))
    cyc=sum(not maj_transitive(pr,3) for pr in itertools.product(P,repeat=v))
    print('condorcet v=%d: %d of %d cyclic'%(v,cyc,6**v))
def single_peaked(r):
    # remove from bottom: worst must be an end of remaining interval
    lo,hi=0,len(r)-1
    for x in reversed(r[1:]):
        if x==lo: lo+=1
        elif x==hi: hi-=1
        else: return False
    return True
for w,v in ((3,3),(4,3),(5,3),(3,5),(4,5)):
    SP=[r for r in itertools.permutations(range(w)) if single_peaked(r)]
    ok=all(maj_transitive(pr,w) for pr in itertools.product(SP,repeat=v))
    print('black w=%d v=%d: %d single-peaked (2^(w-1)=%d), majority always transitive: %s'%(w,v,len(SP),2**(w-1),ok))
