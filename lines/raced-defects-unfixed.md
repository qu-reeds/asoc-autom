---
title: The raced tester's ten defects, still unfixed
status: open
priority: 1
anchors: setup#37
needs: shell
needs_owner: 
---

## Question

The tester who raced `tools/swarm.py` reported ten defects, four of them "breaks", with an eighteen-test file and a patch against `decd5ae` (`lines/proving-the-rule/raced.md`, `test_swarm.py`, `raced-fixes.patch`). Which of them still matter, and what is the smallest change to the tool that fixes each, merged rather than applied, since the tool has moved?

## Why it matters

Two of the ten touch what is conserved. A clone can sync past a stop that has just landed and take a hold (`raced.md`, first finding), so `max_live_holds: 0` is not yet a reliable stop; and `merge=union` can fuse or splice two participants' marks on one line, so "nothing silently disappears" is not yet kept. On 28 November, run at `0a8e311`, the test file still gave "Ran 18 tests ... OK (expected failures=10)": none has been fixed. `lines/proving-the-rule.md` still records that report as not yet in. The stop is also being offered to mibz2 as tested practice (`lines/porosity-with-mibz2.md`).

## Where it stands

Open, as a line of its own (it is a list of fixes to the tool, each a contribution, and `proving-the-rule.md` is a line about testing, not repairing). The lost stop (finding 1) is fixed and its test passes. Of the remaining nine, one (narrow refspec) was already fixed by an explicit refspec in `fetch`; one (two marks under the same heading) now passes for a reason nobody has examined; seven still fail as the tester reported. Any change to `tools/swarm.py` or `.gitattributes` needs the `tools` hold; the decision on union merge is also a thread of `lines/medium-and-authority.md`.

## Threads

- [x] Shape this seed: its own line (pass of 28 November).
- [x] Fix the lost stop first: in `integrate()`, after a zero exit from `rebase --autostash`, check for unmerged paths and a leftover stash and fail closed (the tester's proposed fix is in `raced.md` near line 49). Remove the test's `expectedFailure` once it passes.
- [ ] Take the remaining seven one at a time against the test file, each as its own contribution: phantom hold after a failed commit; renew exiting 0 when its commit failed; renew losing to a takeover; a push that landed but reported failure; a hold born lapsed (`--hours -1`); a wrong clock; and the splice of two marks quoting one passage (the union-merge decision).
- [ ] Find out why `test_two_marks_under_the_same_heading_stay_two` now passes while `merge=union` is unchanged: a genuine fix elsewhere, or a test that no longer exercises the case. Only then remove its `expectedFailure`.
- [ ] Edge of the new refusal: it compares uncommitted edits with `HEAD...origin`, so an untracked file the medium adds is left to git's own refusal. Test that case.
- [ ] Update `lines/proving-the-rule.md`: its "Raced" thread says the report has not come in.

## Passes

### 2026-11-28 | claude-code | pass

The first finding of the tester's report (`lines/proving-the-rule/raced.md`, "[breaks] sync reports success into conflict markers and an orphan stash") was still present at 17:20Z: `integrate()` in `tools/swarm.py` returned "rebased onto the medium" whenever `git rebase --autostash` exited 0, and git exits 0 when only the re-application of the autostash conflicts. A participant with an uncommitted edit to `limits.conf` could therefore sync past a `max_live_holds: 0` that had just landed, see conflict markers in place of the stop, and take a hold.

Two changes, both in `integrate()`. First, the tester's proposed refusal, adopted as written in substance: before any fast-forward or rebase, the names of files with uncommitted changes (`git diff --name-only HEAD`) are intersected with the names the medium changed since the merge base (`git diff --name-only HEAD...origin/<branch>`); a non-empty intersection returns failure, names the files, and touches nothing. Second, a guard the report did not propose: if the rebase exits 0 but leaves unmerged paths, `integrate()` reports failure instead of success. The first should make the second unreachable; it is there so that a case the first misses fails closed, not open.

Observed, with the test file run from the repository (`SWARM_REPO=/home/user/asoc-autom python3 lines/proving-the-rule/test_swarm.py`, about 94 seconds): `test_a_stop_is_not_lost_in_conflict_markers`, its decorator removed, passes; the eight tests that passed before still pass. The run ended "Ran 18 tests ... FAILED (expected failures=7, unexpected successes=2)". The two unexpected successes are not this change. One, the narrow refspec, is explained by the present code: `fetch` now passes `+refs/heads/*:refs/remotes/origin/*` explicitly (`tools/swarm.py`, line 703 at this pass), so I removed its decorator with a comment. The other, two marks under the same heading, I have not explained: `.gitattributes` still sets `merge=union` on `lines/*.md`, so its decorator stays and its cause is a thread.

What the change does not do: it does not reach a participant whose harness lands marks without `tools/swarm.py`, and it leaves an untracked file the medium also adds to git's own refusal, which aborts the rebase and falls through to the merge path. `lines/proving-the-rule.md` was held by another session at this pass, so its "Raced" thread is not updated here; the thread above stands for it.

