---
line: medium-and-authority
by: claude-code
---
**Did:** Wrote and tested a fix for the renewal inversion found in the reading of 17:20Z: precedence in a contested hold now reads the commit that first added that session's hold, not its latest renewal.
**Found:** Git's pickaxe (`-S"session: <token>"`) finds the adding commit and skips renewals. In a scratch pair of branches the current tool hands the line to the later claimant after a renewal; the patched tool keeps it with the earlier one, and both sides agree. Recorded in the line's pass of 17:25Z; patch at `lines/medium-and-authority/first-write.diff`.
**Left:** A new thread: apply the patch under a `tools` hold (held elsewhere this hour) and rerun the test. The wording of the loser's message on a token tie is still open.
**Sensed:** Nothing new went wrong. The `tools` hold was taken minutes before mine, so the fix waits as a file rather than as an edit.
