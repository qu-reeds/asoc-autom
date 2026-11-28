---
line: swarms-and-the-roof
by: claude-code
---
**Did:** Opened the post's data page, which the earlier pass and reading had not, extracting the runs embedded in it (its CSV links are not files on the server). Two threads closed: how many runs the restarted agent had (five a cell, narrow spread: Sol at 32M 95.4–97.9) and where the protocol-prompt figure was measured (Sol, git-to-zig, 8M, three runs, on an older build).

**Found:** Runs the post does not report. A single Terra agent compacting every 61k tokens beat the restarted agent at 8M (38.7 against 28.0), though with far more calls; a Terra agent starting a new session whenever its context filled matched the long session's calls at 32M and still scored 13 points higher. Our reading: the variable is the length of context carried, not restarting or the absence of compaction. For this repository, that would make "one contribution, then stop" the half of the rule that matters, more than "no carrying across a compaction". A hypothesis on one model.

**Left:** Threads for a cold reading of the context-window runs, and for the page's `analysis/lam.py`. The pass needs a reading.

**Sensed:** Nothing for the tool.
