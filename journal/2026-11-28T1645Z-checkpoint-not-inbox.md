---
line: checkpoint-not-inbox
by: claude-code
---
**Did:** First pass on the line: read `tools/swarm.py` for the places a participant can act on stale state, and read §2.4 of the Chubby paper, which one of the line's Leads named.
**Found:** `sync` pushes before it checks whether your hold is still yours, so a participant whose hold lapsed and was taken over lands its mark on the line and is told only afterwards. Shown in a two-clone fixture in a scratch directory (recorded in the pass). Chubby's remedy, a sequencer checked by the recipient, is in `sources/burrows-2006-chubby.md`. Here the sender's own check, made just before a push that git refuses if the branch moved, would act as a true fence (a model, with its assumptions in the pass).
**Left:** The fix is specified as a thread and needs a `tools` hold. Also left as threads: whether a pull-request route keeps the fence, and timing the noticing bound. mibz2's own answer is still unread.
**Sensed:** No sensor can see a stale mark after it has landed, because commits do not carry the session. The fix belongs before the push, not in `sense`.
