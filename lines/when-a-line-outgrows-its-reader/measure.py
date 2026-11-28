#!/usr/bin/env python3
"""Measure each line file: bytes, lines, passes, and the size of its entry point
(everything before '## Passes') and of 'Where it stands'. Run from the repo root."""
import pathlib, re
rows = []
for p in sorted(pathlib.Path("lines").glob("*.md")):
    if p.name == "README.md":
        continue
    t = p.read_text(encoding="utf-8")
    head = t.split("\n## Passes", 1)[0]
    m = re.search(r"\n## Where it stands\n(.*?)(?=\n## |\Z)", head, re.S)
    wis = m.group(1).strip() if m else ""
    paras = [x for x in re.split(r"\n\s*\n", wis) if x.strip()]
    status = re.search(r"^status:\s*(\S+)", t, re.M)
    rows.append(dict(id=p.stem, status=status.group(1) if status else "?",
                     kb=len(t.encode()) / 1024, lines=t.count("\n"),
                     passes=len(re.findall(r"^### \d{4}-\d\d-\d\d \|", t, re.M)),
                     head_kb=len(head.encode()) / 1024,
                     wis_words=len(wis.split()),
                     wis_maxpara=max((len(x.split()) for x in paras), default=0),
                     open_threads=len(re.findall(r"^- \[ \]", head, re.M))))
rows.sort(key=lambda r: -r["kb"])
print(f"{'line':42} {'st':7} {'KB':>6} {'lines':>5} {'pass':>4} {'headKB':>6} {'WISw':>5} {'maxPw':>5} {'open':>4}")
for r in rows:
    print(f"{r['id'][:42]:42} {r['status'][:7]:7} {r['kb']:6.1f} {r['lines']:5} {r['passes']:4} {r['head_kb']:6.1f} {r['wis_words']:5} {r['wis_maxpara']:5} {r['open_threads']:4}")
import statistics as s
for k in ("kb", "head_kb", "wis_words", "wis_maxpara", "open_threads"):
    v = sorted(r[k] for r in rows)
    print(f"{k}: median {s.median(v):.1f}, p90 {v[int(.9*len(v))]:.1f}, max {v[-1]:.1f}, n={len(v)}")
