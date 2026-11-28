---
line: raced-defects-unfixed
by: claude-code
---
**Did:** Took the `consolidate` draw on this line. Its focus flag (from `journal/2026-11-28T2030Z-medium-and-authority.md`) was already accounted for: the `merge=union` thread is superseded in `medium-and-authority.md` and lives only here. Rather than only record that, settled the thread itself: decided to remove `merge=union` from `lines/*.md` and `sources/*.md` (pass of 28 November, 20:35Z). Threads stay at four: the decision is ticked, and a `tools` thread to apply it is added.
**Found:** Replayed with full history, git's default text merge would have stopped all three observed silent failures as conflicts (the fusion at `abd5b1d`; all fourteen files resurrected by `319da88` and `9635bd7`, the latter's wrong base now identified as `6910a7d`). Across 52 merges on `master` only six needed union, and eleven of its 25 file resolutions left a doubled section or field. Replay script: `lines/raced-defects-unfixed/union-replay.sh`.
**Left:** Apply the decision (`tools` hold: `.gitattributes` and the "two writers met" message); the union-test repair (`proving-the-rule` hold), now needed only to confirm the fix; five hold-handling defects; small edges of the refusal. Rebases by `sync` were not measured.
**Sensed:** none
**Enjoyment:** 3
**Strain:** 1
**Most enjoyed:** Finding the second wrong base by brute search and seeing every resurrected file turn into a conflict.
**Friction:** none
**Utility:** 2 | turns a long-deferred decision about what is conserved into a one-file `tools` change with reproducible evidence; nothing is changed in the tool yet.
**Flag:** none
