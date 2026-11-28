"""Graph of the lines by their cross-links, and a reading order from any entry.

A line A is joined to a line B when A's file contains a Markdown link to B's file
(`](b.md)` or `](../lines/b.md)`), names it as `lines/b.md`, or (unless --links-only)
names its id in backticks. Links are made
symmetric (a meeting is said in both files, lines/README.md). Then, as at p56-p57
of the article: a breadth-first spanning tree from a chosen initiator, and the
circular walk round it (each vertex visited at least once, 2n-2 steps).

Usage: python3 lines/tired-of-trees/linkgraph.py [initiator]
"""
import os, re, sys
from collections import deque

HERE = os.path.dirname(os.path.abspath(__file__))
LINES = os.path.dirname(HERE)

def lines():
    return sorted(f[:-3] for f in os.listdir(LINES)
                  if f.endswith(".md") and f != "README.md")

def graph(backticks=True):
    ids = set(lines())
    g = {i: set() for i in ids}
    pat = re.compile(r"(?:\]\((?:\.\./lines/|\./)?|lines/)([a-z0-9-]+)\.md")
    for i in ids:
        text = open(os.path.join(LINES, i + ".md"), encoding="utf-8").read()
        found = pat.findall(text)
        if backticks:
            found += re.findall(r"`([a-z0-9-]+)`", text)
        for m in found:
            if m in ids and m != i:
                g[i].add(m); g[m].add(i)
    return g

def components(g):
    seen, comps = set(), []
    for v in sorted(g):
        if v in seen: continue
        comp, q = [], deque([v]); seen.add(v)
        while q:
            u = q.popleft(); comp.append(u)
            for w in sorted(g[u]):
                if w not in seen: seen.add(w); q.append(w)
        comps.append(sorted(comp))
    return sorted(comps, key=len, reverse=True)

def tree(g, root):
    parent, order, q = {root: None}, [], deque([root])
    while q:
        u = q.popleft(); order.append(u)
        for w in sorted(g[u]):
            if w not in parent: parent[w] = u; q.append(w)
    kids = {v: [] for v in parent}
    for v, p in parent.items():
        if p is not None: kids[p].append(v)
    return parent, kids

def walk(kids, root):
    out = [root]
    def go(v):
        for c in sorted(kids[v]):
            out.append(c); go(c); out.append(v)
    go(root)
    return out

if __name__ == "__main__":
    args = [a for a in sys.argv[1:] if not a.startswith("--")]
    g = graph(backticks="--links-only" not in sys.argv)
    comps = components(g)
    edges = sum(len(s) for s in g.values()) // 2
    print(f"{len(g)} lines, {edges} meetings, {len(comps)} component(s)")
    for c in comps:
        print(f"  {len(c)}: {', '.join(c) if len(c) < 8 else c[0] + ', ...'}")
    deg = sorted(g, key=lambda v: (-len(g[v]), v))
    print("most met:", ", ".join(f"{v} ({len(g[v])})" for v in deg[:6]))
    root = args[0] if args else "the-companion"
    if root in g:
        parent, kids = tree(g, root)
        w = walk(kids, root)
        print(f"from {root}: tree reaches {len(parent)} lines; walk of {len(w) - 1} steps")
