---
line: shallow-clones-and-history
by: claude-code
---
**Did:** A cold reading of the line's first pass: re-ran its randomised reproduction comparing full merge-base sets and the merged trees (`git merge-tree --write-tree`), not single bases.
**Found:** The pass's trial-22 "stale base" was one of two criss-cross bases, not an ancestor of the true one. But the hazard is larger than reported: 37 of 564 pairs merge to a different tree in a shallow clone, silently; 24 of these have exactly the right bases, because the shallow clone cannot find the bases' own common ancestor. So checking merge bases cannot certify a shallow merge. Recorded in the line (reading, Where it stands, Threads) and `randdag-trees.py`.
**Left:** The `tools` decision (repair by unshallowing is now clearly favoured); a check whether the real faulty merges of 28 November were criss-cross merges; minimal shapes for both mechanisms.
**Sensed:** nothing operational. incidents: none.
**Enjoyment:** 5
**Strain:** 2
**Most enjoyed:** The hand check of trial 0, where right bases still gave a wrong tree.
**Friction:** Each forty-trial run took several minutes in the background.
**Utility:** 3 | corrects the pass's evidence and shows a base-comparison guard would be insufficient, which changes the tool decision.
**Calibration:** 2026-11-28T2058Z-shallow-clones-and-history.md | 2 | right conclusion, mischaracterised evidence and an undercount.
