"""Theorem 1's "at the same instant" (p60), tested against brute force on random graphs.

For each random graph and question (x, q, y), every walk x = z_0, ..., z_n = y of form q is enumerated
directly; its meeting word is z_{n/2} at t = n/2 (n even, 4(a)) or z_{(n+1)/2} at t = (n+1)/2 (n odd,
4(b)), as in the first pass and the cold reading of p. 22. The simulator is run with stop=False, so
every event is kept, and the two sets of (t, word, condition) are compared.
Run:  python3 lines/a-society-of-words/all_paths_check.py
"""
import random
from fiksel_net import run, limbs

def walks(arcs, x, q, y):
    L = limbs(arcs)
    out = [[x]]
    for a in q:
        out = [w + [v] for w in out for (v, lab) in L.get(w[-1], []) if lab == a]
    return [w for w in out if w[-1] == y]

def expected(ws, n):
    if n % 2 == 0:
        return {(n // 2, w[n // 2], "4(a)") for w in ws}
    return {((n + 1) // 2, w[(n + 1) // 2], "4(b)") for w in ws}

def trial(rng, nodes, narcs, labels, n, rule3_wins=False):
    V = list(range(nodes))
    arcs = list({(rng.choice(V), rng.choice(V), rng.choice(labels)) for _ in range(narcs)})
    arcs = [(u, v, a) for (u, v, a) in arcs if u != v]
    pool = labels + [a + "^-1" for a in labels]
    q = [rng.choice(pool) for _ in range(n)]
    x, y = rng.sample(V, 2)
    ws = walks(arcs, x, q, y)
    ev, _ = run(arcs, x, q, y, stop=False, rule3_wins=rule3_wins)
    got = {(t, z, c) for (t, z, c, k) in ev}
    return ws, expected(ws, n), got

if __name__ == "__main__":
    rng = random.Random(1974)
    for rule3_wins in (False, True):
        tally = dict(trials=0, with_answer=0, multi=0, exact=0, missed=0, spurious=0, conflict=0)
        for _ in range(20000):
            n = rng.randint(1, 6)
            ws, exp, got = trial(rng, rng.randint(3, 7), rng.randint(3, 12), ["A", "B"], n, rule3_wins)
            tally["trials"] += 1
            if any(c == "CONFLICT" for (_, _, c) in got): tally["conflict"] += 1
            if ws: tally["with_answer"] += 1
            if len({w[(n + 1) // 2] for w in ws}) > 1: tally["multi"] += 1
            if exp == got: tally["exact"] += 1
            if exp - got: tally["missed"] += 1
            if got - exp: tally["spurious"] += 1
        print(("article's rule 3 literally" if rule3_wins else "Fiksel's precedence (default)"), tally)
