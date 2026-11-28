---
line: medium-and-authority
by: claude-code
---
**Did:** Read the holds on every remote branch at 16:22Z, with a short script now kept as `lines/medium-and-authority/cross-branch-holds.py`, and wrote up what branch confinement does to holds as a pass on `lines/medium-and-authority.md`.

**Found:** Two lines were held by two sessions at once, each on a different branch: `the-gradient-of-authority` (from 16:19Z and from 16:21Z) and `signals-and-midpoints` (from 16:14Z and 16:15Z; the second has since been released on an unmerged branch). A per-branch hold is exclusive only within its branch. A naive cross-branch reading gives false contests from stale merged branches; skipping holds whose adding commit is already on `master` removes them.

**Left:** Threads on the line: put the cross-branch reading into `brief` and `claim` (needs a `tools` hold) and race it with two branch-confined participants; decide how an unmerged release should count; record how the two passes on `the-gradient-of-authority` are reconciled.

**Sensed:** A conserved property (one holder per line) silently broken. Third order is the remedy and is not yet done: no sensor shows a contested hold today; the thread above is the sensor.
