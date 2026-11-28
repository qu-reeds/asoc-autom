"""Reflections, exchanges and twofold coverings (Rosenstiehl, Fiksel and Holliger 1972, pp. 230-234).

A network here is d ports per vertex and an involution rho on (vertex, port) pairs; a pair fixed
by rho is a dead limb. A twofold covering of a base network H is given by a voltage in Z/2 on
each live edge of H: vertex v lifts to (v, 0) and (v, 1); an edge of voltage 0 joins the two
sheets straight, an edge of voltage 1 crosses them. This script checks, on random cases:

  A. the swap of sheets is a reflection in the chapter's sense, conditions (1)-(4) of p. 231;
  B. conversely, the quotient of a network by a reflection is a network of which it is a
     twofold covering (when no edge joins a vertex to its own mirror image);
  C. the exchange of p. 232 on the quadruple of a limb is exactly the flipping of the voltage
     of one edge of the base;
  D. under a deterministic synchronous rule, a lifted initial state evolves as the base does,
     at every step (the lifting lemma, here for two sheets; Propositions 1 and 2 follow).

Run: python3 covers.py   (prints one line per part; no output beyond that means no failure)
"""
import random

def random_base(n, d, rng, dead=0.2):
    limbs = [(v, r) for v in range(n) for r in range(d)]
    rng.shuffle(limbs)
    rho = {}
    while limbs:
        p = limbs.pop()
        if not limbs or rng.random() < dead:
            rho[p] = p                     # dead limb
        else:
            q = limbs.pop()                # may be on the same vertex: a self-loop
            rho[p], rho[q] = q, p
    return rho

def edges(rho):
    return sorted({tuple(sorted((p, q))) for p, q in rho.items() if p != q})

def lift(rho, volt):
    """Twofold covering of the base rho with voltages volt[edge] in {0, 1}."""
    up = {}
    for p, q in rho.items():
        if p == q:
            for s in (0, 1):
                up[((p[0], s), p[1])] = ((p[0], s), p[1])
            continue
        e = tuple(sorted((p, q)))
        for s in (0, 1):
            up[((p[0], s), p[1])] = ((q[0], s ^ volt[e]), q[1])
    return up

def swap(p):
    (v, s), r = p
    return ((v, 1 - s), r)

def is_reflection(rho, pi):
    for p in rho:
        if pi[p] == p:                                   # (1) no limb is its own image
            return False
        if pi[p][1] != p[1]:                             # (3) limb number kept
            return False
        if pi[rho[p]] != rho[pi[p]]:                     # (4) compatible with the matching
            return False
        if pi[pi[p]] != p:                               # a matching: an involution
            return False
    by_vertex = {}
    for p in rho:                                        # (2) compatible with vertices
        by_vertex.setdefault(p[0], set()).add(pi[p][0])
    return all(len(s) == 1 for s in by_vertex.values())

def quotient(rho, pi):
    """Base network R/pi: one vertex per orbit of vertices, the same ports."""
    rep = {}
    for p in rho:
        v, w = p[0], pi[p][0]
        rep.setdefault(v, min(v, w, key=repr))
    q = {}
    for p, t in rho.items():
        q[(rep[p[0]], p[1])] = (rep[t[0]], t[1])
    return q, rep

def exchange(rho, pi, p1):
    """The exchange on the quadruple of p1 (p. 232): rho p1 = p1', pi p1 = p2, rho p2 = p2'
    become rho p1 = p2', rho p2 = p1'."""
    p1p, p2 = rho[p1], pi[p1]
    p2p = rho[p2]
    assert len({p1, p1p, p2, p2p}) == 4
    new = dict(rho)
    new[p1], new[p2p] = p2p, p1
    new[p2], new[p1p] = p1p, p2
    return new

def run(rho, state, rule, steps):
    hist = [dict(state)]
    verts = sorted({p[0] for p in rho}, key=repr)
    d = 1 + max(p[1] for p in rho)
    for _ in range(steps):
        new = {}
        for v in verts:
            seen = []
            for r in range(d):
                t = rho[(v, r)]
                seen.append(None if t == (v, r) else (state[t[0]], t[1]))
            new[v] = rule(state[v], tuple(seen))
        state = new
        hist.append(dict(state))
    return hist

def make_rule(k, seed):
    table = {}
    rng = random.Random(seed)
    def rule(s, seen):
        key = (s, seen)
        if key not in table:
            table[key] = rng.randrange(k)
        return table[key]
    return rule

def main(trials=2000, seed=1972):
    rng = random.Random(seed)
    counts = dict(A=0, B=0, C=0, D=0)
    for i in range(trials):
        n, d = rng.randint(1, 7), rng.randint(1, 4)
        base = random_base(n, d, rng)
        es = edges(base)
        volt = {e: rng.randint(0, 1) for e in es}
        cov = lift(base, volt)
        pi = {p: swap(p) for p in cov}
        # A
        assert is_reflection(cov, pi), "A"
        counts["A"] += 1
        # B: quotient, when no edge joins a vertex to its mirror
        if all(cov[p][0] != pi[p][0] for p in cov if cov[p] != p):
            qb, rep = quotient(cov, pi)
            for p, t in cov.items():
                assert qb[(rep[p[0]], p[1])] == (rep[t[0]], t[1]), "B"
            counts["B"] += 1
        # C: exchange at a live limb whose four limbs are distinct = flip one voltage
        live = [p for p in cov if cov[p] != p and len({p, cov[p], pi[p], cov[pi[p]]}) == 4]
        if live:
            p1 = rng.choice(live)
            ex = exchange(cov, pi, p1)
            e = tuple(sorted(((p1[0][0], p1[1]), (cov[p1][0][0], cov[p1][1]))))
            flipped = dict(volt); flipped[e] ^= 1
            assert ex == lift(base, flipped), "C"
            assert is_reflection(ex, pi), "C: still symmetric"
            counts["C"] += 1
        # D: lifted state evolves as the base, under the same rule
        k = rng.randint(2, 5)
        rule = make_rule(k, i)
        s0 = {v: rng.randrange(k) for v in range(n)}
        hb = run(base, s0, rule, 12)
        hc = run(cov, {(v, s): s0[v] for v in range(n) for s in (0, 1)}, rule, 12)
        for tb, tc in zip(hb, hc):
            assert all(tc[(v, s)] == tb[v] for v in range(n) for s in (0, 1)), "D"
        counts["D"] += 1
    for k_, v in counts.items():
        print(f"{k_}: applied to {v} of {trials} random cases, held in every one")

if __name__ == "__main__":
    main()
