"""Is run.py's reading of rule b) local?  A cell-by-cell version of run.py, tested.

run.py follows each signal as an exact line in space-time and finds crossings by global
arithmetic. This script asks whether the same run can be produced cell by cell, each cell
seeing only a bounded window of its neighbours, with finite information per signal.

What each cell holds at a whole time t (the model's "state"; not yet a transition table):
  * whether it is an emitter;
  * for each signal on it: direction d (+1 or -1), speed m, phase k in 0..m-1.
A signal of speed m on cell c with phase k is at the exact place c + d*k/m. This is the
article's own S1..Sm (p53): S_{k+1} is phase k. Nothing else is stored. In particular no
cell stores time, its own index, or n.

Why that is enough to place crossings: in run.py every emitter is born at a whole cell
and a whole time (on an automaton, because two lines with integer starts and speeds 1/m
meet at an integer place only at an integer time; between two automata, because run.py
makes the pair of emitters at the next whole time). So every signal starts at phase 0 on
a whole cell, and its place at any whole time is cell + phase/m exactly.

One step (t to t+1), with run.py's default options (stop='absorb', reflect=False,
when='ceil', emit_rule='all'):
  1. crossings strictly inside (t, t+1), in time order, and meetings at t+1 at a
     fractional place: the two signals end; the two automata either side become
     emitters at t+1;
  2. at t+1, a signal arriving on a whole cell ends there if the cell is an end (rule a:
     the end becomes an emitter) or already an emitter (counting those made in 1.);
  3. at t+1, two opposite signals on the same whole cell end; the cell becomes an emitter;
  4. every new emitter sends every speed both ways, inward only at an end, and not
     towards a neighbour that is an emitter at t+1. (run.py makes this choice in the order
     emitters happen to be made; here it is symmetric. Only emitter times are compared.)

The test: for each cell c, recompute its state at t+1 from the cells within radius r of c
alone (everything else erased), and compare with the full step. `python3 local.py` reports,
for each radius, the lengths at which some cell's state differs; and whether the full
cell-by-cell run gives run.py's emitter times exactly.

  python3 local.py           radii 1-3, lengths 2-48; agreement with run.py
  python3 local.py 10        one length: emitter times, run.py's and this script's
  python3 local.py edge 64   meetings at a fractional place at a whole time (handled in
                             step 1 since the pass of 28 November that answers the reading)
  python3 local.py census 48 the configuration such a meeting needs (see that pass)

Standard library only.
"""
from fractions import Fraction as F
import sys

import run as exact

# Meetings of opposite signals at a fractional place at a whole time, as (n, t, x).
# The reading of 28 November found that the earlier step let these pass unseen.
EDGE_AT_WHOLE_TIME = []


def speeds_for(n):
    return [2 ** k - 1 for k in range(1, 12) if 2 ** k - 1 <= 2 * n]


def where(sig):
    c, d, m, k = sig
    return c + F(d * k, m)


