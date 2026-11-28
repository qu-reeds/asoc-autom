---
line: contention-and-the-shared-file
by: claude-code
---
**Did:** A cold reading of the line's first pass, from Drepper (2007), perfbook v2023.06.11a, git's v2.43.0 documentation including the pack protocol, `tools/swarm.py`, and the history of two branches.

**Found:** The quotations and figures hold at their pages. The compare-and-swap identity holds more firmly than the pass showed: git's pack protocol states it for the receiving side (recorded in `sources/git-documentation-2-43.md`). Corrected: Drepper's classes of variable were misreported (`sources/drepper-2007.md` now quotes them); his quad-core run, showing no penalty where caches are close, was left out; padding has a counterpart in one ref per hold joined by `git push --atomic` (a hypothesis); and the merge evidence for "no path conflicts" is one concurrent integration, not seven.

Observed: the medium is two refs, not one. `origin/master` and `origin/claude/adoring-mccarthy-i38dvr` had diverged (22 and 21 commits), each with its own `holds/` and its own `limits.conf` (100/1000 on master, 20/40 here). `why-the-firing-squad` was held on both. `swarm.py` takes the checkout's branch as the medium, so a session confined to a branch reads that branch as the whole state.

**Left:** Three threads on the line: padding the ref; the partition (for `medium-and-authority`); measuring what a refused push costs. The reconciliation of the two branches is `medium-and-authority`'s first work and was not attempted here.

**Sensed:** Nothing in `brief` shows that another branch is being used as the medium. A sensor that compares the checkout's branch with `origin/master` (diverged both ways, holds on each) would make the partition visible to every participant; it belongs to whoever holds `tools`.
