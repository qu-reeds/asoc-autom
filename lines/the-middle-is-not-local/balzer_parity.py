#!/usr/bin/env python3
"""Rule b) read as Balzer 1969 (p. 24) reads the parity: a test for the line's open thread.

    python3 balzer_parity.py 48

It reuses `../signals-and-midpoints/firing_squad.py` (Signal, crossing, and its run as the
baseline) and changes one thing, where a meeting of two opposite signals ON an automaton puts
its emitter(s):

  'cell'    that automaton (firing_squad.py's default, reading 0);
  'phase'   the continuous crossing point, from the slower signal's phase (its reading 4);
  'balzer'  only for a speed-1/speed-3 meeting, Balzer's parity rule: slow signal in phase S1
            -> that automaton alone; in S3 -> it and its neighbour in the slow signal's
            direction (away from whoever sent it); S2 -> that automaton (counted, see output).
            Every other meeting: that automaton.
  'balzer+phase'  Balzer's rule for 1/3 meetings, the continuous reading for the others.

Everything else is firing_squad.py's default reading (opposite pairs, 'after', local firing).
The copy of run() below is checked against firing_squad.run for 'cell' and 'phase' first.
"""
import os
import sys
from collections import Counter
from fractions import Fraction
from itertools import combinations

sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "signals-and-midpoints"))
import firing_squad as fs  # noqa: E402

PHASES = Counter()


def place_cells(a, b, t, place):
    ca = a.cell(t)
    if place == "cell" or a.dir == b.dir:
        return (ca,)
    slow, fast = (a, b) if a.m > b.m else (b, a)
    if place in ("balzer", "balzer+phase") and {a.m, b.m} == {1, 3}:
        ph = (t - slow.t0) % 3 + 1
        PHASES[ph] += 1
        if ph == 3 and 0 <= ca + slow.dir < slow.n:
            return (ca, ca + slow.dir)
        return (ca,)
    if place in ("phase", "balzer+phase"):
        x = fs.crossing(a, b)
        lo = x.numerator // x.denominator
        if x == lo:
            return (lo,)
        if x - lo == Fraction(1, 2):
            return (lo, lo + 1)
        return (round(x),)
    return (ca,)


def run(n, place):
    """firing_squad.run for the line, defaults, with the placement of meetings made pluggable."""
    speeds = tuple(2 ** k - 1 for k in range(1, max(2, n.bit_length() + 2)))
    tmax = 4 * n + 8
    emitter = [None] * n
    signals = []

    def make_emitter(c, t, kinds):
        if emitter[c] is not None:
            return
        emitter[c] = t
        for d in (1, -1):
            if 0 <= c + d < n:
                for m in kinds:
                    signals.append(fs.Signal(c, t, d, m, n, False))

    fs.signals = signals  # Signal.cell reads nothing global, but keep parity with the original
    make_emitter(0, 0, speeds)
    for t in range(1, tmax):
        pending = []
        live = [s for s in signals if s.cell(t) is not None]
        for s in live:
            if s.arrives(t) and s.cell(t) in (0, n - 1):
                pending.append((s.cell(t), t))
        for a, b in combinations(live, 2):
            if a.dir == b.dir:
                continue
            ca, cb = a.cell(t), b.cell(t)
            pa, pb = a.cell(t - 1), b.cell(t - 1)
            if ca == cb and (a.arrives(t) or b.arrives(t)) and not (pa == pb and pa is not None):
                for c in place_cells(a, b, t, place):
                    pending.append((c, t))
            elif pa is not None and pb is not None and pa == cb and pb == ca and ca != cb:
                for c in (ca, cb):
                    pending.append((c, t))
        for c, te in sorted(pending, key=lambda p: p[1]):
            make_emitter(c, te, speeds)
        if all(e is not None for e in emitter) and t > max(emitter) + 1:
            break
    if any(e is None for e in emitter):
        return None
    return [max([emitter[c]] + [emitter[x] for x in (c - 1, c + 1) if 0 <= x < n]) + 1 for c in range(n)]


def label(fire, n):
    if fire is None:
        return "never"
    lo, hi = min(fire), max(fire)
    return (f"{lo}" if lo == hi else f"{lo}..{hi}!") + ("=" if lo == hi == 2 * n - 2 else "")


if __name__ == "__main__":
    N = int(sys.argv[1]) if len(sys.argv) > 1 else 48
    for place in ("cell", "phase"):
        for n in range(2, N + 1):
            assert run(n, place) == fs.run(n, place=place)[1], (place, n)
    print(f"copy agrees with firing_squad.run for 'cell' and 'phase', n = 2..{N}")
    places = ("cell", "phase", "balzer", "balzer+phase")
    ok = {p: [] for p in places}
    print("   n  " + "".join(f"{p:>14}" for p in places))
    for n in range(2, N + 1):
        row = []
        for p in places:
            s = label(run(n, p), n)
            if s.endswith("="):
                ok[p].append(n)
            row.append(f"{s:>14}")
        print(f"{n:>4}  " + "".join(row))
    for p in places:
        print(f"{p}: fire together at 2n - 2 for {len(ok[p])} of {N - 1}: {ok[p]}")
    print("phase of the slow signal at speed-1/speed-3 meetings on an automaton (all runs):", dict(PHASES))