def step(n, sigs, em, t, cells=None):
    """One step. sigs: set of (cell, d, m, k); em: dict cell -> emitter time.
    cells: if given, the only cells that exist for this computation (a window).
    Returns (new sigs, new em)."""
    L = n - 1
    speeds = speeds_for(n)
    inside = (lambda c: 0 <= c <= L) if cells is None else (lambda c: c in cells)
    em = dict(em)
    alive = {s: True for s in sigs}
    pos = {s: where(s) for s in sigs}

    def is_em(c):
        return c in em
    # 1. Crossings strictly inside the unit interval. Two opposite signals, places p, q,
    # signed speeds u, v: p + u*s = q + v*s at s = (q - p)/(u - v), for 0 < s < 1.
    events = []
    lst = list(sigs)
    for i, a in enumerate(lst):
        for b in lst[i + 1:]:
            if a[1] == b[1]:
                continue
            u, v = F(a[1], a[2]), F(b[1], b[2])
            s = (pos[b] - pos[a]) / (u - v)
            x = pos[a] + u * s
            # s == 1 at a fractional place: the two lines meet between two automata at the
            # whole time t+1 (run.py: emitters at t+1 on either side). s == 1 at a whole
            # place is an on-cell meeting, left to 3. below; s == 0 was the previous step's
            # s == 1, so it cannot occur.
            if 0 < s < 1 or (s == 1 and x.denominator != 1):
                events.append((s, a, b, x))
                if s == 1:
                    EDGE_AT_WHOLE_TIME.append((n, t + 1, x))
    for s in sorted({e[0] for e in events}):
        now = [(a, b, x) for (s2, a, b, x) in events if s2 == s and alive[a] and alive[b]]
        for a, b, x in now:
            alive[a] = alive[b] = False
            for c in (x.__floor__(), x.__ceil__()):
                if inside(c) and not is_em(c):
                    em[c] = t + 1
    # Move the survivors to t+1.
    moved = []
    for s in lst:
        if not alive[s]:
            continue
        c, d, m, k = s
        k += 1
        if k == m:
            c, k = c + d, 0
        moved.append((c, d, m, k, s))
    # 2. Arrivals on whole cells.
    keep = []
    for c, d, m, k, s in moved:
        if k == 0 and (c <= 0 or c >= L):
            if inside(c) and not is_em(c):
                em[c] = t + 1                       # rule a
            continue
        if k == 0 and is_em(c):
            continue
        keep.append((c, d, m, k))
    # 3. Opposite signals on the same whole cell at t+1.
    at = {}
    for g in keep:
        if g[3] == 0:
            at.setdefault(g[0], []).append(g)
    dead = set()
    for c, gs in at.items():
        if {g[1] for g in gs} == {-1, +1}:
            dead.update(gs)
            if inside(c) and not is_em(c):
                em[c] = t + 1
    out = {g for g in keep if g not in dead}
    # 4. New emitters emit.
    for c, te in em.items():
        if te != t + 1:
            continue
        for d in (-1, +1):
            if (c == 0 and d == -1) or (c == L and d == +1):
                continue
            if is_em(c + d):
                continue
            for m in speeds:
                out.add((c, d, m, 0))
    return out, em


def run_cells(n, radius=None, horizon=None):
    """The whole run, cell by cell. If radius is given, also check every cell's next
    state against a recomputation from its window alone; return the first mismatch."""
    horizon = horizon or 4 * n + 8
    sigs = {(0, +1, m, 0) for m in speeds_for(n)}
    em = {0: 0}
    t = 0
    mismatch = None
    while sigs and t < horizon:
        new_sigs, new_em = step(n, sigs, em, t)
        if radius is not None and mismatch is None:
            for c in range(n):
                win = set(range(max(0, c - radius), min(n - 1, c + radius) + 1))
                ws = {g for g in sigs if g[0] in win}
                we = {x: v for x, v in em.items() if x in win}
                ls, le = step(n, ws, we, t, cells=win)
                if {g for g in ls if g[0] == c} != {g for g in new_sigs if g[0] == c} \
                        or le.get(c) != new_em.get(c):
                    mismatch = (t, c)
                    break
        sigs, em, t = new_sigs, new_em, t + 1
    return em, mismatch


def compare(top=48):
    same, differ = [], []
    for n in range(2, top + 1):
        _, em_x, _ = exact.run(n)
        em_c, _ = run_cells(n)
        a = [None if v is None else int(v) for v in em_x]
        b = [em_c.get(c) for c in range(n)]
        (same if a == b else differ).append(n)
    print("lengths 2-%d where the cell-by-cell run gives run.py's emitter times exactly:" % top)
    print("   ", same)
    print("  where it does not:", differ or "none")
    for r in (1, 2, 3):
        bad = []
        for n in range(2, top + 1):
            _, mm = run_cells(n, radius=r)
            if mm is not None:
                bad.append("%d (t=%d, automaton %d)" % (n, mm[0], mm[1] + 1))
        print("radius %d: lengths where some cell's next state needs more than its window:" % r)
        print("   ", bad or "none")


