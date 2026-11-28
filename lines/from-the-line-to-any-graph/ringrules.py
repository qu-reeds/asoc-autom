#!/usr/bin/env python3
"""Ring of 2n - 2 under the article's ring emission (a', b': an emitter sends back the signals that met
there) against a line of n under the line rules a)-c) (p53). Written for the reading of 28 November 2026
of the third pass; `meeting.py` part E runs the ring with line emission instead (emit_rule="all").

For each n, prints when cell n - 1 (the chapter's b) becomes an emitter on the ring and on the line, and
the first cell, if any, whose emitter time differs. Uses ../signals-and-midpoints/run.py, whose model,
options and caveats are stated there; whether its emit_rule="same" is a faithful reading of a'-c' is that
line's question, not settled here. Standard library only; slow (about a minute).
"""
import importlib.util
import os

here = os.path.dirname(os.path.abspath(__file__))
spec = importlib.util.spec_from_file_location("sm_run", os.path.join(here, "..", "signals-and-midpoints", "run.py"))
sm = importlib.util.module_from_spec(spec)
spec.loader.exec_module(sm)

if __name__ == "__main__":
    for n in range(3, 16):
        L = 2 * n - 2
        sp = [2 ** k - 1 for k in range(1, 12) if 2 ** k - 1 <= 2 * n]
        _, el, _ = sm.run(n, ring=False, speeds=sp)
        for label, opts in (("S1,S3 same", dict(speeds=[1, 3], emit_rule="same")),
                            ("S1,S3 same+reemit", dict(speeds=[1, 3], emit_rule="same", reemit=True))):
            _, er, _ = sm.run(L, ring=True, **opts)
            diff = [j for j in range(n) if er[j] != el[j]]
            fr = None if None in er else int(max(er)) + 1
            print("n=%2d %-18s b emitter: ring %s line %s | first differing cell %s | fire ring %s line %s"
                  % (n, label, er[n - 1], el[n - 1], diff[0] if diff else "-", fr, int(max(el)) + 1))
