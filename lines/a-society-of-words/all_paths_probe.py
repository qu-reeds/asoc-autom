"""A cold reading's widening of all_paths_check.py: the same comparison outside that script's draws.

Batches allow self-loops, x = y, three labels with n up to 10, and a single label; they also count the
trials in which more walks of form q exist than distinct (t, word, condition) events, where the
comparison cannot tell whether each walk was found separately. Fiksel's precedence of rule 2 only.
Run:  python3 lines/a-society-of-words/all_paths_probe.py
"""
import os, random, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from fiksel_net import run
from all_paths_check import walks, expected
def batch(seed, N, loops, xy, labels, nmax, nodes, arcs_max, rule3=False):
    rng = random.Random(seed); T = dict(ans=0, exact=0, missed=0, spurious=0, conflict=0, ws_gt_words=0)
    for _ in range(N):
        V = list(range(rng.randint(2, nodes))); n = rng.randint(1, nmax)
        arcs = list({(rng.choice(V), rng.choice(V), rng.choice(labels)) for _ in range(rng.randint(2, arcs_max))})
        if not loops: arcs = [a for a in arcs if a[0] != a[1]]
        pool = labels + [a + "^-1" for a in labels]; q = [rng.choice(pool) for _ in range(n)]
        x, y = (rng.choice(V), rng.choice(V)) if xy else rng.sample(V, 2)
        ws = walks(arcs, x, q, y); exp = expected(ws, n)
        ev, _ = run(arcs, x, q, y, stop=False, rule3_wins=rule3, tmax=n + 2)
        got = {(t, z, c) for (t, z, c, k) in ev}
        if any(c == "CONFLICT" for _, _, c in got): T["conflict"] += 1
        if ws: T["ans"] += 1
        if len(ws) > len(exp): T["ws_gt_words"] += 1
        T["exact"] += exp == got; T["missed"] += bool(exp - got); T["spurious"] += bool(got - exp)
    print(dict(loops=loops, xy=xy, labels=len(labels), nmax=nmax), T)
batch(1, 20000, False, False, ["A","B"], 6, 7, 12)
batch(2, 20000, True, False, ["A","B"], 6, 7, 12)
batch(3, 20000, False, True, ["A","B"], 6, 7, 12)
batch(4, 20000, True, True, ["A","B"], 6, 7, 12)
batch(5, 10000, False, False, ["A","B","C"], 10, 10, 25)
batch(6, 10000, False, False, ["A"], 8, 6, 12)
