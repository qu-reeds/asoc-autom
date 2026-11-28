#!/usr/bin/env python3
"""Checks for the article's two-axiom form of Arrow's theorem (p48, fn-3). Standard library only.

  python3 arrow.py [max_voters]     (default 4)

The form is Kreweras's (1963, pp. 29-31): individuals and the collectivity rank the
proposals strictly; axiom I, sovereignty; axiom II, fairness ("loyaute").

Axiom II says that whether x is collectively preferred to y depends only on WHO prefers
x to y, and cannot be lost when that set grows. So a rule obeying II is one upward-closed
family of sets of voters per ordered pair (the sets whose agreement carries x over y),
and since rankings are strict the family for (y, x) is fixed by the family for (x, y).
With three proposals a, b, c a rule is therefore three families, for ab, bc and ac.
Every such triple is enumerated, and kept if the collective result is a ranking
(no cycle) in every state of opinion.
"""
import sys
from itertools import product, permutations

def upsets(v):
    """All upward-closed families of subsets of {0..v-1}, each as a bitmask over the 2^v subsets."""
    N = 1 << v
    fams = []
    order = sorted(range(N), key=lambda s: bin(s).count("1"))
    # subsets are taken in order of size, so that 'forced' has seen every smaller subset
    def rec2(idx, fam):
        if idx == N:
            fams.append(fam); return
        s = order[idx]
        forced = any(fam >> t & 1 for t in order[:idx] if t & s == t)
        if forced: rec2(idx + 1, fam | 1 << s)
        else:
            rec2(idx + 1, fam); rec2(idx + 1, fam | 1 << s)
    rec2(0, 0)
    return fams

# a voter's ranking of a, b, c as the triple (prefers a to b, b to c, a to c)
PATTERNS = {"abc": (1, 1, 1), "acb": (1, 0, 1), "bac": (0, 1, 1), "bca": (0, 1, 0), "cab": (1, 0, 0), "cba": (0, 0, 0)}
ORDER_OF = {p: o for o, p in PATTERNS.items()}

def states(v, allowed=PATTERNS):
    """Distinct triples (set preferring a to b, set preferring b to c, set preferring a to c)."""
    out = set()
    for prof in product([PATTERNS[o] for o in allowed], repeat=v):
        out.add(tuple(sum(p[k] << i for i, p in enumerate(prof)) for k in range(3)))
    return sorted(out)

def rules(v):
    """Every rule on three proposals and v voters that obeys axiom II and always returns a ranking."""
    U = upsets(v); S = states(v); full = (1 << v) - 1
    for Wab in U:
        for Wbc in U:
            must = forbid = 0
            for sab, sbc, sac in S:
                ab, bc = Wab >> sab & 1, Wbc >> sbc & 1
                if ab and bc: must |= 1 << sac        # a > b > c forces a > c
                elif not ab and not bc: forbid |= 1 << sac   # c > b > a forces c > a
            if must & forbid: continue
            for Wac in U:
                if Wac & must == must and not Wac & forbid:
                    yield Wab, Wbc, Wac

def describe(v, rule):
    Wab, Wbc, Wac = rule; full = (1 << v) - 1
    image = {ORDER_OF[(Wab >> sab & 1, Wbc >> sbc & 1, Wac >> sac & 1)] for sab, sbc, sac in states(v)}
    N = 1 << (1 << v)
    constant = [W in (0, N - 1) for W in rule]          # a pair settled whatever anyone thinks
    dictator = [i for i in range(v)
                if all(all((W >> s & 1) == (s >> i & 1) for s in range(1 << v)) for W in rule)]
    return image, constant, dictator

def part1(max_v):
    print("1. Three proposals: every rule obeying axiom II that always returns a ranking")
    print("   voters  families  rules  by number of rankings ever returned     "
          "surjective (I, Kreweras)  no pair settled in advance (I, Arrow)  dictatorships")
    for v in range(1, max_v + 1):
        total = 0; by_image = {}; surj = nonimp = 0; dicts = set(); surj_d = nonimp_d = 0
        for rule in rules(v):
            total += 1
            image, constant, dictator = describe(v, rule)
            by_image[len(image)] = by_image.get(len(image), 0) + 1
            if len(image) == 6:
                surj += 1; surj_d += bool(dictator)
            if not any(constant):
                nonimp += 1; nonimp_d += bool(dictator)
            if dictator: dicts.add(dictator[0])
        print(f"   {v:6d}  {len(upsets(v)):8d}  {total:5d}  {str(dict(sorted(by_image.items()))):38s}  "
              f"{surj:3d} (dictatorial: {surj_d})        {nonimp:3d} (dictatorial: {nonimp_d})"
              f"                 {len(dicts)}")

def part2(max_v):
    print("2. Two proposals: rules obeying I and II (an upward-closed family, neither empty nor everything)")
    for v in range(1, max_v + 1):
        U = upsets(v); N = 1 << (1 << v)
        good = [W for W in U if W not in (0, N - 1)]
        anonymous = [W for W in good
                     if all((W >> s & 1) == (W >> t & 1) for s in range(1 << v) for t in range(1 << v)
                            if bin(s).count("1") == bin(t).count("1"))]
        print(f"   {v} voters: {len(good)} rules, of which {v} dictatorships and {len(anonymous)} "
              f"that treat all voters alike (quota rules)")

def part3():
    print("3. Opinions restricted (Black's condition, Kreweras section IV): majority rule, odd numbers of voters")
    for names in ("abc", "abcd", "abcde"):
        w = len(names)
        def blackian(o):   # the worst-ranked is always an end of what remains of the underlying order
            rest = list(names)
            for x in reversed(o[1:]):
                if x not in (rest[0], rest[-1]): return False
                rest.remove(x)
            return True
        B = [o for o in permutations(names) if blackian(o)]
        for v in (3, 5):
            if len(B) ** v > 400000: continue
            images = set(); bad = 0
            for prof in product(B, repeat=v):
                beats = {(x, y): sum(o.index(x) < o.index(y) for o in prof) * 2 > v
                         for x in names for y in names if x != y}
                order = tuple(sorted(names, key=lambda x: -sum(beats[(x, y)] for y in names if y != x)))
                transitive = all(beats[(order[i], order[j])] for i in range(w) for j in range(i + 1, w))
                if not transitive or not blackian(order): bad += 1
                images.add(order)
            print(f"   {w} proposals, {v} voters: {len(B)} admissible rankings (2^{w-1}), {len(B)**v} states of opinion; "
                  f"majority fails to give an admissible ranking in {bad}; rankings returned {len(images)} of {len(B)}")
    # and without the restriction
    for v in (3, 5):
        cyc = 0
        for prof in product(list(permutations("abc")), repeat=v):
            ab = sum(o.index("a") < o.index("b") for o in prof) * 2 > v
            bc = sum(o.index("b") < o.index("c") for o in prof) * 2 > v
            ac = sum(o.index("a") < o.index("c") for o in prof) * 2 > v
            cyc += (ab, bc, ac) in ((True, True, False), (False, False, True))
        print(f"   unrestricted, 3 proposals, {v} voters: majority gives a cycle in {cyc} of {6**v} states ({100*cyc/6**v:.2f} %)")

if __name__ == "__main__":
    mv = int(sys.argv[1]) if len(sys.argv) > 1 else 4
    part1(mv); part2(mv); part3()
