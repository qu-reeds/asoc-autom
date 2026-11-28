"""Run the search rules of p59-p60 (Fiksel 1973, Theorem 1) on small graphs.

A reading of the rules as the article prints them, made executable; not Fiksel's code.
Conventions (ours, chosen to match Fiksel's Lemma (L), report p. 18, and his Case 1, p. 21-22):
  - the terminal excites x and y at t = 0; at t = 1 their first limbs are set (rule 1);
  - "z receives a k_i signal at t" means: a limb connected to one of z's limbs is in state k_i at t;
  - rule 2 sets z's limbs at t + 1; rule 3 returns every other signalling limb to idle at t + 1
    (where the two conflict, rule 2 wins, as Fiksel's rule 3 says, report p. 17; rule3_wins=True
    tries the article's unconditional wording instead);
  - a k_12 signal is received as both k_1 and k_2 (Fiksel: "acts like the conjunction", p. 23);
  - condition 4 is tested at t; the (nu+1)th limb is in state 1 at t + 1, when the terminal reads YES.
Run:  python3 lines/a-society-of-words/fiksel_net.py
"""

def inv(a):
    return a[:-3] if a.endswith("^-1") else a + "^-1"

def limbs(arcs):
    """Each arc (u, v, A) gives u a limb labelled A towards v, and v a limb labelled A^-1 towards u."""
    L = {}
    for u, v, a in arcs:
        L.setdefault(u, []).append((v, a))
        L.setdefault(v, []).append((u, inv(a)))
    return L

def run(arcs, x, q, y, tmax=None, trace=False, merge=True, stop=True, rule3_wins=False):
    """merge=False drops rule 2(c): a second write to a limb overwrites the first.
    rule3_wins=True reads rule 3 as printed in the article, unconditionally: a limb that signalled
    at t is idle at t + 1 even if rule 2 asks it to signal again. Fiksel's report (p. 17) adds
    "Rule 2 may supersede this rule"; the default (False) is his reading."""
    n = len(q)
    A = lambda i: q[i - 1]                      # A_1 .. A_n
    L = limbs(arcs)
    state = {}                                  # (z, index of limb) -> (k, i) with i in {"1", "2", "12"}
    def set_limbs(new, z, label, val):
        for j, (_, lab) in enumerate(L.get(z, [])):
            if lab == label:
                old = new.get((z, j))
                if old and old != val and not merge:
                    new[(z, j)] = val
                elif old and old != val:          # two fronts write one limb: only 2(c) may resolve this
                    new[(z, j)] = (val[0], "12") if old[0] == val[0] else ("CONFLICT", old, val)
                else:
                    new[(z, j)] = val
    new = {}
    set_limbs(new, x, A(1), (1, "1"))           # rule 1(a)
    set_limbs(new, y, inv(A(n)), (1, "2"))      # rule 1(b)
    state = new
    t = 1
    tmax = tmax or n + 2
    events = []
    while t <= tmax:
        if trace:
            live = {f"{z}->{L[z][j][0]}": f"{k}_{i}" for (z, j), (k, i) in sorted(state.items())}
            print(f"  t={t}: {live}")
        new = {}
        for z in L:
            got1, got2 = set(), set()
            for j, (w, _) in enumerate(L[z]):
                # the limb of w that connects back to z along the same arc
                for jj, (w2, _) in enumerate(L[w]):
                    if w2 == z and (w, jj) in state:
                        k, i = state[(w, jj)]
                        if i in ("1", "12"): got1.add((k, j))
                        if i in ("2", "12"): got2.add((k, j))
            ks1 = {k for k, _ in got1}; ks2 = {k for k, _ in got2}
            # condition 4(a): k_1 and (n-k)_2 at once
            for k in ks1:
                if (n - k) in ks2:
                    events.append((t, z, "4(a)", k))
            # condition 4(b): receives k_1 on limb j while transmitting (n-k+1)_2 on limb j
            for k, j in got1:
                s = state.get((z, j))
                if s and s[1] in ("2", "12") and s[0] == n - k + 1:
                    events.append((t, z, "4(b)", k))
            # rule 2: (a), (b); (c) falls out of set_limbs when both fronts write one limb
            for k in ks1:
                if k < n: set_limbs(new, z, A(k + 1), (k + 1, "1"))
            for k in ks2:
                if k < n: set_limbs(new, z, inv(A(n - k)), (k + 1, "2"))
        if rule3_wins:                           # the article's rule 3 taken literally
            for (z, j) in state:
                if (z, j) in new:
                    k, i = new.pop((z, j))
                    if trace:
                        print(f"  t={t + 1}: rule 3 idles {z}->{L[z][j][0]}, which rule 2 would set to {k}_{i}")
        state = new                              # rule 3: everything else returns to idle
        if (events and stop) or not state:
            break
        t += 1
    return events, t

