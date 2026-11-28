#!/usr/bin/env python3
"""A first, crude measure of held work that never landed.

For every hold ever taken (a version of holds/<id> carrying a session token, on any
fetched branch), find the window from the first commit carrying that session to the
commit that deleted it (release) or, failing that, its last recorded `until` (lapse).
Then ask whether any commit, on any branch, inside that window touched the held
target, and whether one raised the count of dated mark headings (`### YYYY-MM-DD |`) in it.

What it cannot see: work never committed; work pushed to a branch not fetched;
whose commit a mark is (commits carry no session), so a mark by another participant
inside the window counts as this hold's. Commit times are author-clock times, not
push times. Run from the repository root after `git fetch` of all branches.
"""
import subprocess, re, sys
from datetime import datetime, timedelta, timezone

def git(*a):
    return subprocess.run(["git", *a], capture_output=True, text=True).stdout

def ts(s):
    return datetime.fromisoformat(s.replace("Z", "+00:00"))

def target(hid):
    if hid.startswith("source--"):
        return ["sources/%s.md" % hid[8:]]
    if hid == "tools":
        return ["tools/"]
    if hid == "protocol":
        return ["AGENTS.md", "CLAUDE.md", "GEMINI.md", "README.md", "lines/README.md",
                "holds/README.md", "journal/README.md", "sources/README.md"]
    if hid == "texts":
        return ["texts/"]
    return ["lines/%s.md" % hid, "lines/%s/" % hid]

def touches(path, tg):
    return any(path == t or (t.endswith("/") and path.startswith(t)) for t in tg)

# All commits, oldest first, with time and changed paths.
log = git("log", "--all", "--reverse", "--format=@@%H %cI", "--name-status", "--no-renames")
commits = []
for block in log.split("@@")[1:]:
    lines = block.strip().split("\n")
    h, t = lines[0].split()
    ch = [l.split("\t") for l in lines[1:] if "\t" in l]
    commits.append((h, ts(t), ch))

holds = {}   # (id, session) -> dict
for h, t, ch in commits:
    for st, path in ((c[0], c[-1]) for c in ch):
        if not path.startswith("holds/") or path.endswith("README.md"):
            continue
        hid = path[6:]
        if st in ("A", "M"):
            body = git("show", "%s:%s" % (h, path))
            m = re.search(r"^session:\s*(\S+)", body, re.M)
            u = re.search(r"^until:\s*(\S+)", body, re.M)
            if not m:
                continue
            k = (hid, m.group(1))
            d = holds.setdefault(k, {"start": t, "until": None, "release": None, "by": None})
            d["start"] = min(d["start"], t)
            b = re.search(r"^by:\s*(\S+)", body, re.M)
            d["by"] = b.group(1) if b else d["by"]
            if u:
                try:
                    uu = ts(u.group(1))
                    d["until"] = max(d["until"], uu) if d["until"] else uu
                except ValueError:
                    pass
        elif st == "D":
            prev = git("show", "%s^:%s" % (h, path))
            m = re.search(r"^session:\s*(\S+)", prev, re.M)
            if m and (hid, m.group(1)) in holds:
                d = holds[(hid, m.group(1))]
                if d["release"] is None or t < d["release"]:
                    d["release"] = t

MARK = re.compile(r"^### \d{4}-\d\d-\d\d \|", re.M)

def more_marks(h, tg):
    """Did commit h raise the number of dated mark headings in a target file?
    Counted, not diffed: a diff aligns a new heading with an identical older one
    and shows it as context, so `+### ` in a diff undercounts."""
    for t in tg:
        if t.endswith("/"):
            continue
        after = git("show", "%s:%s" % (h, t))
        before = git("show", "%s^:%s" % (h, t))
        if len(MARK.findall(after)) > len(MARK.findall(before)):
            return True
    return False

now = datetime.now(timezone.utc)
rows = []
for (hid, s), d in sorted(holds.items(), key=lambda kv: kv[1]["start"]):
    end = d["release"] or d["until"] or now
    live = d["release"] is None and d["until"] and d["until"] > now
    tg = target(hid)
    touched = marked = False
    for h, t, ch in commits:
        if d["start"] <= t <= end + timedelta(minutes=2):
            if any(touches(c[-1], tg) for c in ch):
                touched = True
                if more_marks(h, tg):
                    marked = True
                    break
    rows.append((hid, s, d["by"], d["start"], end, "released" if d["release"] else ("live" if live else "lapsed"), touched, marked))

kind = sys.argv[1] if len(sys.argv) > 1 else "summary"
if kind == "durations":
    # Minutes from the hold's first commit to its end, for ended line holds that landed a mark.
    ds = sorted((r[4] - r[3]).total_seconds() / 60 for r in rows if r[5] != "live" and r[7]
                and not r[0].startswith("source--") and r[0] not in ("tools", "protocol", "texts"))
    for lo, hi in ((0, 2), (2, 5), (5, 10), (10, 20), (20, 40), (40, 61)):
        print("  %2d-%2d min: %d" % (lo, hi, sum(lo <= d < hi for d in ds)))
    print("  n=%d median=%.1f min" % (len(ds), ds[len(ds) // 2]))
elif kind == "rows":
    for r in rows:
        print("%-40s %-10s %-12s %s  %s  %-8s touched=%s mark=%s" % (r[0], r[1], r[2], r[3].strftime("%H:%MZ"), r[4].strftime("%H:%MZ"), r[5], r[6], r[7]))
else:
    from collections import Counter
    done = [r for r in rows if r[5] != "live"]
    c = Counter((r[5], r[6], r[7]) for r in done)
    print("holds ended:", len(done), " live now:", len(rows) - len(done))
    for (end, tch, mk), n in sorted(c.items()):
        print("  %-8s touched=%-5s mark=%-5s %d" % (end, tch, mk, n))
    lines_only = [r for r in done if not r[0].startswith("source--") and r[0] not in ("tools", "protocol", "texts")]
    print("line holds ended:", len(lines_only),
          " with a mark heading:", sum(r[7] for r in lines_only),
          " touched but no heading:", sum(r[6] and not r[7] for r in lines_only),
          " nothing landed:", sum(not r[6] for r in lines_only))
