"""What the search of p59-p60 does when the terminal does not excite x and y at the same unit of time.

Built on the reading of the rules in ../a-society-of-words/fiksel_net.py (same conventions, rule 2
superseding rule 3 as Fiksel's report has it, p. 17); not Fiksel's code. One change: rule 1(b) is
applied d units of time after rule 1(a). A delay d models what a self-synchronising network
(Rosenstiehl, Fiksel and Holliger 1972, pp. 228-230) would do if the terminal latched the two
excitations and x and y took them up at different local ages: every automaton's sequence of
states is that of the synchronous network, but y's front starts d ticks late.

Also run: a "latched" variant (ours, not the article's) in which a limb, once it has carried k_i,
keeps a mark of it, and conditions 4(a)/4(b) are tested on the marks rather than on signals
received at the same instant. Its point is only to show which part of the timing is needed for
soundness and which for completeness.
Run:  python3 lines/a-squad-without-a-clock/offset_terminal.py
"""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", "a-society-of-words"))
from fiksel_net import inv, limbs, FIG8, RETRO, DOUBLE

def run(arcs, x, q, y, d=0, tmax=None, latched=False, kmax=None):
    """d: delay of rule 1(b) after rule 1(a). kmax: highest index a limb state may carry
    (the article's E_0 stops at alpha/2; None means no ceiling). Returns the events of condition 4."""
    n = len(q)
    A = lambda i: q[i - 1]
    L = limbs(arcs)
    seen1, seen2 = set(), set()                  # latched marks: (z, k) a front of type i has reached z with index k
    def set_limbs(new, z, label, val):
        if kmax is not None and val[0] > kmax:   # no such state in E_0: the front cannot be written
            return
        for j, (_, lab) in enumerate(L.get(z, [])):
            if lab == label:
                old = new.get((z, j))
                if old and old != val:
                    new[(z, j)] = (val[0], "12") if old[0] == val[0] else ("CONFLICT", old, val)
                else:
                    new[(z, j)] = val
    state = {}
    set_limbs(state, x, A(1), (1, "1"))          # rule 1(a) at t = 0 -> limbs set at t = 1
    if d == 0:
        set_limbs(state, y, inv(A(n)), (1, "2"))
    tmax = tmax or n + 2 * d + 4
    events = []
    for t in range(1, tmax + 1):
        new = {}
        if d and t == d:                         # rule 1(b), d units late
            set_limbs(new, y, inv(A(n)), (1, "2"))
        for z in L:
            got1, got2 = set(), set()
            for j, (w, _) in enumerate(L[z]):
                for jj, (w2, _) in enumerate(L[w]):
                    if w2 == z and (w, jj) in state and state[(w, jj)][0] != "CONFLICT":
                        k, i = state[(w, jj)]
                        if i in ("1", "12"): got1.add((k, j))
                        if i in ("2", "12"): got2.add((k, j))
            ks1 = {k for k, _ in got1}; ks2 = {k for k, _ in got2}
            if latched:
                seen1 |= {(z, k) for k in ks1}; seen2 |= {(z, k) for k in ks2}
                # a word reached by A_1..A_k from x and by A_n^-1..A_(k+1)^-1 from y, at any times
                for (zz, k) in list(seen1):
                    if zz == z and (z, n - k) in seen2:
                        events.append((t, z, "latched", k))
            else:
                for k in ks1:
                    if (n - k) in ks2:
                        events.append((t, z, "4(a)", k))
                for k, j in got1:
                    s = state.get((z, j))
                    if s and s[0] != "CONFLICT" and s[1] in ("2", "12") and s[0] == n - k + 1:
                        events.append((t, z, "4(b)", k))
            for k in ks1:
                if k < n: set_limbs(new, z, A(k + 1), (k + 1, "1"))
            for k in ks2:
                if k < n: set_limbs(new, z, inv(A(n - k)), (k + 1, "2"))
        state = new
        if events:
            break
    return events

# A plain chain x -A-> v1 -A-> ... -A-> y of length n, the simplest place to see the meeting move.
def chain(n):
    names = ["x"] + [f"v{i}" for i in range(1, n)] + ["y"]
    return [(names[i], names[i + 1], "A") for i in range(n)]

CASES = [
    ("chain of 4, (x, AAAA, y)", chain(4), "x", ["A"] * 4, "y"),
    ("chain of 5, (x, AAAAA, y)", chain(5), "x", ["A"] * 5, "y"),
    ("Fig. 8, (robin, EH, wings)", FIG8, "robin", ["E", "H"], "wings"),
    ("Fig. 8, (rabbit, ECH, stomach)", FIG8, "rabbit", ["E", "C", "H"], "stomach"),
    ("p59 figure, (x, A1 A2 A2^-1 A4, y)", RETRO, "x", ["A1", "A2", "A2^-1", "A4"], "y"),
    ("retracing walk, (x, A B B^-1 C, y)", DOUBLE, "x", ["A", "B", "B^-1", "C"], "y"),
]

def show(ev):
    return "; ".join(f"{c} at {z}, t={t}, k={k}" for (t, z, c, k) in ev) if ev else "none (terminal answers NO)"

if __name__ == "__main__":
    for title, g, x, q, y in CASES:
        n = len(q)
        alpha = n + (n % 2)                      # the smallest even alpha with n <= alpha
        print(f"{title}: n={n}, theta=n/2+1={n / 2 + 1}, alpha={alpha}, E_0 up to k={alpha // 2}")
        for d in range(0, 4):
            print(f"  d={d}  rules as printed, k unbounded : {show(run(g, x, q, y, d=d))}")
            print(f"        rules as printed, k <= alpha/2: {show(run(g, x, q, y, d=d, kmax=alpha // 2))}")
            print(f"        latched marks, k <= alpha/2   : {show(run(g, x, q, y, d=d, latched=True, kmax=alpha // 2))}")
            print(f"        latched marks, k <= n         : {show(run(g, x, q, y, d=d, latched=True, kmax=n))}")
        print()
