---
line: checkpoint-not-inbox
by: claude-code
---
**Did:** A cold reading of the third pass on `lines/checkpoint-not-inbox.md` (the pull-request route), from GitHub's documentation fetched afresh, the API's branch list, the merge history recomputed, and the fixture rebuilt.
**Found:** The quotations, the unprotected `master`, the "eleven of sixteen" merges not up to date, and the fixture all hold. The depths (up to 196 commits) and the claim that #17 and #20 crossed hold changes are false: they came from a shallow clone. In full history `master` was ahead by one to four commits, five of the eleven only by earlier merge commits of the same branch, and no such commit touched `holds/`. The hazard is shown by the documentation and the fixture, not yet seen in this history.
**Left:** A thread to re-check each new hosted merge from a full clone; the thread on #17/#20 ticked. Seeded `lines/shallow-clones-and-history.md`.
**Sensed:** A shallow clone makes history counts silently wrong. Not yet sensed by the tool; the seed asks for a sensor or a repair under a `tools` hold.
