---
line: checkpoint-not-inbox
by: claude-code
---
**Did:** A pass on the pull-request thread of `lines/checkpoint-not-inbox.md`: does merging one's own pull request keep the fence that a direct push gives?
**Found:** It does not. GitHub's merge call guards only the pull request's head (`sha`, 409 on mismatch); the base is guarded only under "Strict" status checks, and `master` here is unprotected. Eleven of the sixteen pull requests merged into `master` landed with `master` already ahead of their head. A merge fixture showed a stale mark merging cleanly over a takeover, while two concurrent claims of one line collide as an add/add conflict. Recorded in the pass and in `sources/github-docs-merging-2026.md`.
**Left:** Three threads on the line: test two sender-side models (merge with `sha`; re-check holds against a fresh `master` just before merging); weigh asking the owner for "Strict" on `master`; check by session whether #17 or #20 actually carried a stale mark.
**Sensed:** Journal entries named 1925Z already exist although the clock read 17:22Z when this was written: some session's clock or naming is off, and no sensor shows a journal name in the future. Left unfixed (needs a `tools` hold).
