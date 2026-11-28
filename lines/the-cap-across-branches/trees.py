# Live holds over time, read from the tree of every commit on every branch (run from the repository root
# after `git fetch origin`). A hold (file, session) starts at the earliest committer time of a commit that
# carries it and none of whose parents does; it ends at its `until`, or at the earliest commit one of whose
# parents carries it and which does not. The caps are max_live_holds as set in the history of limits.conf.
import subprocess, re, datetime as dt, collections
import os, sys
R=sys.argv[1] if len(sys.argv)>1 else "."
def g(*a): return subprocess.run(["git","-C",R,*a],capture_output=True,text=True).stdout
if g("rev-parse","--is-shallow-repository").strip()!="false":
    sys.exit("shallow clone: a shallow boundary looks like a commit that claims every hold in its tree; run git fetch --unshallow origin first")
F=lambda t: dt.datetime.fromtimestamp(t,dt.timezone.utc).strftime("%H:%M:%S")
def ts(s):
    try: return dt.datetime.strptime(s,"%Y-%m-%dT%H:%MZ").replace(tzinfo=dt.timezone.utc).timestamp()
    except: return None
rows=[l.split() for l in g("log","--all","--format=%H %ct %at %P").splitlines()]
blob={}
def holdset(c):
    out={}
    for r in g("ls-tree",f"{c}:holds").splitlines():
        p=r.split(None,3)
        if len(p)<4 or p[3]=="README.md" or p[1]!="blob": continue
        if p[2] not in blob:
            m=dict(re.findall(r"^(\w+):\s*(\S+)",g("cat-file","-p",p[2]),re.M)); blob[p[2]]=(m.get("session"),ts(m.get("until","")))
        s,u=blob[p[2]]
        if s: out[(p[3],s)]=u
    return out
H={r[0]:holdset(r[0]) for r in rows}
meta={r[0]:(int(r[1]),r[3:]) for r in rows}
claim={};first={};until={};end=collections.defaultdict(lambda:float("inf"))
for c,(t,ps) in meta.items():
    par=set().union(*[set(H.get(p,{})) for p in ps]) if ps else set()
    for k,u in H[c].items():
        until[k]=max(until.get(k,0),u or 0)
        if k not in par and t<claim.get(k,float("inf")): claim[k]=t; first[k]=c
    for k in par-set(H[c]): end[k]=min(end[k],t)
iv=[(claim[k],min(until[k],end[k]),k[0],k[1]) for k in claim if until.get(k)]
def bcap(c):  # max_live_holds in the claiming commit's own tree: the cap that branch carried
    m=re.search(r"^max_live_holds:\s*(\d+)",g("show",f"{c}:limits.conf"),re.M); return int(m.group(1)) if m else None
B={(i,ss):bcap(first[(i,ss)]) for s,e,i,ss in iv}
caps=[(0,6),(1795876888,0),(1795878892,1),(1795878947,0),(1795879314,1),(1795879323,0),(1795879555,4),(1795882253,20),(1795882522,100)]
cap=lambda t:[v for s,v in caps if t>=s][-1]
worst={}
for s,e,i,ss in sorted(iv):
    if s<1795870000: continue
    n=sum(1 for a,b,_,_ in iv if a<=s<b); c=cap(s)
    if n>worst.get(c,(0,))[0]: worst[c]=(n,F(s))
    if n>c: print("OVER",F(s),i,ss,"live",n,"cap",c)
    b=B[(i,ss)]
    if b!=c: print("branch cap differs",F(s),i,ss,"timeline",c,"branch",b,"live",n,"OVER" if b is not None and n>b else "")
print("max live per cap",worst)
byid=collections.defaultdict(list)
for s,e,i,ss in iv: byid[i].append((s,e,ss))
print("--- overlaps")
for i,L in sorted(byid.items()):
    L.sort()
    for a in range(len(L)):
        for b in range(a+1,len(L)):
            if L[b][0]<L[a][1]: print(i,L[a][2],F(L[a][0]),F(L[a][1]),"|",L[b][2],F(L[b][0]),F(L[b][1]),"s",int(min(L[a][1],L[b][1])-L[b][0]))
