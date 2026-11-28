"""Cold reading of the second pass, 2026-11-28: the half-edge case of covers.py.

covers.py lifts dead base limbs only to dead limbs, so it never builds a reflection in which
rho p = pi p (an edge from a limb to its own mirror image, on the same port). This script builds
them, and checks: (1) the quotient on the cases covers.py skips (edges between mirror vertices on
different ports, from base self-loops of voltage 1); (2) that same-port mirror edges still give
reflections and Proposition 1; (3) whether the lifted run follows the base under the chapter's
dead-limb convention (p. 223: a dead limb is omega for all t) and under a semi-edge convention.

Run: python3 halfedge.py
"""
import sys, random
import os; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import covers as C

def lift2(rho, volt, deadcross):
    up = C.lift(rho, volt)
    for p in rho:
        if rho[p] == p and deadcross.get(p):
            a, b = ((p[0], 0), p[1]), ((p[0], 1), p[1])
            up[a], up[b] = b, a          # mirror edge on the same port: rho p = pi p
    return up

def run_semi(rho, state, rule, steps):
    # base reading convention for a semi-edge: a dead limb reads its own vertex's state
    hist=[dict(state)]; verts=sorted({p[0] for p in rho}, key=repr); d=1+max(p[1] for p in rho)
    for _ in range(steps):
        new={}
        for v in verts:
            seen=[]
            for r in range(d):
                t=rho[(v,r)]
                seen.append((state[t[0]], t[1]))
            new[v]=rule(state[v], tuple(seen))
        state=new; hist.append(dict(state))
    return hist

rng = random.Random(7)
qB = skipped = 0; halfcases = Dfail = Dsemi_ok = 0
for i in range(2000):
    n, d = rng.randint(1,7), rng.randint(1,4)
    base = C.random_base(n, d, rng)
    volt = {e: rng.randint(0,1) for e in C.edges(base)}
    cov = C.lift(base, volt); pi = {p: C.swap(p) for p in cov}
    # 1. B without the skip
    if not all(cov[p][0] != pi[p][0] for p in cov if cov[p] != p):
        skipped += 1
        qb, rep = C.quotient(cov, pi)
        assert all(qb[(rep[p[0]], p[1])] == (rep[t[0]], t[1]) for p, t in cov.items())
        qB += 1
    # 2. true half-edges
    deadl = [p for p in base if base[p] == p]
    if not deadl: continue
    dc = {p: rng.random() < 0.5 for p in deadl}
    if not any(dc.values()): dc[deadl[0]] = True
    cov2 = lift2(base, volt, dc)
    assert C.is_reflection(cov2, pi)
    halfcases += 1
    k = rng.randint(2,5); rule = C.make_rule(k, i)
    s0 = {v: rng.randrange(k) for v in range(n)}
    lifted = {(v,s): s0[v] for v in range(n) for s in (0,1)}
    hc = C.run(cov2, lifted, rule, 12)
    hb = C.run(base, s0, rule, 12)          # chapter's convention: dead limb reads omega
    if any(tc[(v,s)] != tb[v] for tb, tc in zip(hb, hc) for v in range(n) for s in (0,1)):
        Dfail += 1
    # proposition 1 directly: the cover's run stays symmetric
    assert all(tc[(v,0)] == tc[(v,1)] for tc in hc for v in range(n))
    # semi-edge base: dead-crossed limbs read own state; uncrossed dead still read omega
    def rs(rho_, state, steps):
        hist=[dict(state)]; d_=1+max(p[1] for p in rho_)
        for _ in range(steps):
            new={}
            for v in range(n):
                seen=[]
                for r in range(d_):
                    t=rho_[(v,r)]
                    if t==(v,r) and not dc.get((v,r)): seen.append(None)
                    else: seen.append((state[t[0]], t[1]))
                new[v]=rule(state[v], tuple(seen))
            state=new; hist.append(dict(state))
        return hist
    hs = rs(base, s0, 12)
    if all(tc[(v,s)] == tb[v] for tb, tc in zip(hs, hc) for v in range(n) for s in (0,1)):
        Dsemi_ok += 1
print(f"1. B on the {skipped} cases covers.py skips: quotient reproduced the base in {qB}")
print(f"2. half-edge covers built: {halfcases}; reflection in every one; Prop. 1 symmetric in every one")
print(f"   lifted run differs from base run under the chapter's dead-limb convention: {Dfail} of {halfcases}")
print(f"   lifted run equals base run when the base limb reads its own state (semi-edge): {Dsemi_ok} of {halfcases}")