FIG8 = [("bird", "animal", "C"), ("mammal", "animal", "C"), ("animal", "stomach", "H"),
        ("bird", "wings", "H"), ("robin", "bird", "E"),
        ("rabbit", "mammal", "E"), ("moose", "mammal", "E"),
        ("rabbit", "ears", "H"), ("moose", "ears", "H"), ("moose", "horns", "H"),
        ("devil", "mythical creature", "E"), ("devil", "horns", "H")]

RETRO = [("x", "z1", "A1"), ("z1", "z2", "A2"), ("z3", "z2", "A2"), ("z3", "y", "A4")]  # A3 = A2^-1

DOUBLE = [("x", "z", "A"), ("z", "w", "B"), ("z", "y", "C")]

# A chain of six A-arcs from x to y, with a shortcut x -A-> z that reaches z one step early.
SHORTCUT = [("x", "a", "A"), ("a", "z", "A"), ("z", "b", "A"), ("b", "c", "A"), ("c", "d", "A"),
            ("d", "y", "A"), ("x", "z", "A")]

CASES = [
    ("Fig. 8, (robin, H, wings): no arc robin-H->wings is recorded", FIG8, "robin", ["H"], "wings"),
    ("Fig. 8, (robin, EH, wings): the path a production EH -> H licenses", FIG8, "robin", ["E", "H"], "wings"),
    ("Fig. 8, (rabbit, ECH, stomach): n = 3, odd", FIG8, "rabbit", ["E", "C", "H"], "stomach"),
    ("Fig. 8, (moose, H H^-1 E, mythical creature): something with horns is mythical", FIG8,
     "moose", ["H", "H^-1", "E"], "mythical creature"),
    ("p59 figure, (x, A1 A2 A2^-1 A4, y): the case that needs 3_12", RETRO, "x",
     ["A1", "A2", "A2^-1", "A4"], "y"),
    ("A walk that retraces an arc, (x, A B B^-1 C, y): x -A-> z -B-> w, back to z, z -C-> y", DOUBLE,
     "x", ["A", "B", "B^-1", "C"], "y"),
]

if __name__ == "__main__":
    for title, g, x, q, y in CASES:
        print(title)
        ev, t = run(g, x, q, y, trace=True)
        n = len(q)
        if ev:
            for (te, z, cond, k) in ev:
                print(f"  -> {cond} at {z}, t={te}; terminal reads YES at t={te + 1} (n={n}, n/2+1={n / 2 + 1})")
        else:
            print(f"  -> no event; the terminal must wait out its limit and answer NO (n={n})")
        print()
    print("The p59 figure, run on past the answer, to see where 3_12 appears")
    run(RETRO, "x", ["A1", "A2", "A2^-1", "A4"], "y", tmax=5, trace=True, stop=False)
    print()
    print("The retracing walk again, with rule 2(c) removed (a second write overwrites the first)")
    ev, _ = run(DOUBLE, "x", ["A", "B", "B^-1", "C"], "y", trace=True, merge=False)
    print("  ->", ev or "no event: the answer is lost")
    print()
    print("Rule 3 against rule 2: (x, AAAAAA, y) on a chain with a shortcut, so that z must signal")
    print("on its limb towards b at two consecutive instants. First as Fiksel writes rule 3 (p. 17):")
    ev, _ = run(SHORTCUT, "x", ["A"] * 6, "y", trace=True)
    print("  ->", ev)
    print("Then with the article's rule 3 taken literally (p60): the second signal is idled")
    ev, _ = run(SHORTCUT, "x", ["A"] * 6, "y", trace=True, rule3_wins=True, tmax=6)
    print("  ->", ev or "no event: the path x a z b c d y exists, but the terminal will answer NO")
