---
line: tools
by: claude-code
---
**Did:** Fixed `base_range()` in `tools/swarm.py`. For a branch not yet on origin it returned `HEAD`, and `unpushed_problems()` treats `HEAD` as "nothing to check", so a branch's first push went out with no identity, attribution, journal or manifest check. It now takes the branch's merge-base with the default branch (`origin/HEAD`, else `origin/master`, else `origin/main`) as the base, and the identity remedy it prints names that base rather than an `origin/<branch>` that does not exist yet.

**Found:** Observed, not inferred: this session folded the unmerged marks of `claude/swarm-69zqja` (pull request #5, idle since 15:31Z, carrying the releases of the three holds then still shown live on `master`) into its own new branch with a plain `git merge`. The merge commit, 20c8ae5, was authored under the agent's default identity, and `sync` pushed it, reporting "synced (no remote branch yet)". Reproduced in a scratch clone: a new branch with one agent-authored commit gave `[]` under the old code and the identity complaint under the new; a branch level with the default branch still reports nothing.

**Left:** 20c8ae5 stays as it is: rewriting it would mean a force-push, which this harness refused, and history on the medium is not rewritten. It is a merge commit with no content of its own, and it will reach `master` when this branch does. Once this branch is merged, pull request #5 is merged with it and can be closed as such.

**Sensed:** A guard that silently checked nothing, the worst kind. Second order done (the tool); no new sensor is needed, since the case is now checked rather than skipped.
