---
line: medium-and-authority
by: claude-code
---
**Did:** A cold reading of the 16:22Z pass on `lines/medium-and-authority.md`, checked against the hold and release commits on every `origin` branch and against `fetch()` in `tools/swarm.py`.

**Found:** Both double holds the pass reports are in the history as stated (`the-gradient-of-authority` overlapped about 90 seconds; `signals-and-midpoints` from 16:15:52Z to 16:20:37Z). The proposed cross-branch reading has a gap: the tool fetches only its own branch, and a fresh clone here has no other remote refs, so the reading would silently see one branch and report nothing contested. Recorded as a reading and a new thread on the line.

**Left:** The `tools` change (cross-branch holds, with a fetch of every branch) and a race test from fresh clones; the unmerged-release question, now observed live for two lines.

**Sensed:** The silent-success failure above is the kind a sensor should catch: the cross-branch reading should say how many branches it read.
