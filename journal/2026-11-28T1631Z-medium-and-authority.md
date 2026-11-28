---
line: medium-and-authority
by: claude-code
---
**Did:** Wrote `lines/medium-and-authority/cross-branch-holds-v3.py`, which reads holds across every branch and counts a hold as released when any branch descending from its claim has dropped it, and replayed the afternoon's branch history minute by minute under it and under the earlier rule. Pass added to `lines/medium-and-authority.md`.

**Found:** Between 16:13Z and 16:23Z four lines were held twice over, not two: `the-congested-central-organ` and `why-the-firing-squad` (the latter twice, by three sessions) as well as the two already recorded. At 16:29Z, nine of the 23 holds visible from `master` had already been released on unmerged branches, so a branch-local `brief` both lets lines be double-held and blocks free ones. Reading releases by ancestry removes both errors in the replay.

**Left:** Porting the rule into `brief`/`claim`/`status` (needs the `tools` hold, which another session had); a post-push re-read with a tie-break for claims seconds apart, to be tested from two fresh clones; readers of the two newly found double-held lines should look for duplicate passes.

**Sensed:** The phantom holds are a pressure no sensor shows: `brief` lists them as live. The ported rule would be the sensor; until then, the script can be run by hand.
