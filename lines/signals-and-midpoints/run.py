"""Run the firing-squad construction of the article (p53-p55) as its figures draw it.

Model, not automaton. The article's figures 5 and 6 draw each signal of speed m as a
straight line in the space-time plane: one cell every m units of time. This script
follows those lines exactly (rational arithmetic), and applies the printed rules at
their crossings. It does not build the finite automaton's transition table; fn-16 only
asserts that one exists. Where the printed rules leave a decision open, the decision is
a named option below, and `python3 run.py table` shows what each choice gives.

  python3 run.py fig5      line of 5, printed rules a), b), c)
  python3 run.py fig6      ring of 8, printed rules a'), b'), c')
  python3 run.py 10        line of 10 (any n); `python3 run.py 10 ring` for a ring
  python3 run.py aprime    ring of 8 with a') and b') applied at emitters, no reflection;
                           then the ring sizes up to 48 that this reading completes
  python3 run.py table     fire times for lines and rings of many sizes, under each option

Standard library only.

Options (each is a decision the printed rules do not make):
  stop    'absorb'  a signal ends when it reaches an emitter or crosses another signal
          'pass'    signals pass through crossings and emitters; they end only at the
                    ends of the line (rule a)
  reflect False     an emitter that a signal reaches does nothing more
          True      an emitter that a signal reaches sends it back, same speed (fig. 6
                    draws this at automata 1 and 5; rules a'-c' do not state it)
  reemit  False     (with reflect False) a crossing on an automaton that is already an
                    emitter makes nothing
          True      ... it re-emits the signals that met there in both directions:
                    rules a'), b') read as holding where an emitter already stands
                    (added by the reading of 28 November; `python3 run.py aprime`)
  when    'ceil'    a crossing between two automata, at a fractional time, makes its two
                    emitters at the next whole time
          'floor'   ... at the previous whole time (not causal; shown for contrast)
"""
from fractions import Fraction as F
import sys


class Ray:
    __slots__ = ("x0", "t0", "d", "m", "alive", "kind", "at_em")

    def __init__(self, x0, t0, d, m, kind=None):
        self.x0, self.t0, self.d, self.m = F(x0), F(t0), d, m
        self.alive = True
        self.at_em = False
        self.kind = kind if kind is not None else m

    def x(self, t):
        return self.x0 + self.d * (F(t) - self.t0) / self.m


def run(n, ring=False, speeds=None, stop="absorb", reflect=False, when="ceil",
        emit_rule="all", horizon=None, trace=False, reemit=False):
    """Return (fire time of each automaton, emitter time of each, log of events).

    The line has automata 0..n-1 (printed as 1..n); the general is automaton 0.
    emit_rule: 'all'  a new emitter sends every speed in `speeds` (line, p53);
               'same' a new emitter sends back the signals that met there (ring, a'/b').
    """
    L = n - 1
    if speeds is None:
        # Slower signals than 2n cannot meet anything before the fire time; leave them out.
        speeds = [1, 3] if ring else [2 ** k - 1 for k in range(1, 12) if 2 ** k - 1 <= 2 * n]
    horizon = horizon if horizon is not None else 4 * n + 8
    em = [None] * n          # time at which each automaton becomes an emitter
    rays = []
    log = []

    def is_em(c, t):
        return em[c % n] is not None and em[c % n] <= t

    def make_emitter(c, t, kinds, why):
        c %= n
        if em[c] is not None and em[c] <= t:
            return
        em[c] = t
        log.append((t, c, why))
        for d in (-1, +1):
            if not ring and ((c == 0 and d == -1) or (c == L and d == +1)):
                continue                      # an end emits inwards only
            nb = (c + d) % n
            if em[nb] is not None and em[nb] <= t:
                continue                      # nothing to mark between adjacent emitters
            for k in kinds:
                rays.append(Ray(c, t, d, k))

    make_emitter(0, 0, speeds, "general")
    t_now = F(0)
    while True:
        live = [r for r in rays if r.alive]
        if not live:
            break
        # Next event time: a ray arriving at a whole cell, or two rays crossing.
        cand = []
        for r in live:
            # next whole cell strictly after t_now
            k = (t_now - r.t0) // r.m + 1
            cand.append(r.t0 + k * r.m)
        for i, a in enumerate(live):
            for b in live[i + 1:]:
                if a.d == b.d:
                    continue
                # a.x(t) - b.x(t) = j*n (ring) or 0 (line)
                pa, pb = F(a.d, a.m), F(b.d, b.m)
                base = a.x0 - pa * a.t0 - (b.x0 - pb * b.t0)
                tmin = max(a.t0, b.t0, t_now)
                js = [0]
                if ring:
                    # smallest t > tmin: t = (j*n - base)/(pa - pb)
                    s = pa - pb
                    j0 = (base + s * tmin) // n
                    js = [j0 - 1, j0, j0 + 1, j0 + 2]
                for j in js:
                    t = (j * n - base) / (pa - pb)
                    if t > tmin:
                        cand.append(t)
        t = min(cand)
        if t > horizon:
            break
        t_now = t
        live = [r for r in rays if r.alive]
        # 1. Arrivals at whole cells.
        for r in live:
            if (t - r.t0) % r.m != 0 or t == r.t0:
                continue
            c = r.x(t)
            if not ring and (c <= 0 or c >= L):
                r.alive = False
                end = 0 if c <= 0 else L
                if is_em(end, t):
                    if reflect:
                        rays.append(Ray(end, t, -r.d, r.m, r.kind))
                else:
                    make_emitter(end, t, speeds if emit_rule == "all" else [r.kind],
                                 "rule a: signal %d reaches the end" % r.m)
                continue
            if is_em(int(c), t):
                if reemit and not reflect:
                    r.at_em = True            # held until crossings at t are seen
                    continue
                if stop == "absorb" or reflect:
                    r.alive = False
                if reflect:
                    rays.append(Ray(c, t, -r.d, r.m, r.kind))
        # 2. Crossings at time t among rays still alive.
        live = [r for r in rays if r.alive and r.t0 < t]
        met = []
        for i, a in enumerate(live):
            for b in live[i + 1:]:
                if a.d == b.d:
                    continue
                xa, xb = a.x(t), b.x(t)
                if ((xa - xb) % n != 0) if ring else (xa != xb):
                    continue
                met.append((a, b, xa % n if ring else xa))
        for a, b, x in met:
            if stop == "absorb":
                a.alive = b.alive = False
            kinds = speeds if emit_rule == "all" else sorted({a.kind, b.kind})
            why = "signals %d and %d cross" % (a.m, b.m)
            if x.denominator == 1:
                c = int(x)
                if reemit and is_em(c, t):
                    # a'/b') read as holding where an emitter already stands: it sends
                    # the signals that met there back in both directions
                    for d in (-1, +1):
                        for k in kinds:
                            rays.append(Ray(c, t, d, k))
                    log.append((t, c % n, why + " at an emitter: re-emits " + str(kinds)))
                elif not is_em(c, t):
                    make_emitter(c, t, kinds, why + " at the automaton")
            else:
                te = t.__ceil__() if when == "ceil" else t.__floor__()
                for c in (x.__floor__(), x.__ceil__()):
                    if not is_em(c, te):
                        make_emitter(c, F(te), kinds, why + " between %d and %d at t=%s"
                                     % (x.__floor__() % n + 1, x.__ceil__() % n + 1, t))
        for r in rays:
            if getattr(r, "at_em", False):
                r.alive = False
                r.at_em = False
    # Rule c, applied locally: an automaton fires at T+1, where T is the first time at
    # which it and all its neighbours are emitters.
    fire = []
    for c in range(n):
        nbs = [c, (c - 1) % n, (c + 1) % n] if ring else [x for x in (c - 1, c, c + 1) if 0 <= x <= L]
        ts = [em[x] for x in nbs]
        fire.append(None if None in ts else int(max(ts)) + 1)
    return fire, em, log


