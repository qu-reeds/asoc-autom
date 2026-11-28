#!/usr/bin/env python3
"""Run the article's firing-squad rules as printed (p53..p55), standard library only.

    python3 firing_squad.py figures      # figure 5 (line of 5) and figure 6 (ring of 8)
    python3 firing_squad.py sweep 64     # fire times for lines and rings of 2..64
    python3 firing_squad.py line 12      # space-time diagram of one line (or: ring 12)

The rules leave some things open. Each is a named choice below; the defaults are the
reading that reproduces both figures, and `sweep` reports what the other readings give.

What the article fixes (p53):
  * A signal of speed m holds each automaton for m units (states S1..Sm), then passes
    to the next: emitted at cell c at time t0, it is at cell c + j*dir during
    [t0 + j*m, t0 + j*m + m - 1].
  * The line: an emitter sends speeds 1, 3, 7, ..., 2^k - 1. (a) a signal reaching an end
    makes it an emitter; (b) where two signals meet, one emitter appears (meeting at an
    automaton) or two (meeting between two); (c) when every automaton is an emitter and
    has all its neighbours as emitters, the next time is "fire".
  * The ring of eight: speeds 1 and 3 only. (a') two identical signals meeting make one or
    two emitters sending that signal back both ways; (b') two different signals meeting
    make emitters sending both signals both ways; (c') as (c).

What it leaves open (the choices):
  pairs      which meetings count: 'opposite' (signals travelling towards each other) or
             'any' (also a faster signal overtaking a slower one going the same way).
  edge_time  when a meeting between two automata creates its two emitters: 'after' (the
             time step at which the crossing completes) or 'before' (the step at which the
             two signals stood on neighbouring automata, about to cross).
  firing     'local': an automaton fires one step after it and its neighbours are first all
             emitters (all a finite automaton can see); 'global': everyone fires one step
             after all are emitters (the article's words, read literally; no automaton can
             check it).
  place      where a meeting at an automaton puts its emitter(s): 'cell' (that automaton) or
             'phase' (read the slower signal's state S1..Sm: the continuous crossing point; two
             emitters if it falls half-way between automata, else the nearest automaton).
  emit       what a new emitter on the line sends: 'all' (every speed, both ways, inward
             only at an end) is the default reading of p53.
"""
import sys
from fractions import Fraction
from itertools import combinations


class Signal:
    __slots__ = ("origin", "t0", "dir", "m", "n", "ring")

    def __init__(self, origin, t0, d, m, n, ring):
        self.origin, self.t0, self.dir, self.m, self.n, self.ring = origin, t0, d, m, n, ring

    def step(self, t):
        """How many cells the signal has advanced by time t, or None before it exists."""
        return None if t < self.t0 else (t - self.t0) // self.m

    def cell(self, t):
        j = self.step(t)
        if j is None:
            return None
        if self.ring:
            return None if j > self.n else (self.origin + self.dir * j) % self.n
        c = self.origin + self.dir * j
        return c if 0 <= c < self.n else None

    def arrives(self, t):
        """True if the signal entered its present cell at exactly time t (state S1)."""
        j = self.step(t)
        return j is not None and j > 0 and (t - self.t0) % self.m == 0 and self.cell(t) is not None


def crossing(a, b):
    """Point where two opposite signals would cross if they moved continuously."""
    # a.origin + a.dir*(t - a.t0)/a.m == b.origin + b.dir*(t - b.t0)/b.m, solved for t, then x
    ka, kb = Fraction(a.dir, a.m), Fraction(b.dir, b.m)
    t = (b.origin - kb * b.t0 - a.origin + ka * a.t0) / (ka - kb)
    return a.origin + ka * (t - a.t0)


