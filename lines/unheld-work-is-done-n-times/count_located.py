"""Count, per source file, the separate 'Located' entries it received, and when.

Run from the repository root:
    python3 lines/unheld-work-is-done-n-times/count_located.py [rev]   (default: HEAD)

An entry is a line of the file at <rev> that begins with a bold label containing the word
'located' but not 'not located' (e.g. '**Located** (...)', '**The volume located; ...**').
Each such line is dated by the earliest *author* date of a non-merge commit, on any fetched
branch, whose diff adds exactly that line. Author dates are used because a rebase resets the
committer date. A parentless (root) commit adds every line of every file it contains, so it
dates a line only when no ordinary commit adds it (this history has several root commits).
Near-duplicates are not grouped: two paragraphs that differ by a word count as two entries,
and an identical line re-added by a merge is dated once. Grouping would need a similarity
threshold that is itself a judgment. Run on an unshallowed clone (git fetch --unshallow).
"""
import re, subprocess, sys
from collections import defaultdict
from datetime import datetime

rev = sys.argv[1] if len(sys.argv) > 1 else "HEAD"
LABEL = re.compile(r"^\*\*([^*]*)\*\*")
def is_entry(text):
    m = LABEL.match(text)
    return bool(m) and "located" in m.group(1).lower() and "not located" not in m.group(1).lower()

def git(*a):
    return subprocess.run(["git", *a], capture_output=True, text=True, check=True).stdout

# Every added entry line, on every branch: text -> list of (author time, commit, is_root)
seen = defaultdict(list)
commit = when = path = None
root = False
for line in git("log", "--all", "--no-merges", "-p", "--unified=0",
                "--format=@@COMMIT %H %aI %P", "--", "sources/").splitlines():
    if line.startswith("@@COMMIT "):
        parts = line.split()
        commit, when, root = parts[1], datetime.fromisoformat(parts[2]), len(parts) == 3
    elif line.startswith("+++ "):
        path = line[6:] if line.startswith("+++ b/") else None
    elif path and line.startswith("+") and not line.startswith("+++") and is_entry(line[1:]):
        seen[(path, line[1:])].append((when, commit[:7], root))

rows = []
for f in git("ls-tree", "--name-only", rev, "sources/").split():
    entries = [l for l in git("show", f"{rev}:{f}").splitlines() if is_entry(l)]
    if not entries:
        continue
    dated = []
    for e in entries:
        cands = seen.get((f, e), [])
        ordinary = [c for c in cands if not c[2]] or cands
        dated.append(min(ordinary) if ordinary else (None, "?", False))
    rows.append((f, dated))

rows.sort(key=lambda r: (-len(r[1]), r[0]))
n_entries = sum(len(d) for _, d in rows)
print(f"at {rev}: {len(rows)} source files with a 'Located' entry, {n_entries} entries, "
      f"{n_entries - len(rows)} beyond the first in each file")
for f, dated in rows:
    ts = sorted(t for t, _, _ in dated if t)
    span = (ts[-1] - ts[0]).total_seconds() / 60 if len(ts) > 1 else 0
    stamps = ", ".join(f"{t.strftime('%H:%M:%S') if t else '??'} {c}" for t, c, _ in sorted(dated, key=lambda d: d[0] or datetime.max.astimezone()))
    print(f"{len(dated):2d}  {f}  span {span:.1f} min  [{stamps}]")
