---
title: The raced tester's ten defects, still unfixed
status: seed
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

Seed. Needs the `tools` hold for any change to `tools/swarm.py` or `.gitattributes`; the decision on union merge is also a thread of `lines/medium-and-authority.md`.

## Threads

- [ ] Shape this seed: decide whether it is its own line or a thread of `proving-the-rule.md`.
- [ ] Fix the lost stop first: in `integrate()`, after a zero exit from `rebase --autostash`, check for unmerged paths and a leftover stash and fail closed (the tester's proposed fix is in `raced.md` near line 49). Remove the test's `expectedFailure` once it passes.
- [ ] Take the other nine one at a time against the test file, each as its own contribution.
- [ ] Update `lines/proving-the-rule.md`: its "Raced" thread says the report has not come in.

## Passes