def show(n, ring, **kw):
    fire, em, log = run(n, ring=ring, **kw)
    print("%s of %d, options %s" % ("ring" if ring else "line", n, kw or "default"))
    for t, c, why in sorted(log, key=lambda e: (e[0], e[1])):
        verb = "(already an emitter)" if "re-emits" in why else "becomes an emitter"
        print("  t=%-5s automaton %d %s (%s)" % (t, c + 1, verb, why))
    print("  fire times by automaton:", fire)
    return fire


def table(top=48):
    """For each size: the local fire times (rule c read automaton by automaton) and the
    global one (rule c read as 'once every automaton is an emitter': last emitter + 1)."""
    variants = [
        ("line", False, dict(stop="absorb", reflect=False, when="ceil")),
        ("line", False, dict(stop="absorb", reflect=False, when="floor")),
        ("ring", True, dict(stop="absorb", reflect=True, emit_rule="same")),
    ]
    for name, ring, kw in variants:
        print("%s %s" % (name, kw))
        local_bad, global_bad, rows = [], [], []
        for n in range(2, top + 1):
            fire, em, _ = run(n, ring=ring, **kw)
            if None in em:
                rows.append("%d:never" % n)
                continue
            g = int(max(em)) + 1
            sync = len(set(fire)) == 1
            rows.append("%d:%d%s" % (n, g, "" if sync else "*"))
            if not sync:
                local_bad.append(n)
            if not ring and g != 2 * n - 2:
                global_bad.append(n)
        print("  n:global fire time (* = read locally, some automata fire earlier)")
        for i in range(0, len(rows), 12):
            print("   ", "  ".join(rows[i:i + 12]))
        print("  n where the local reading is not simultaneous:", local_bad or "none")
        if not ring:
            print("  n where the global fire time != 2n-2:", global_bad or "none")


if __name__ == "__main__":
    what = sys.argv[1] if len(sys.argv) > 1 else "fig5"
    if what == "fig5":
        show(5, False)
    elif what == "fig6":
        show(8, True, reflect=True, emit_rule="same")
        show(8, True, reflect=False, emit_rule="same")
    elif what == "aprime":
        show(8, True, reemit=True, emit_rule="same")
        done = []
        for n in range(2, 49):
            fire, em, _ = run(n, ring=True, reemit=True, emit_rule="same")
            if None not in em:
                done.append("%d:%d%s" % (n, int(max(em)) + 1, "" if len(set(fire)) == 1 else "*"))
        print("ring sizes 2-48 completed under this reading (n:fire, * = not simultaneous):")
        print("   ", "  ".join(done))
        print("  every other size stalls: some automaton never becomes an emitter")
    elif what == "table":
        table()
    else:
        n = int(what)
        if len(sys.argv) > 2 and sys.argv[2] == "ring":
            show(n, True, reflect=True, emit_rule="same")
        else:
            show(n, False)
