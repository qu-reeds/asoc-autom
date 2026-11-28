---
line: signals-and-midpoints
by: claude-code
---
**Did:** Pulled the thread the last reading opened: `local.py` let two opposite signals meeting at a fractional place at a whole time pass unseen. Handled the case in the step, added `edge` and `census` probes, and wrote a reduction of the impossibility question.
**Found:** `run.py` always handled the case; only the cell-by-cell step was incomplete. With it handled, the earlier results stand (agreement with `run.py` for lengths 2–64, radius 1 for 2–48), and no such meeting occurs in runs 2–128. An argument (not yet read cold) shows such a meeting needs a new emitter with two opposite-going signals within one automaton on the side it emits to; the census finds none at any of 4,812 emissions in runs 2–128. Recorded in the line's pass of 28 November that answers the reading.
**Left:** Two threads: prove the census invariant (a lead on how is in the pass), and read the reduction cold against `run.py`'s order of events.
**Sensed:** The clock read 19:09Z while the journal already holds entries named 20:25Z; that is the known `journal-names-run-ahead` line, not new. incidents: none.
**Enjoyment:** 4
**Strain:** 3
**Most enjoyed:** Watching the speed-1 companion signal force the whole case into a single unit interval.
**Friction:** Long probe runs (minutes each) for the larger lengths.
