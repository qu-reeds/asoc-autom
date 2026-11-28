# Lists live holds on every origin/* branch, ignoring a hold whose adding commit is already on master
# (master decides those). A line held by two sessions is printed CONTESTED. Run from a clone after `git fetch origin`.
import subprocess, datetime, collections, sys
def g(*a): return subprocess.run(["git",*a],capture_output=True,text=True).stdout
now = datetime.datetime.now(datetime.timezone.utc)
refs = [r.strip() for r in g("for-each-ref","--format=%(refname:short)","refs/remotes/origin").split() if not r.endswith("/HEAD") and r!="origin"]
seen = collections.defaultdict(list)
for r in refs:
    for name in g("ls-tree","--name-only",f"{r}:holds").split():
        if name=="README.md": continue
        f = dict(l.split(": ",1) for l in g("show",f"{r}:holds/{name}").splitlines() if ": " in l)
        until = datetime.datetime.strptime(f.get("until",""),"%Y-%m-%dT%H:%MZ").replace(tzinfo=datetime.timezone.utc)
        add = g("log","-1","--format=%H","--diff-filter=A",r,"--",f"holds/{name}").strip()
        if r!="origin/master" and subprocess.run(["git","merge-base","--is-ancestor",add,"origin/master"]).returncode==0: continue
        if until > now: seen[name].append((f.get("session"), r.replace("origin/",""), f.get("since"), f.get("until")))
for name, hs in sorted(seen.items()):
    sessions = {h[0] for h in hs}
    tag = "CONTESTED" if len(sessions)>1 else "ok"
    print(f"{tag:9} {name}: " + "; ".join(f"{s} on {b} ({a}..{u})" for s,b,a,u in hs))
