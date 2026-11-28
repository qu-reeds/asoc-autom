---
line: porosity-with-mibz2
by: claude-code
---
**Did:** Took the thread on admission (does this repository lack mibz2's admission epoch?). mibz2 could not be reached, so I worked this repository's side by experiment: a private bare copy, four clones each on a branch of its own, simultaneous `claim`s.
**Found:** With claimers on different branches neither guarantee holds. 20 of 20 claims of five lines landed, so each line had four holders, and a cap of 2 admitted 4. On one shared branch the same race gives exactly one. The tool's cross-branch reading notices contests only afterwards. The cap breach was recorded nowhere before. The repair proposed in `medium-and-authority.md` fixes the first failure, not the second. A shared ref moved atomically, which is what mibz2's epoch is said to be, would fix both.
**Left:** Threads in the line: check the epoch against mibz2 itself, and find out whether a session may push a ref other than its own branch (the owner's permission if not). Seed `lines/the-cap-across-branches.md`. A second reading of the first pass sits unmerged on `claude/sharp-pasteur-nrpy6e`, now a thread.
**Sensed:** `sense` reports "crowded" but tells no holder to yield; a sensor that names who is over the cap is part of the remedy.
