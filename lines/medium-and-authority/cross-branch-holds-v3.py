# Release-aware reading of holds across every origin/* branch (third version; the second is cross-branch-holds.py).
#
# A hold instance is (line, session, the commit C that added that file). It is RELEASED if some branch tip T
# descends from C (C is an ancestor of T, or T itself) and, at T, the file is gone or names another session:
# T then records a later state of that very hold. Otherwise it is LIVE, until the latest `until` any tip shows
# for it. No branch is privileged, master included; a stale branch carrying a hold that master has released is
# answered by master the same way as any other descendant.
#
#   python3 cross-branch-holds-v3.py                  # now, from the remote-tracking refs as fetched
#   python3 cross-branch-holds-v3.py --at 16:22 --v2  # approximate state at 16:22Z, by the old rule
#
# It fetches every branch first (a fresh clone in this harness has only its own), unless --no-fetch.
# --at HH:MM (UTC, today) replaces each tip by its newest first-parent commit dated at or before that time:
# an approximation, since a commit is pushed some seconds after it is dated.
import subprocess, datetime, collections, sys

def g(*a):
    return subprocess.run(["git", *a], capture_output=True, text=True).stdout

def anc(a, b):
    return subprocess.run(["git", "merge-base", "--is-ancestor", a, b]).returncode == 0

args = sys.argv[1:]
if "--no-fetch" not in args:
    subprocess.run(["git", "fetch", "-q", "origin", "+refs/heads/*:refs/remotes/origin/*"])
now = datetime.datetime.now(datetime.timezone.utc)
if "--at" in args:
    h, m = map(int, args[args.index("--at") + 1].split(":"))
    now = now.replace(hour=h, minute=m, second=59, microsecond=0)
v2 = "--v2" in args

names = [r for r in g("for-each-ref", "--format=%(refname:short)", "refs/remotes/origin").split()
         if not r.endswith("/HEAD") and r != "origin"]
tips = {}
for r in names:
    c = g("rev-list", "-1", "--first-parent", f"--before={now.isoformat()}", r).strip()
    if c:
        tips[r.replace("origin/", "")] = c

def holds_at(c):
    out = {}
    for name in g("ls-tree", "--name-only", f"{c}:holds").split():
        if name == "README.md":
            continue
        f = dict(l.split(": ", 1) for l in g("show", f"{c}:holds/{name}").splitlines() if ": " in l)
        out[name] = f
    return out

state = {b: holds_at(c) for b, c in tips.items()}
inst = {}  # (line, session, add) -> {"branches": [...], "until": max}
for b, c in tips.items():
    for name, f in state[b].items():
        add = g("log", "-1", "--format=%H", "--diff-filter=A", c, "--", f"holds/{name}").strip()
        k = (name, f.get("session"), add)
        e = inst.setdefault(k, {"branches": [], "until": "", "since": f.get("since", "")})
        e["branches"].append(b)
        e["until"] = max(e["until"], f.get("until", ""))

live = collections.defaultdict(list)
for (name, sess, add), e in inst.items():
    until = datetime.datetime.strptime(e["until"], "%Y-%m-%dT%H:%MZ").replace(tzinfo=datetime.timezone.utc)
    if until <= now:
        continue
    if v2:
        # the second version: skip a branch's copy if its adding commit is on master, unless read on master
        bs = [b for b in e["branches"] if b == "master" or not ("master" in tips and anc(add, tips["master"]))]
        if not bs:
            continue
        e["branches"] = bs
    else:
        released_on = [b for b, c in tips.items()
                       if anc(add, c) and state[b].get(name, {}).get("session") != sess]
        if released_on:
            continue
    live[name].append((sess, ",".join(sorted(e["branches"])), e["since"], e["until"]))

print(f"# state at {now:%H:%MZ} ({'v2' if v2 else 'v3'}), {len(tips)} branches")
for name, hs in sorted(live.items()):
    tag = "CONTESTED" if len({h[0] for h in hs}) > 1 else "ok"
    print(f"{tag:9} {name}: " + "; ".join(f"{s} on {b} ({a[11:]}..{u[11:]})" for s, b, a, u in hs))
