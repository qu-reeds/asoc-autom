#!/usr/bin/env python3
"""Checks for the friendship theorem (article p46, fn-1, fn-2). Standard library only.

  python3 friendship.py [max_n]     (default 8; 9 takes some minutes)

1. Exhaustive search: every labelled graph on n vertices in which any two distinct
   vertices have exactly one common neighbour, for n = 1..max_n.
2. Each axiom relaxed in turn, with a witness that has no universal friend.
"""
import sys
from itertools import combinations

def friendship_graphs(n):
    """Yield adjacency lists (bitmasks) of all labelled graphs on n vertices in which
    every two distinct vertices have exactly one common neighbour."""
    edges = [(i, j) for j in range(n) for i in range(j)]
    adj = [0] * n
    def ok_to_add(i, j):
        # adding i-j gives (k, j) the new common neighbour i for each k ~ i, and
        # (k, i) the new common neighbour j for each k ~ j: none may have one already
        m = adj[i]
        while m:
            k = (m & -m).bit_length() - 1; m &= m - 1
            if adj[k] & adj[j]: return False
        m = adj[j]
        while m:
            k = (m & -m).bit_length() - 1; m &= m - 1
            if adj[k] & adj[i]: return False
        return True
    def rec(e):
        if e == len(edges):
            if all(bin(adj[a] & adj[b]).count("1") == 1 for a, b in combinations(range(n), 2)):
                yield list(adj)
            return
        i, j = edges[e]
        yield from rec(e + 1)
        if ok_to_add(i, j):
            adj[i] |= 1 << j; adj[j] |= 1 << i
            yield from rec(e + 1)
            adj[i] &= ~(1 << j); adj[j] &= ~(1 << i)
    yield from rec(0)

def common(adj, a, b): return bin(adj[a] & adj[b]).count("1")
def universal(adj):
    n = len(adj); return [v for v in range(n) if bin(adj[v]).count("1") == n - 1]
def from_edges(n, es):
    adj = [0] * n
    for a, b in es: adj[a] |= 1 << b; adj[b] |= 1 << a
    return adj

def part1(max_n):
    print("1. Exhaustive search (axioms I and II of p46, finite society)")
    print("   n  labelled solutions  with a universal friend  degree sequences")
    for n in range(1, max_n + 1):
        count = with_u = 0; degs = set()
        for adj in friendship_graphs(n):
            count += 1; with_u += bool(universal(adj))
            degs.add(tuple(sorted(bin(a).count("1") for a in adj)))
        print(f"   {n}  {count:18d}  {with_u:23d}  {sorted(degs)}")

def report(name, n, adj, want):
    cs = sorted({common(adj, a, b) for a, b in combinations(range(n), 2)})
    degs = sorted({bin(a).count("1") for a in adj})
    print(f"   {name}: {n} individuals, degrees {degs}, common friends per pair {cs}, "
          f"universal friends {universal(adj)}  [{want}]")

def part2():
    print("2. One hypothesis relaxed at a time")
    # exactly one -> exactly two: the 4 x 4 rook's graph
    V = [(r, c) for r in range(4) for c in range(4)]
    es = [(V.index(p), V.index(q)) for p, q in combinations(V, 2) if p[0] == q[0] or p[1] == q[1]]
    report("'exactly one' -> 'exactly two' (4x4 rook's graph)", 16, from_edges(16, es), "uniform")
    # exactly one -> at most one: the pentagon
    report("'exactly one' -> 'at most one' (pentagon)", 5, from_edges(5, [(i, (i + 1) % 5) for i in range(5)]), "uniform")
    # exactly one -> at least one: the octahedron
    es = [(a, b) for a, b in combinations(range(6), 2) if b != a + 3]
    report("'exactly one' -> 'at least one' (octahedron)", 6, from_edges(6, es), "uniform")
    # 'any two' -> 'any two who are not friends': the Petersen graph
    P = list(combinations(range(5), 2))
    es = [(P.index(p), P.index(q)) for p, q in combinations(P, 2) if not set(p) & set(q)]
    adj = from_edges(10, es)
    non = sorted({common(adj, a, b) for a, b in combinations(range(10), 2) if not adj[a] >> b & 1})
    fr = sorted({common(adj, a, b) for a, b in combinations(range(10), 2) if adj[a] >> b & 1})
    print(f"   'any two' -> 'any two non-friends' (Petersen graph): 10 individuals, 3 friends each; "
          f"non-friends share {non}, friends share {fr}, universal friends {universal(adj)}  [uniform]")
    # axiom I dropped: i names i+1, i+2, i+4 (mod 7) as friends (the Fano plane)
    out = [{(i + d) % 7 for d in (1, 2, 4)} for i in range(7)]
    shared = sorted({len(out[a] & out[b]) for a, b in combinations(range(7), 2)})
    named_by = sorted({sum(1 for a in range(7) if b in out[a]) for b in range(7)})
    mutual = sum(1 for a in range(7) for b in out[a] if a in out[b])
    print(f"   axiom I dropped (i names i+1, i+2, i+4 mod 7): 7 individuals, each names 3 and is named by "
          f"{named_by}; any two name {shared} person in common; mutual namings {mutual}  [uniform]")
    # finite -> infinite: the first stages of the free completion of a pentagon
    n = 5; adj = from_edges(5, [(i, (i + 1) % 5) for i in range(5)])
    print("   finiteness dropped (free completion of a pentagon; Chvatal, Kotzig, Rosenberg, Davies 1976):")
    for stage in range(1, 4):
        old = n
        lacking = [(a, b) for a, b in combinations(range(old), 2) if not adj[a] & adj[b]]
        for a, b in lacking:
            adj.append((1 << a) | (1 << b)); adj[a] |= 1 << n; adj[b] |= 1 << n; n += 1
        worst = max(common(adj, a, b) for a, b in combinations(range(n), 2))
        served = all(common(adj, a, b) == 1 for a, b in combinations(range(old), 2))
        print(f"     stage {stage}: {old} -> {n} individuals; most common friends of any pair {worst}; "
              f"every pair of the {old} earlier ones now has exactly one: {served}; "
              f"largest circle of friends {max(bin(a).count('1') for a in adj)} of {n - 1}")

if __name__ == "__main__":
    part1(int(sys.argv[1]) if len(sys.argv) > 1 else 8)
    part2()