def stats(top=48):
    """How much a cell must hold: the largest number of signals on one cell at once,
    and the number of distinct signal states (d, m, k) seen anywhere."""
    for n in (8, 16, 32, 48):
        sigs = {(0, +1, m, 0) for m in speeds_for(n)}
        em, t, most, kinds = {0: 0}, 0, 0, set()
        while sigs and t < 4 * n + 8:
            per = {}
            for g in sigs:
                per[g[0]] = per.get(g[0], 0) + 1
                kinds.add(g[1:])
            most = max([most] + list(per.values()))
            sigs, em = step(n, sigs, em, t)
            t += 1
        print("n=%d: speeds %s; at most %d signals on one cell; %d distinct (d, m, phase)"
              % (n, speeds_for(n), most, len(kinds)))


def edge(top=64):
    """Full runs 2..top: meetings of opposite signals at a fractional place at a whole
    time (now handled in step 1), and agreement with run.py's emitter times."""
    hits, differ = {}, []
    for n in range(2, top + 1):
        del EDGE_AT_WHOLE_TIME[:]
        em_c, _ = run_cells(n)
        if EDGE_AT_WHOLE_TIME:
            hits[n] = list(EDGE_AT_WHOLE_TIME)
        _, em_x, _ = exact.run(n)
        if [None if v is None else int(v) for v in em_x] != [em_c.get(c) for c in range(n)]:
            differ.append(n)
    print("lengths 2-%d: meetings at a fractional place at a whole time:" % top, hits or "none")
    print("  lengths where the run differs from run.py:", differ or "none")


def census(top=48):
    """The configuration the reduction in the pass of 28 November needs: when a cell b
    becomes an emitter at a whole time and sends towards b-d, how many signals heading
    the other way stand in the half-open unit interval between b-d and b (b excluded)?
    Two or more there is necessary for a meeting at a fractional place at a whole time."""
    count, cases = {}, {}
    for n in range(2, top + 1):
        L = n - 1
        sigs = {(0, +1, m, 0) for m in speeds_for(n)}
        em, t = {0: 0}, 0
        while sigs and t < 4 * n + 8:
            new_sigs, new_em = step(n, sigs, em, t)
            for b, te in new_em.items():
                if te != t + 1:
                    continue
                for d in (-1, +1):
                    if (b == 0 and d == -1) or (b == L and d == +1) or (b + d) in new_em:
                        continue
                    lo, hi = (b - 1, b) if d == -1 else (b, b + 1)
                    opp = [g for g in new_sigs if g[1] == -d and lo <= where(g) <= hi
                           and where(g) != b]
                    count[len(opp)] = count.get(len(opp), 0) + 1
                    if len(opp) >= 2:
                        cases.setdefault(n, []).append((t + 1, b + 1, sorted(opp)))
            sigs, em, t = new_sigs, new_em, t + 1
    print("lengths 2-%d: emissions, by number of opposite signals in the adjacent unit interval:"
          % top, dict(sorted(count.items())))
    print("  emissions with two or more:", cases or "none")


if __name__ == "__main__":
    if len(sys.argv) > 1 and sys.argv[1] in ("edge", "census"):
        top = int(sys.argv[2]) if len(sys.argv) > 2 else (64 if sys.argv[1] == "edge" else 48)
        (edge if sys.argv[1] == "edge" else census)(top)
    elif len(sys.argv) > 1:
        n = int(sys.argv[1])
        _, em_x, _ = exact.run(n)
        em_c, _ = run_cells(n)
        print("run.py   ", [None if v is None else int(v) for v in em_x])
        print("local.py ", [em_c.get(c) for c in range(n)])
    else:
        compare()
        stats()
