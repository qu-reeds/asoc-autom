#!/usr/bin/env python3
"""The midpoint b of the 1972 network firing squad (Rosenstiehl, Fiksel and Holliger, section 3.7, p. 249).

Part D  On random networks: the walk's passages form a ring of 2n - 2 two-limbed cells (the chapter's
        pairs (r_B^i, r_A^{i+1})); the general's cell is passage 0 of a; the chapter's b, P^1 rho(l_{n-1}),
        is the automaton of passage n - 1. Measures how far b lies from a (so whether b could know it is b
        at t = 2, when exception (1) fires at a), how often b is a itself, and checks that passage n - 1 is
        the only cell that the two first signals, launched at t = 2 in opposite directions, reach together.
Part E  The article's own line rules a), b), c) (p53), run at signal level by ../signals-and-midpoints/run.py,
        on a line of n and on a ring of 2n - 2 with the general at cell 0: are the emitter times of the ring
        those of two copies of the line, mirror images about the axis through cells 0 and n - 1?

No argument: prints a summary. Deterministic (fixed seeds). Standard library only.
"""
import os
import random
import sys

here = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, here)
from run import random_network, tree_automaton, entrance_limbs, distances, walk  # noqa: E402


def part_d(trials=2000):
    rng = random.Random(1972)
    far, is_a, total, dist_hist = 0, 0, 0, {}
    for _ in range(trials):
        n, d = rng.randrange(2, 40), rng.randrange(2, 6)
        p = random_network(n, d, rng)
        a = rng.randrange(n)
        state, _ = tree_automaton(n, d, p, a)
        V = entrance_limbs(n, d, p, a, state)
        word, _ = walk(n, d, p, a, V)
        L = len(word)
        assert L == 2 * n - 2
        # cell j = passage j: enters by the limb joined to word[j-1], leaves by word[j]
        cells = [(word[j][0], p[word[j - 1]][1], word[j][1]) for j in range(L)]
        assert cells[0][0] == a
        for j in range(L):
            assert p[word[j - 1]][0] == word[j][0], "a passage enters and leaves the same automaton"
        b = p[word[n - 2]][0]                           # the chapter's b = P^1 rho(l_{n-1}), l 1-indexed
        assert b == cells[n - 1][0]
        assert cells[n - 1][1] == p[word[n - 2]][1] and cells[n - 1][2] == word[n - 1][1]  # r_B^i, r_A^{i+1}
        # first signals, unit speed, launched from cell 0 at t = 2 both ways
        arrive = {}
        for j in range(1, L):
            arrive[j] = (2 + j, 2 + (L - j))
        both = [j for j in arrive if arrive[j][0] == arrive[j][1]]
        assert both == [n - 1] and arrive[n - 1][0] == n + 1
        dist = distances(n, d, p, a)
        total += 1
        dist_hist[dist[b]] = dist_hist.get(dist[b], 0) + 1
        if dist[b] > 2:
            far += 1
        if b == a:
            is_a += 1
    return total, far, is_a, dict(sorted(dist_hist.items()))


def part_e(top=30):
    sys.path.insert(0, os.path.join(here, "..", "signals-and-midpoints"))
    import importlib.util
    spec = importlib.util.spec_from_file_location("sm_run", os.path.join(here, "..", "signals-and-midpoints", "run.py"))
    sm = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(sm)
    rows, bad = [], []
    for n in range(3, top + 1):
        sp = [2 ** k - 1 for k in range(1, 12) if 2 ** k - 1 <= 2 * n]
        for when in ("ceil", "floor"):
            _, el, _ = sm.run(n, ring=False, speeds=sp, when=when)
            _, er, _ = sm.run(2 * n - 2, ring=True, speeds=sp, when=when, emit_rule="all")
            L = 2 * n - 2
            same = all(er[j] == el[j] for j in range(n)) and all(er[L - j] == el[j] for j in range(1, n - 1))
            fl = None if None in el else int(max(el)) + 1
            fr = None if None in er else int(max(er)) + 1
            rows.append((n, when, same, fl, fr))
            if not same:
                bad.append((n, when))
    return rows, bad


if __name__ == "__main__":
    total, far, is_a, hist = part_d()
    print("D: %d random networks. Passage n-1 is the only cell reached by both first signals at once, at t = n+1: holds in all." % total)
    print("   b farther than 2 from a (cannot know it is b at t = 2): %d of %d; b is a itself: %d" % (far, total, is_a))
    print("   distance of b from a -> count:", hist)
    rows, bad = part_e()
    print("E: line of n vs ring of 2n-2 (article's rules a-c, both discretisations), n = 3..30:",
          "emitter times identical, mirror-symmetric, in every case" if not bad else "mismatches %s" % bad)
    print("   global fire time (last emitter + 1), ceil:", [(n, fl) for n, w, s, fl, fr in rows if w == "ceil"][:14])
