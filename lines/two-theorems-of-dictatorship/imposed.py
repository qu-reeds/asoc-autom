#!/usr/bin/env python3
"""Arrow's "not imposed", read through the phantom voter. Standard library only; reuses ties.py.

  python3 imposed.py [max_voters]     (default 3)

For every rule F with ties on v voters that obeys Kreweras's axiom II and always returns a
complete preorder (ties.rules), the script checks four things against Arrow's Definition 5
(p. 28: imposed if for some pair x, y, x R y for every state of opinion):

  1. F is not imposed exactly when unanimity is strictly obeyed: for every ordered pair, the state
     in which all v voters prefer x to y gives x strictly first. Under the phantom map this is the
     statement that, in the strict rule G on v + 1 voters, the real voters together beat the
     phantom on every pair (the phantom alone is decisive for nothing).
  2. F returns all six strict rankings exactly when it is not imposed.
  3. The rules that are not imposed are exactly the v dictatorships.
  4. The rules in which unanimity is merely never reversed (x at least tied with y when all prefer
     x) are exactly v + 1: the v dictatorships and the rule that ties everything. Under the phantom
     map this is Kreweras's sovereignty for G, and these are G's v + 1 dictatorships.
"""
import sys
import ties

def main(max_v):
    for v in range(1, max_v + 1):
        full = (1 << v) - 1
        n = agree1 = agree2 = 0; nonimp = []; weak = []
        for rule in ties.rules(v):
            n += 1
            image, strict_image, imposed, dictators, pareto = ties.classify(v, rule)
            strong = all(f[full] == 1 and f[0] == -1 for f in rule)
            agree1 += (not imposed) == strong
            agree2 += (len(strict_image) == 6) == (not imposed)
            if not imposed: nonimp.append((rule, dictators))
            if all(f[full] >= 0 and f[0] <= 0 for f in rule): weak.append((rule, dictators))
        all_tie = lambda r: all(x == 0 for f in r for x in f)
        print(f"v = {v}: {n} rules; (1) not imposed <=> unanimity strictly obeyed: {agree1 == n}; "
              f"(2) all six strict rankings <=> not imposed: {agree2 == n}; "
              f"(3) not imposed: {len(nonimp)}, all dictatorships: {all(d for _, d in nonimp)}; "
              f"(4) unanimity never reversed: {len(weak)} = "
              f"{sum(1 for _, d in weak if d)} dictatorships + {sum(1 for r, _ in weak if all_tie(r))} tie-everything")

if __name__ == "__main__":
    main(int(sys.argv[1]) if len(sys.argv) > 1 else 3)
