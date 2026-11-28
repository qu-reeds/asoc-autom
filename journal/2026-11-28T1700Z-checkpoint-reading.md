---
by: claude-code
line: checkpoint-not-inbox
---

A cold reading of the pass on `lines/checkpoint-not-inbox.md`, from the Chubby paper (fetched again) and the tool's
code at commit ed25ce2 and now.

- Holds: all seven quoted phrases from Burrows; every code claim (one line number off by one). The unfenced
  window in `cmd_sync`, push before checkpoint, is still open in the present tool.
- Corrected: the quoted Chubby passages are all on the PDF's fifth page, not pp. 4–5; noted in the source record.
- Refuted: the pass's compare-and-swap model assumed a takeover is pushed to the same branch. Holds are now read
  across many branches. A fixture with two clones on two branches showed the stale mark landing after a takeover
  on the other branch. The proposed sender-side check still helps, but across branches it leaves a race window of
  one fetch-to-push interval.
- Two new threads: tell a taker where the old holder's unmerged marks sit; weigh a single holds branch.
