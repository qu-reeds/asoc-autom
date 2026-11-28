#!/usr/bin/env python3
"""A check of the phantom-voter correspondence, written for the reading of 2026-11-28 without
reusing ties.py or arrow.py. Standard library only.

  python3 phantom_check.py [max_voters]     (default 2)

The encoding is different on purpose: rules are evaluated on whole profiles (tuples of strict
rankings), and a pair-rule is a dict from the coalition (a frozenset) to +1, 0 or -1.

What it tests is the form used in the reading's proof. For a rule F with ties on v voters, the
strict rule G on v + 1 voters is "F's preorder, its ties broken by the phantom's ranking" (a
lexicographic refinement). The script checks, for every F, that G gives a strict ranking on every
profile of v + 1 voters and is monotone; and, for every strict monotone transitive rule G on
v + 1 voters, that the F read back from G ("x before y if G puts x first even when the phantom
puts y first"; "tie" if G follows the phantom) gives a complete preorder on every profile of v
voters. It counts both sets independently and checks that the two maps are inverse.
"""
import sys
from itertools import combinations, permutations, product

ALTS = "abc"
PAIRS = [("a", "b"), ("b", "c"), ("a", "c")]
RANKINGS = ["".join(p) for p in permutations(ALTS)]

def coalitions(n):
    return [frozenset(c) for k in range(n + 1) for c in combinations(range(n), k)]

def monotone_maps(n, values):
    """All maps from coalitions of n voters to an ordered tuple of values, non-decreasing in the
    coalition (more supporters of x never moves the outcome away from x)."""
    C = coalitions(n); out = []
    for vals in product(values, repeat=len(C)):
        f = dict(zip(C, vals))
        if all(f[s] <= f[t] for s in C for t in C if s <= t):
            out.append(f)
    return out

def supporters(profile, x, y):
    return frozenset(i for i, r in enumerate(profile) if r.index(x) < r.index(y))

def outcome(rule, profile):
    return {p: f[supporters(profile, *p)] for p, f in zip(PAIRS, rule)}

def weakly(o, x, y):
    """x at least as good as y in the outcome o (values +1 / 0 / -1 per pair in PAIRS)."""
    if (x, y) in o: return o[(x, y)] >= 0
    return o[(y, x)] <= 0

def is_preorder(o):
    return all(not (weakly(o, x, y) and weakly(o, y, z)) or weakly(o, x, z)
               for x, y, z in permutations(ALTS))

def is_strict_ranking(o):
    return all(v != 0 for v in o.values()) and is_preorder(o)

def tied_rules(v):
    F = monotone_maps(v, (-1, 0, 1)); profs = list(product(RANKINGS, repeat=v))
    return [r for r in product(F, repeat=3) if all(is_preorder(outcome(r, p)) for p in profs)]

def strict_rules(n):
    F = monotone_maps(n, (-1, 1)); profs = list(product(RANKINGS, repeat=n))
    return [r for r in product(F, repeat=3) if all(is_strict_ranking(outcome(r, p)) for p in profs)]

def key(rule):
    return tuple(tuple(sorted((tuple(sorted(s)), val) for s, val in f.items())) for f in rule)

def to_strict(rule, v):
    """Lexicographic refinement: the phantom (voter v) breaks every tie."""
    p = v; out = []
    for f in rule:
        g = {}
        for s, val in f.items():
            g[s] = 1 if val == 1 else -1          # phantom against x: only a strict win counts
            g[s | {p}] = 1 if val >= 0 else -1    # phantom for x: a tie goes to x
        out.append(g)
    return tuple(out)

def to_tied(rule, v):
    p = v; out = []
    for g in rule:
        f = {}
        for s in coalitions(v):
            against, for_ = g[s], g[s | {p}]       # outcome with the phantom against x, for x
            f[s] = 1 if against == 1 else -1 if for_ == -1 else 0
        out.append(f)
    return tuple(out)

def main(max_v):
    for v in range(1, max_v + 1):
        T = tied_rules(v); S = strict_rules(v + 1)
        Skeys = {key(r) for r in S}
        images = [to_strict(r, v) for r in T]
        ok_into = all(key(g) in Skeys for g in images)
        back = all(key(to_tied(g, v)) == key(r) for r, g in zip(T, images))
        Tkeys = {key(r) for r in T}
        ok_onto = all(key(to_tied(g, v)) in Tkeys for g in S)
        print(f"v = {v}: {len(T)} rules with ties on {v} voter(s); {len(S)} strict rules on {v + 1}; "
              f"every image strict and fair: {ok_into}; F -> G -> F identity: {back}; "
              f"every strict rule read back to a rule with ties: {ok_onto}")

if __name__ == "__main__":
    main(int(sys.argv[1]) if len(sys.argv) > 1 else 2)
