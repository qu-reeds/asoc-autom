# G-side check, written cold: strict rules on n = v+1 voters (last voter = phantom),
# three proposals, each pair decided by a monotone function of the coalition preferring the first.
import itertools, sys
n = int(sys.argv[1]); V = range(n); P = n-1
A = 'abc'; pairs = [('a','b'),('a','c'),('b','c')]
subsets = [frozenset(s) for k in range(n+1) for s in itertools.combinations(V,k)]
def monotone_fns():
    for bits in itertools.product([0,1], repeat=len(subsets)):
        f = dict(zip(subsets,bits))
        if all(f[s] <= f[t] for s in subsets for t in subsets if s <= t):
            yield f
mons = list(monotone_fns())
ranks = list(itertools.permutations(A))
profiles = list(itertools.product(ranks, repeat=n))
def coal(prof,x,y): return frozenset(i for i in V if prof[i].index(x) < prof[i].index(y))
good = []
for fs in itertools.product(mons, repeat=3):
    rule = dict(zip(pairs, fs)); ok = True; outs = set()
    for prof in profiles:
        beats = {}
        for (x,y),f in rule.items():
            w = f[coal(prof,x,y)]; beats[(x,y)] = w; beats[(y,x)] = 1-w
        r = sorted(A, key=lambda z: -sum(beats.get((z,o),0) for o in A if o!=z))
        if [sum(beats.get((z,o),0) for o in A if o!=z) for z in r] != [2,1,0]: ok=False; break
        outs.add(tuple(r))
    if ok: good.append((rule, outs))
N = frozenset(range(n-1))
def is_dict(rule):
    return [i for i in V if all(f[s] == (i in s) for f in rule.values() for s in subsets)]
surj = [g for g in good if len(g[1]) == 6]
notimp = [g for g in good if all(f[N] == 1 and f[frozenset([P])] == 0 for f in g[0].values())]
print(f"n={n}: strict transitive monotone rules {len(good)}; surjective {len(surj)}, dictators {[is_dict(g[0]) for g in surj]}; "
      f"N beats phantom on every pair {len(notimp)}, dictators {[is_dict(g[0]) for g in notimp]}")
