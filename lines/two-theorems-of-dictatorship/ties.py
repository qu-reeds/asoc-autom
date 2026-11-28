#!/usr/bin/env python3
"""Arrow's own setting, partly: the collective result may contain ties. Standard library only.

  python3 ties.py [max_voters]     (default 3)

Individuals rank three proposals a, b, c strictly, as in Kreweras (1963, p. 27). The collective
result is now a complete preorder ("préordre complet", Kreweras p. 31; Arrow's "ordering",
Axioms I and II, p. 13): one of the 13 rankings with ties allowed.

Axiom II (Kreweras's "loyauté", p. 29) speaks only of strict collective preference: if the rule
makes the collectivity prefer x to y, it must still do so when everyone who preferred x to y
still does. With strict individual rankings the state of opinion on {x, y} is the set S of
voters who prefer x to y, so the axiom says: "x strictly before y" holds exactly when S lies in
an upward-closed family P_xy; "y strictly before x" exactly when the complement of S lies in an
upward-closed family P_yx; a tie otherwise. The two families may not both claim one state.
(This is Arrow's Condition 3 with his Condition 2, for strict individual rankings.)

A rule is three such pairs of families, one per unordered pair of proposals; it is kept if its
result is a complete preorder (transitive, ties included) in every state of opinion. Each kept
rule is then sorted by the readings of axiom I and by the kind of centre it has.
"""
import sys
from itertools import product

def upsets(v):
    """All upward-closed families of subsets of {0..v-1}, each a bitmask over the 2^v subsets."""
    N = 1 << v
    order = sorted(range(N), key=lambda s: bin(s).count("1"))
    fams = []
    def rec(idx, fam):
        if idx == N:
            fams.append(fam); return
        s = order[idx]
        if any(fam >> t & 1 for t in order[:idx] if t & s == t):
            rec(idx + 1, fam | 1 << s)
        else:
            rec(idx + 1, fam); rec(idx + 1, fam | 1 << s)
    rec(0, 0)
    return fams

def pair_rules(v):
    """Rules for one pair {x, y}: a function from S (who prefers x) to +1, 0 or -1, as a tuple."""
    U = upsets(v); full = (1 << v) - 1; out = []
    for P in U:
        for Q in U:
            f = []
            for s in range(1 << v):
                x, y = P >> s & 1, Q >> (full ^ s) & 1
                if x and y: break
                f.append(1 if x else -1 if y else 0)
            else:
                out.append(tuple(f))
    return out

# a voter's strict ranking as (prefers a to b, b to c, a to c)
STRICT = {"abc": (1, 1, 1), "acb": (1, 0, 1), "bac": (0, 1, 1), "bca": (0, 1, 0), "cab": (1, 0, 0), "cba": (0, 0, 0)}

def states(v):
    out = set()
    for prof in product(STRICT.values(), repeat=v):
        out.add(tuple(sum(p[k] << i for i, p in enumerate(prof)) for k in range(3)))
    return sorted(out)

def is_preorder(ab, bc, ac):
    """(ab, bc, ac) in {+1, 0, -1}: +1 means the first of the pair strictly first."""
    rank = {}
    # relation R(x, y) = "x at least as good as y"
    R = {("a", "b"): ab >= 0, ("b", "a"): ab <= 0, ("b", "c"): bc >= 0, ("c", "b"): bc <= 0,
         ("a", "c"): ac >= 0, ("c", "a"): ac <= 0}
    for x, y, z in product("abc", repeat=3):
        if len({x, y, z}) == 3 and R[(x, y)] and R[(y, z)] and not R[(x, z)]:
            return False
    return True

PREORDERS = [t for t in product((1, 0, -1), repeat=3) if is_preorder(*t)]
assert len(PREORDERS) == 13

