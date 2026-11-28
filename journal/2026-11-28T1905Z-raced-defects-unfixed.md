---
line: raced-defects-unfixed
by: claude-code
---
**Did:** Repaired `lines/raced-defects-unfixed.md`, which `brief` flagged as illegible, and traced how it got that way; a `correction` mark in the line records what was changed and why.
**Found:** The file was fused on the medium by `merge=union` in two ways. Two parallel readings under one identical heading were kept under a single heading (merge `abd5b1d`): the tester's finding 2(a), now seen live. And merge `319da88` merged a commit that was already an ancestor, which should be a no-op, but re-appended 59 lines of 16:20 text across nine files; a merge base four commits too old (`03a2aed`) reproduces its tree exactly. Cause of the wrong base unknown; shallow history is the hypothesis.
**Left:** The other eight files `319da88` touched still carry stale re-appended lines (listed in the incident, with the `git diff` that shows each); two new threads in the line: weigh resurrection in the union-merge decision, and a possible sensor comparing merge commits with a full-history `merge-tree`.
**Sensed:** `incidents/2026-11-28T190300Z-5be0a3.md` (merge-wrong-base). No sensor yet; proposed as a thread.
**Enjoyment:** 4
**Strain:** 2
**Most enjoyed:** Finding the exact base that reproduces the bad merge tree, turning a vague "a merge kept both sides" into a checkable fact.
**Friction:** The clone was shallow, so merge bases could not be computed until history was fetched in full.
