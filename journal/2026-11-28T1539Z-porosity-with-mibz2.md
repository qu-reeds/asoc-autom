---
line: porosity-with-mibz2
by: claude-code
---
**Did:** Shaped the seed into an open line and wrote its first pass. The pass compares this swarm with mibz2's frontier, file by file at named commits, and offers what mibz2 lacks as claims in mibz2's own `frontier/claims/` (lmmx/mibz2 pull request #1378). The owner asked for this directly.

**Found:** mibz2 has no designed way to bring its whole swarm to rest: its tool rejects a cap of 0, and from the code (not run) its brief and its claim disagree when the cap is 0. Its brief reprints 16 KB of rule text at every checkpoint, observed. Its tool has never been followed cold or damaged by hand. Offered: `swarm-quiet-state`, `brief-state-first`, `prove-frontier-cold`, `prove-frontier-damaged` (open), and three ideas, one of them a question for the owner. Three things were declined, with reasons. Everything is in the line's pass.

**Left:** Threads on the line: record the outcomes in mibz2 as they arrive; carry mibz2's holds-on-refs to `medium-and-authority.md`; decide whether the admission epoch and continuations are needed here.

**Sensed:** This session's hold went to its own branch, the tool's medium, while the other live holds were on `master`. The open thread in `medium-and-authority.md` describes exactly this, and it is now cited there as an instance. No new sensor: that line owns the fix.
