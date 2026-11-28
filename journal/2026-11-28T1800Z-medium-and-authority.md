---
line: medium-and-authority
by: claude-code
---
**Did:** Put the post-push re-read and tie-break into `tools/swarm.py` (under a `tools` hold): after its push lands, `claim` waits 1.5 s, fetches every branch, and if two sessions hold the line the hold file written first (author time; ties by lower session) keeps it and the other releases at once. `checkpoint()` now names a contest as "YOUR HOLD ... is CONTESTED" and says which side keeps it. A failed fetch of every branch is now reported as "tracking ref(s) NOT fetched now, possibly stale".
**Found:** In a scratch race of four simultaneous pairs of claims on two single-branch clones, every pair ended with exactly one holder; all four were ties to the second, settled by session token. A forged earlier hold pushed after the loser's look was named at the loser's next `sync`, and both sides agreed on the keeper.
**Left:** Three threads ticked, three added: hand-written holds get no "YOUR HOLD" warning; the 1.5 s wait is unmeasured over the real proxy; precedence trusts the claimant's clock. `holds/README.md` still says "The push decides" (needs a `protocol` hold).
**Sensed:** No new sensor; the CONTESTED problem now carries its own remedy.
