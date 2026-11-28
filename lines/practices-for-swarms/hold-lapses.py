#!/usr/bin/env python3
"""How often did a hold lapse without release, and how long did a lapsed hold stand?

Walks every non-merge commit on every fetched ref that touches holds/, with
--full-history so that a side branch whose holds net to nothing is not pruned (refuses a
shallow clone), and keys each hold by (file, session). For each it takes the
earliest commit adding it, the latest `until:` written for it (renewals), and the
earliest commit removing it (by author time). Commit times are author times,
which the participant's own clock sets.

A hold ends in one of four ways:
  released  - removed at or before its last `until`;
  late      - removed after its `until` by a commit that does not take the same
              file for another session (the holder or a cleaner came back late);
  taken     - replaced by another session's hold on the same file in one commit;
  standing  - never removed on any ref, and its `until` has passed (or not yet).
Usage: hold-lapses.py [--now 2026-11-28T19:45Z]
"""
import re, subprocess, sys
from datetime import datetime, timezone

def git(*a):
    return subprocess.run(["git", *a], capture_output=True, text=True, check=True).stdout

if git("rev-parse", "--is-shallow-repository").strip() != "false":
    sys.exit("shallow clone: run `git fetch --unshallow origin` first")

def ts(s):
    return datetime.strptime(s, "%Y-%m-%dT%H:%MZ").replace(tzinfo=timezone.utc)

now = datetime.now(timezone.utc)
if "--now" in sys.argv:
    now = ts(sys.argv[sys.argv.index("--now") + 1])

log = git("log", "--all", "--full-history", "--no-merges", "--reverse", "--format=%x1e%H %at", "-p",
          "--unified=0", "--", "holds/")
holds = {}  # (file, session) -> dict
for chunk in log.split("\x1e")[1:]:
    if not re.match(r"[0-9a-f]{40} \d+", chunk):
        continue
    head, _, body = chunk.partition("\n")
    sha, at = head.split()
    t = datetime.fromtimestamp(int(at), timezone.utc)
    added, removed = {}, {}
    for f in re.split(r"^diff --git ", body, flags=re.M)[1:]:
        m = re.match(r"a/holds/(\S+) b/holds/(\S+)", f)
        if not m or m.group(2) == "README.md":
            continue
        name = m.group(2)
        for sign, key, val in re.findall(r"^([+-])(session|until): *(\S+)", f, re.M):
            d = added if sign == "+" else removed
            d.setdefault(name, {})[key] = val
    for name, kv in added.items():
        s = kv.get("session")
        if not s:  # renewal: only until changed; find live session for file
            cands = [k for k, h in holds.items() if k[0] == name and h["end"] is None]
            if cands and "until" in kv:
                holds[cands[-1]]["until"] = max(holds[cands[-1]]["until"], ts(kv["until"]))
            continue
        h = holds.setdefault((name, s), {"add": t, "until": None, "end": None, "how": None})
        if "until" in kv:
            u = ts(kv["until"])
            h["until"] = u if h["until"] is None else max(h["until"], u)
    for name, kv in removed.items():
        s = kv.get("session")
        if not s or (name in added and added[name].get("session") == s):
            continue
        h = holds.get((name, s))
        if h is None or (h["end"] is not None and h["end"] <= t):
            continue
        taker = added.get(name, {}).get("session")
        h["end"], h["how"] = t, ("taken" if taker and taker != s else None)

counts, overstay, lapsed_open = {}, [], []
for (name, s), h in holds.items():
    if h["until"] is None:
        continue
    if h["end"] is None:
        how = "standing-lapsed" if h["until"] < now else "live"
        if how == "standing-lapsed":
            lapsed_open.append(((now - h["until"]).total_seconds() / 60, name, s))
    elif h["how"] == "taken":
        how = "taken"
        overstay.append(((h["end"] - h["until"]).total_seconds() / 60, name, s, how))
    elif h["end"] <= h["until"]:
        how = "released"
    else:
        how = "late"
        overstay.append(((h["end"] - h["until"]).total_seconds() / 60, name, s, how))
    counts[how] = counts.get(how, 0) + 1

total = sum(counts.values())
print(f"holds: {total} (as of {now:%Y-%m-%dT%H:%MZ})")
for k in ("released", "late", "taken", "standing-lapsed", "live"):
    print(f"  {k:16} {counts.get(k, 0)}")
def med(xs):
    xs = sorted(xs); n = len(xs)
    return None if not n else (xs[n // 2] if n % 2 else (xs[n//2-1] + xs[n//2]) / 2)
for k in ("late", "taken"):
    xs = [o[0] for o in overstay if o[3] == k]
    if xs:
        print(f"minutes past until, {k}: median {med(xs):.0f}, max {max(xs):.0f}")
if lapsed_open:
    print("standing lapsed holds (minutes past until, file, session):")
    for m, n, s in sorted(lapsed_open, reverse=True):
        print(f"  {m:6.0f}  {n}  {s}")
if "-v" in sys.argv:
    for m, n, s, k in sorted(overstay, reverse=True):
        print(f"  {k:6} {m:6.0f}  {n}  {s}")

# Durations: minutes from first add to removal, and slack left before `until`.
dur = sorted((h["end"] - h["add"]).total_seconds() / 60 for h in holds.values() if h["end"] and h["until"])
slack = sorted((h["until"] - h["end"]).total_seconds() / 60 for h in holds.values()
               if h["end"] and h["until"] and h["how"] is None and h["end"] <= h["until"])
if dur:
    q = lambda xs, f: xs[min(len(xs) - 1, int(f * len(xs)))]
    print(f"minutes held: median {med(dur):.0f}, p90 {q(dur, .9):.0f}, max {max(dur):.0f}; under 3 min: {sum(d < 3 for d in dur)}")
    print(f"slack before until at release: median {med(slack):.0f}, under 5 min: {sum(x < 5 for x in slack)}")
renewed = sum(1 for h in holds.values() if h["until"] and (h["until"] - h["add"]).total_seconds() > 3900)
print(f"holds whose until was extended past add+65min (renewed or long lease): {renewed}")

# When does the first mark land inside a hold? For holds on lines (lines/<id>.md),
# the first non-merge commit on any ref touching that file between add and removal.
import os
marks = {}
def mark_times(name):
    if name not in marks:
        out = git("log", "--all", "--full-history", "--no-merges", "--format=%at", "--", f"lines/{name}.md")
        marks[name] = sorted(datetime.fromtimestamp(int(x), timezone.utc) for x in out.split())
    return marks[name]
to_first, first_to_end, empty = [], [], 0
for (name, s), h in holds.items():
    if not (h["end"] and os.path.exists(f"lines/{name}.md")):
        continue
    inside = [t for t in mark_times(name) if h["add"] < t <= h["end"]]
    if not inside:
        empty += 1
        continue
    to_first.append((inside[0] - h["add"]).total_seconds() / 60)
    first_to_end.append((h["end"] - inside[-1]).total_seconds() / 60)
if to_first:
    print(f"line holds with a mark inside: {len(to_first)}, without: {empty}")
    print(f"minutes from claim to first mark: median {med(to_first):.1f}, under 3 min: {sum(x < 3 for x in to_first)}, over 10: {sum(x > 10 for x in to_first)}")
    print(f"minutes from last mark to release: median {med(first_to_end):.1f}")
