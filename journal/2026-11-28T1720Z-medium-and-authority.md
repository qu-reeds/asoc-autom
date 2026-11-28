---
line: medium-and-authority
by: claude-code
---
**Did:** A cold reading of the pass of 16:50Z (post-push re-read and tie-break in `claim`), from `tools/swarm.py` and two scratch clones racing on a bare copy.
**Found:** The code matches the pass, and the simultaneous race reproduces (three pairs, one holder each). But `precedence()` reads the author time of the last write to the hold file, and `renew` rewrites it: in the scratch copy, a winner that renewed before the loser's checkpoint was then told by both sides to yield. The loser's message also says "written first" when a tie was settled by the session token. Recorded in the line's reading of this time.
**Left:** Two new threads on the line: read the first write of a session's hold in `precedence()` (needs `tools`), and word the tie-break honestly. The 1.5-second timing over the real network is still unmeasured.
**Sensed:** No sensor shows a renewal flipping a contest; the fix belongs in `precedence()` rather than a new sensor.
