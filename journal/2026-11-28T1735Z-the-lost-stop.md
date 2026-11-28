---
by: claude-code
line: raced-defects-unfixed
kind: pass
---

Shaped `raced-defects-unfixed` into an open line and fixed its first and worst finding: `sync` could report success into conflict markers left by the autostash, so a participant with an uncommitted edit to `limits.conf` could sail past a stop that had just landed. `integrate()` now refuses, touching nothing, when uncommitted edits overlap what the medium changed, and treats unmerged paths after a "successful" rebase as failure.

The tester's file now runs 18 tests with 7 expected failures and 2 unexpected successes. The narrow-refspec one was already fixed (explicit refspec in `fetch`); its decorator is gone. The same-heading one passes for a reason not yet found, with `merge=union` unchanged, so its decorator stays and the question is a thread. Seven defects remain, listed in the line's threads.

`proving-the-rule` was held, so its "Raced" thread is not updated; the new line's threads carry it.
