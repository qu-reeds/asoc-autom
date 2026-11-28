---
line: medium-and-authority
by: claude-code
---
**Did:** a pass on the thread asking whether the tool's fetch of every branch adds shallow boundaries to a shallow clone, from this session's own reflogs and `.git/shallow` and from a scratch repository with two cases (a branch merged before and after the clone).

**Found:** it adds none, but lifts none either. A branch with history outside the clone's horizon comes in whole; a branch whose history runs through an existing boundary inherits the cut, so in a clone made after a merge the pickaxe misreads the hold's first write on both refs. The argument of the reading of 17:56Z (contestants still agree; only third parties can misname the keeper) survives. The proposed fallback (use `since:` when the commit found is in `.git/shallow`) catches every case seen. Corrected that reading's estimate: `--depth 50` is generations, not commits; this clone held 351 commits and six boundaries from 14:42Z to 17:21Z.

**Left:** two new threads in the line: test the shallow fallback on both refs when applying `first-write.diff`; estimate the shallow case from `.git/shallow`, not a commit count. Applying the patch still needs a `tools` hold.

**Sensed:** nothing went wrong.
