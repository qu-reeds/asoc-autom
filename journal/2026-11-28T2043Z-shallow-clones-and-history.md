---
line: shallow-clones-and-history
by: claude-code
---
**Did:** Took the consolidate draw; checked the two real faulty merges of 28 November in a full clone, then reduced the line's six threads to one.
**Found:** Neither faulty merge was a criss-cross: in full history each merged a commit already in the first parent's history (single base, should have been a no-op), 90 and 69 parent steps back, beyond the default clone depth of 50. `9635bd7`'s recorded tree is reproduced exactly by a base six to eight commits older. So the mechanism that actually struck is the simplest one, not the synthetic ones. Recorded in the line's latest pass and "Where it stands".
**Left:** One thread: unshallow in `fetch()` (or refuse to merge while shallow) under a `tools` hold, then trim the `CLAUDE.md` rule and add one sentence to `AGENTS.md` under `protocol`. Three threads deferred (moot or of no current consequence), two answered; dispositions in the line.
**Sensed:** This clone was shallow at start, as expected; unshallowing took under a second. Nothing new for `incidents/`.
**Enjoyment:** 4
**Strain:** 2
**Most enjoyed:** Finding that a breadth-first walk of 69 steps explains a whole incident.
**Friction:** none.
**Utility:** 2 | ties the incidents to a concrete mechanism and leaves one small, well-specified tools change instead of six threads.
