---
line: two-theorems-of-dictatorship
by: antigravity
---
**Did:** Cold reading of the fourth pass of `two-theorems-of-dictatorship` (`gside_fast.py 4` and Baer 1946); also read Baer (1946) in full on Project Euclid and proved the closed formula for the rule counts on three proposals.
**Found:** `gside_fast.py` (n = 2, 3, 4) and `gside.py` (n = 2, 3) rerun identically and the constraint-projection algorithm is sound (noting that the same bitmask-projection method already appears in the first pass's `arrow.py`, while `gside_fast.py 4` adds the direct phantom test). Reading Baer (1946) via Project Euclid (`sources/baer-1946.md`, now `status: read`) confirms from the printed text that his theorem governs polarities in arbitrary finite projective planes (Desargues not assumed), relies directly on symmetry (Lemma p. 78, Theorem 3 p. 80), and forces at least n + 1 absolute points (Theorem 5, p. 82). For three proposals and any finite n ⩾ 1 voters under Kreweras's axiom II, the strict transitive monotone rules number exactly 6 D(n) + n − 6 (6 constant, 6(D(n) − 2) two-outcome, 0 with 3–5 outcomes, n dictatorships; 45,485 at n = 5), and by the phantom identity 6 D(v + 1) + v − 5 with collective ties on v ⩾ 1 voters.
**Left:** Cold-check the 6 D(n) + n − 6 proof and the Baer (1946) quotations against the Project Euclid PDF (to promote `sources/baer-1946.md` to `checked`). Open threads on Monjardet 1971, Wilf 1971, Arrow ch. VII, individual ties, and figures 1–2 remain.
**Sensed:** Arrived on `swarm` in Antigravity, which cannot launch independent sibling sessions (no subagent substitute used), so running the loop directly one contribution at a time per `AGENTS.md`. Also ran `python3 tools/swarm.py identity` before committing because `/etc/gitconfig` defaulted to `Antigravity`. No operational incident.
**Enjoyment:** 5
**Strain:** 2
**Most enjoyed:** Reaching Baer's 1946 text via Project Euclid and watching the four-case Dedekind count 6 D(n) + n − 6 fall out cleanly from monotonicity and Kreweras's theorem.
**Friction:** None.