def run(n, ring=False, pairs="opposite", edge_time="after", firing="local", place="cell", tmax=None):
    """Return (emitter_time per cell, fire_time per cell, events)."""
    speeds = (1, 3) if ring else tuple(2 ** k - 1 for k in range(1, max(2, n.bit_length() + 2)))
    tmax = tmax or 4 * n + 8
    emitter = [None] * n
    signals = []
    events = []

    def make_emitter(c, t, kinds, why):
        if emitter[c] is not None:
            return
        emitter[c] = t
        events.append((t, c, why))
        dirs = (1, -1)
        if not ring:
            dirs = tuple(d for d in dirs if 0 <= c + d < n)
        for d in dirs:
            for m in kinds:
                signals.append(Signal(c, t, d, m, n, ring))

    make_emitter(0, 0, speeds, "general")
    for t in range(1, tmax):
        pending = []
        live = [s for s in signals if s.cell(t) is not None]
        # (a) a signal reaching an end of the line
        if not ring:
            for s in live:
                if s.arrives(t) and s.cell(t) in (0, n - 1):
                    pending.append((s.cell(t), t, speeds, "end"))
        # (b) / (a') / (b') meetings
        for a, b in combinations(live, 2):
            if a.dir == b.dir and pairs == "opposite":
                continue
            kinds = speeds
            if ring:
                kinds = (a.m,) if a.m == b.m else (1, 3)
            ca, cb = a.cell(t), b.cell(t)
            pa, pb = a.cell(t - 1), b.cell(t - 1)
            if ca == cb and (a.arrives(t) or b.arrives(t)) and not (pa == pb and pa is not None):
                cells = (ca,)
                if place == "phase" and a.dir != b.dir and not ring:
                    # Where the two would cross if they moved continuously (x = origin + dir*(t - t0)/m):
                    # the phase S1..Sm of the slower signal says how far into the cell they meet.
                    x = crossing(a, b)
                    lo = x.numerator // x.denominator
                    if x == lo:
                        cells = (lo,)
                    elif x - lo == Fraction(1, 2):
                        cells = (lo, lo + 1)
                    else:
                        cells = (round(x),)
                for c in cells:
                    pending.append((c, t, kinds, f"meet m={a.m},{b.m}"))
            elif a.dir != b.dir and pa is not None and pb is not None and pa == cb and pb == ca and ca != cb:
                te = t if edge_time == "after" else t - 1
                for c in (ca, cb):
                    pending.append((c, te, kinds, f"cross m={a.m},{b.m}"))
        for c, te, kinds, why in sorted(pending, key=lambda p: p[1]):
            make_emitter(c, te, kinds, why)
        if all(e is not None for e in emitter) and t > max(emitter) + 1:
            break

    def nbrs(c):
        if ring:
            return ((c - 1) % n, (c + 1) % n)
        return tuple(x for x in (c - 1, c + 1) if 0 <= x < n)

    if any(e is None for e in emitter):
        return emitter, [None] * n, events
    if firing == "global":
        fire = [max(emitter) + 1] * n
    else:
        fire = [max([emitter[c]] + [emitter[x] for x in nbrs(c)]) + 1 for c in range(n)]
    return emitter, fire, events


def diagram(n, ring=False, **kw):
    emitter, fire, events = run(n, ring, **kw)
    T = max(f for f in fire if f is not None) if all(fire) else 4 * n
    print(("ring" if ring else "line") + f" of {n}: 'E' emitter, 'F' fire")
    print("   t  " + "".join(f"{c + 1:>3}" for c in range(n)))
    for t in range(T + 1):
        row = []
        for c in range(n):
            if fire[c] is not None and t >= fire[c]:
                row.append("  F")
            elif emitter[c] is not None and t >= emitter[c]:
                row.append("  E")
            else:
                row.append("  .")
        print(f"{t:>4}  " + "".join(row))
    for t, c, why in events:
        print(f"  t={t:>3}: automaton {c + 1} becomes an emitter ({why})")


def sweep(N):
    choices = [
        dict(pairs="opposite", edge_time="after", firing="local"),
        dict(pairs="opposite", edge_time="before", firing="local"),
        dict(pairs="any", edge_time="after", firing="local"),
        dict(pairs="opposite", edge_time="after", firing="global"),
        dict(pairs="opposite", edge_time="after", firing="local", place="phase"),
    ]
    for ring in (False, True):
        print(("RING (speeds 1 and 3)" if ring else "LINE (speeds 2^k - 1)") +
              f": n, then per reading: fire time ('!' if automata fire at different times)" +
              ("" if ring else ", '=' if it equals 2n - 2"))
        for i, ch in enumerate(choices):
            print(f"  reading {i}: {ch}")
        for n in range(2 if not ring else 3, N + 1):
            cells = []
            for ch in choices:
                _, fire, _ = run(n, ring, **ch)
                if any(f is None for f in fire):
                    cells.append("never")
                    continue
                s = f"{min(fire)}" if min(fire) == max(fire) else f"{min(fire)}..{max(fire)}!"
                if not ring and min(fire) == max(fire) == 2 * n - 2:
                    s += "="
                cells.append(s)
            print(f"  {n:>3}  " + "  ".join(f"{c:>10}" for c in cells))


if __name__ == "__main__":
    cmd = sys.argv[1] if len(sys.argv) > 1 else "figures"
    if cmd == "figures":
        diagram(5)
        print()
        diagram(8, ring=True)
    elif cmd == "sweep":
        sweep(int(sys.argv[2]) if len(sys.argv) > 2 else 40)
    elif cmd in ("line", "ring"):
        diagram(int(sys.argv[2]), ring=(cmd == "ring"))
