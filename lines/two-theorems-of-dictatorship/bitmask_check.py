"""Cold-reading check of gside_fast.py by a different method (2026-11-28).

Strict rules on n voters, three proposals a, b, c. Each pair (ab, bc, ac) is
decided by a monotone Boolean function of the coalition preferring the first
proposal. A rule is admissible if its result is a strict ranking in every state
of opinion (every profile of strict individual rankings).

Method: every state is enumerated explicitly (6^n of them). For each monotone
function f and each pair, the set of states in which f puts the pair's first
proposal first is stored as one big integer bitmask. A triple (A, B, C) of masks
for ab, bc, ac is cyclic in some state iff A&B&~C (a>b>c>a) or ~A&~B&C
(a<b<c<a) is non-empty. All 168^3 triples are tested directly at n = 4.
Shares no code with gside.py or gside_fast.py.
Usage: python3 bitmask_check.py N
"""
import itertools, sys

n = int(sys.argv[1]) if len(sys.argv) > 1 else 3
subsets = range(1 << n)

def monotone_functions():
    # all f: subsets -> {0,1} with S ⊆ T => f(S) <= f(T), by brute force on n <= 4
    out = []
    for bits in range(1 << (1 << n)):
        f = [(bits >> s) & 1 for s in subsets]
        if all(f[s] <= f[s | (1 << i)] for s in subsets for i in range(n)):
            out.append(tuple(f))
    return out

rankings = list(itertools.permutations("abc"))
def prefers(r, x, y):
    return r.index(x) < r.index(y)

states = list(itertools.product(rankings, repeat=n))
coal = {p: [sum(1 << i for i, r in enumerate(st) if prefers(r, *p)) for st in states]
        for p in [("a", "b"), ("b", "c"), ("a", "c")]}
FULL = (1 << len(states)) - 1

mon = monotone_functions()
def mask(f, p):
    m = 0
    for k, s in enumerate(coal[p]):
        if f[s]:
            m |= 1 << k
    return m

masks = {p: [mask(f, p) for f in mon] for p in coal}
good = []
for i, A in enumerate(masks[("a", "b")]):
    for j, B in enumerate(masks[("b", "c")]):
        fw = A & B
        bw = FULL & ~A & ~B
        for k, C in enumerate(masks[("a", "c")]):
            if fw & ~C == 0 and bw & C == 0:
                good.append((i, j, k))

def outcome(t, st_index):
    i, j, k = t
    ab = (masks[("a", "b")][i] >> st_index) & 1
    bc = (masks[("b", "c")][j] >> st_index) & 1
    ac = (masks[("a", "c")][k] >> st_index) & 1
    return ab, bc, ac

surj, dict_of, beats = [], {}, []
proj = {v: mon.index(tuple((s >> v) & 1 for s in subsets)) for v in range(n)}
phantom = n - 1
N = (1 << phantom) - 1          # all real voters
P = 1 << phantom                # the phantom alone
for t in good:
    outs = {outcome(t, s) for s in range(len(states))}
    if len(outs) == 6:
        surj.append(t)
    for v in range(n):
        if t == (proj[v],) * 3:
            dict_of[t] = v
    if all(mon[x][N] == 1 and mon[x][P] == 0 for x in t):
        beats.append(t)

print(f"n={n}: monotone {len(mon)}; states {len(states)}; admissible rules {len(good)}")
print(f"  surjective {len(surj)}, all dictatorships: {all(t in dict_of for t in surj)}, "
      f"dictators {sorted(dict_of[t] for t in surj if t in dict_of)}")
print(f"  real voters beat phantom on every pair: {len(beats)}, dictators "
      f"{sorted(dict_of.get(t, '?') for t in beats)}")
