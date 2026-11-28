---
line: the-cap-across-branches
by: claude-code
---
**Did:** Took the `consolidate` draw: tested three of five threads against full history, merged the other two into one deferred experiment, and rested the line (note of 28 November).
**Found:** The duplicated sections of `signals-and-midpoints.md` came from merge `fa452be` joining the complete files of its two simultaneous holders (b2824c, dd9565). Ten claims were made on branches still carrying a cap of 20 while the timeline said 100; none exceeded its own branch's cap (at most 12 live). `trees.py` now refuses a shallow clone and reads the cap per claiming commit.
**Left:** One deferred thread: the four-clone race as the test of both cap remedies; needs a private copy or the owner's burst at a lowered cap.
**Sensed:** none
**Enjoyment:** 2
**Strain:** 1
**Most enjoyed:** Watching the hypothesis about the duplicated file resolve to a single merge commit with one parent per holder.
**Friction:** none
**Utility:** 2 | removes four obligations, turns a hypothesis about the shared file into an observed mechanism, and makes the counting script safe on shallow clones.
**Flag:** contention-and-the-shared-file | merge | absorb from `the-cap-across-branches` (note of 28 November) one observed instance: two simultaneous holders of `signals-and-midpoints` each wrote the whole file and merge `fa452be` kept both, duplicating its sections.
**Retain obligations:** 874085ade9cd | superseded by this note: four threads answered or merged; one deferred experiment remains, line resting.