def rules(v):
    F = pair_rules(v); S = states(v)
    for fab in F:
        for fbc in F:
            # for each state, which values of ac keep the result a preorder
            allowed = []
            ok = True
            for sab, sbc, sac in S:
                vals = {ac for ac in (1, 0, -1) if is_preorder(fab[sab], fbc[sbc], ac)}
                if not vals: ok = False; break
                allowed.append((sac, vals))
            if not ok: continue
            need = {}
            for sac, vals in allowed:
                need[sac] = need.get(sac, {1, 0, -1}) & vals
            if any(not x for x in need.values()): continue
            for fac in F:
                if all(fac[s] in vals for s, vals in need.items()):
                    yield fab, fbc, fac

def classify(v, rule):
    S = states(v); full = (1 << v) - 1
    image = {tuple(f[s] for f, s in zip(rule, st)) for st in S}
    strict_image = {t for t in image if 0 not in t}
    # Arrow's Definition 5 (p. 28): imposed if for some x, y, x R y whatever the opinions
    imposed = any(all(f[s] >= 0 for s in range(1 << v)) or all(f[s] <= 0 for s in range(1 << v)) for f in rule)
    # Arrow's Definition 6 (p. 30): i is a dictator if whenever i prefers x to y, so does society
    dictators = [i for i in range(v) if all(f[s] == (1 if s >> i & 1 else -1) for f in rule for s in range(1 << v))]
    weak_dict = [i for i in range(v) if all((f[s] == 1) if s >> i & 1 else (f[s] == -1)
                                            for f in rule for s in (1 << i, full ^ (1 << i)))]
    pareto = all(f[full] == 1 and f[0] == -1 for f in rule)
    return image, strict_image, imposed, dictators, pareto

def main(max_v):
    print("Three proposals, strict individual rankings, collective result a complete preorder (13 possible).")
    print("voters  pair-rules  rules  all 13 returned  all 6 strict returned  not imposed (Arrow)  "
          "of not-imposed: dictatorial / Pareto / neither")
    for v in range(1, max_v + 1):
        F = pair_rules(v)
        total = surj13 = surj6 = nonimp = 0; nd = npar = nn = 0
        examples = {}
        for rule in rules(v):
            total += 1
            image, strict_image, imposed, dictators, pareto = classify(v, rule)
            surj13 += len(image) == 13
            surj6 += len(strict_image) == 6
            if not imposed:
                nonimp += 1
                if dictators: nd += 1
                elif pareto: npar += 1
                else:
                    nn += 1
                    examples.setdefault(len(image), rule)
        print(f"{v:6d}  {len(F):10d}  {total:5d}  {surj13:15d}  {surj6:21d}  {nonimp:19d}  {nd} / {npar} / {nn}")
        for k, rule in sorted(examples.items()):
            print(f"        a non-imposed, non-dictatorial, non-Pareto rule returning {k} preorders:")
            for name, f in zip(("ab", "bc", "ac"), rule):
                print(f"          {name}: " + " ".join(f"{s:0{v}b}->{f[s]:+d}" for s in range(1 << v)))

def phantom(max_v):
    """Send each rule with ties on v voters to a strict rule on v + 1 voters: a phantom voter p,
    with "x before y" carried by S plus p when the tied rule gives x at least a tie, and by S
    alone when it gives x strictly first. Check the image against arrow.py's strict rules."""
    import arrow
    print("Phantom voter: rules with ties on v voters against strict rules on v + 1 voters (arrow.py)")
    for v in range(1, max_v + 1):
        strict = set(arrow.rules(v + 1)); n = hit = 0; seen = set()
        for rule in rules(v):
            n += 1; W = []
            for f in rule:
                m = 0
                for s in range(1 << v):
                    if f[s] == 1: m |= 1 << s
                    if f[s] >= 0: m |= 1 << (s | 1 << v)
                W.append(m)
            hit += tuple(W) in strict; seen.add(tuple(W))
        print(f"   v = {v}: {n} rules with ties, {len(strict)} strict rules on {v + 1} voters, "
              f"{hit} images among them, {len(seen)} distinct images")

if __name__ == "__main__":
    mv = int(sys.argv[1]) if len(sys.argv) > 1 else 3
    main(mv); phantom(mv)
