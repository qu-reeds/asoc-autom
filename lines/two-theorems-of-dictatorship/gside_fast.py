# G-side check for n voters, fast enough for n = 4 (and n = 5 with patience).
# Same objects as gside.py: strict rules on n voters (the last one read as the phantom),
# three proposals a, b, c, each pair decided by a monotone function of the coalition that
# prefers the first proposal; the rule must return a ranking (no cycle) in every state.
# Shares no code with gside.py. Instead of trying 168^3 triples against 6^n states, it
# collects the coalition triples (S_ab, S_ac, S_bc) that some state realises, and for each
# pair of pair-rules (f_ab, f_bc) derives which coalitions force f_ac to 1 or to 0.
import itertools, sys
n = int(sys.argv[1]); V = range(n); P = n - 1
FULL = (1 << n) - 1
A = 'abc'
ranks = list(itertools.permutations(A))

# monotone Boolean functions on n variables, as bitmasks over the 2^n coalitions (coalition = int)
def monotone():
    out = []
    def rec(c, f):
        if c == 1 << n:
            out.append(f); return
        # f(c) may be 1 only if ... monotone: f(c) >= f(c - i) for every i in c; build in order of c
        need1 = any((f >> (c & ~(1 << i))) & 1 for i in V if c >> i & 1)
        if need1:
            rec(c + 1, f | (1 << c))
        else:
            rec(c + 1, f)
            rec(c + 1, f | (1 << c))
    rec(0, 0)
    return out
mons = monotone()

def coal(prof, x, y):
    return sum(1 << i for i in V if prof[i].index(x) < prof[i].index(y))
triples = set()
for prof in itertools.product(ranks, repeat=n):
    triples.add((coal(prof, 'a', 'b'), coal(prof, 'a', 'c'), coal(prof, 'b', 'c')))
triples = sorted(triples)

# a cycle is a > b > c > a (f_ab=1, f_bc=1, f_ac=0) or a < b < c < a (f_ab=0, f_bc=0, f_ac=1)
good = []
for fab in mons:
    for fbc in mons:
        must1 = must0 = 0
        for sab, sac, sbc in triples:
            u, w = fab >> sab & 1, fbc >> sbc & 1
            if u and w: must1 |= 1 << sac
            elif not u and not w: must0 |= 1 << sac
        if must1 & must0: continue
        for fac in mons:
            if fac & must1 == must1 and not fac & must0:
                good.append((fab, fac, fbc))

def outcomes(rule):
    fab, fac, fbc = rule; outs = set()
    for sab, sac, sbc in triples:
        x, y, z = fab >> sab & 1, fac >> sac & 1, fbc >> sbc & 1
        score = {'a': x + y, 'b': (1 - x) + z, 'c': (1 - y) + (1 - z)}
        outs.add(tuple(sorted(A, key=lambda q: -score[q])))
    return outs
def dictators(rule):
    return [i for i in V if all(all((f >> s & 1) == (s >> i & 1) for s in range(1 << n)) for f in rule)]
N = FULL & ~(1 << P)
surj = [r for r in good if len(outcomes(r)) == 6]
notimp = [r for r in good if all(f >> N & 1 and not f >> (1 << P) & 1 for f in r)]
print(f"n={n}: monotone pair-rules {len(mons)}; realised coalition triples {len(triples)}; "
      f"strict transitive monotone rules {len(good)}; surjective {len(surj)}, dictators {[dictators(r) for r in surj]}; "
      f"N beats phantom on every pair {len(notimp)}, dictators {[dictators(r) for r in notimp]}")
