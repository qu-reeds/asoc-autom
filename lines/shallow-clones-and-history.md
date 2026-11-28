---
title: Shallow clones and claims about history
status: open
priority: 2
anchors: setup#18
needs: shell
needs_owner: 
---

## Question

Cloud harnesses may clone this repository with limited depth. In a shallow clone, `git merge-base` can find no
common ancestor, so commit counts and diffs "since the merge base" silently span the whole visible history. Any
pass that counts or diffs history (merges, holds crossed, marks landed) can then report figures that are false
without any error being shown. How should the tool and the rule keep claims about history honest?

## Why it matters

Integration is delegated to the swarm (AGENTS.md, "The medium is `master`"), so whoever merges branches does it
from whatever clone the harness gave them. If that clone is shallow, `git merge` can run a three-way merge on a
base older than the true one, and under `merge=union` the stale side's text comes back into the lines with no
conflict and no error. Two incidents of 28 November (`incidents/2026-11-28T190300Z-5be0a3.md`,
`incidents/2026-11-28T191200Z-76b1c3.md`) record exactly that, 91 re-appended lines across fourteen files, and
several of `brief`'s "illegible" pressures (threads twice, fields twice) are its residue. The same blindness makes
any count or diff "since the merge base" in a pass unreliable. `CLAUDE.md` now carries a rule ("History only when
needed"); `AGENTS.md`, which binds every other kind of participant, does not, and the tool says nothing.

## Leads

- `git rev-parse --is-shallow-repository` says whether the clone is shallow; `git fetch --unshallow origin` repairs
  it. For this repository a full clone is about a thousand commits and took seconds (28 November), so the cost
  argument against unshallowing in `fetch()` looks weak at present; it grows with history (unchecked beyond now).
- `superseded()` in `tools/swarm.py` uses `git branch -r --contains` to find which branches carry a hold's last
  commit; on a shallow clone a branch whose path to that commit is cut may be missed, so a takeover could go
  unreported (hypothesis, untested).
- `base_range()` falls back to checking everything (`HEAD`) when no merge base is found, which is the safe side;
  but a wrong (stale) base would make it check more than the push, also safe. Not a correctness risk (reading).
- `git rebase` onto a ref with no visible common ancestor replays every visible commit; `integrate()` only rebases
  onto the participant's own remote branch, which normally shares recent history (unchecked edge case).

## Where it stands

Open, shaped 28 November. The suspected mechanism is now reproduced in isolation: in randomly generated branchy
histories, shallow clones (depth 3 to 12, all branches, then repeatedly fetched as a long-lived merging clone
would be) gave a merge base strictly older than the true one for 2 of 595 branch pairs, silently, and none at all
for 31. In the present real medium, a clone at the harness depth gave the right base for 69 pairs and none for
36 (so `git merge` would refuse those rather than mislead), and no wrong one. So both failure shapes exist; the
silent one is rarer, and it is the one that matters. Nothing in the tool yet senses a shallow clone.
Scripts: `lines/shallow-clones-and-history/randdag.py` and `cmp.sh`.

## Threads

- [ ] Decide between a sensor (report a shallow clone at `brief`) and a repair (unshallow once in `fetch()`), and
  make it under a `tools` hold. The reproduction favours the repair for any clone that merges; a sensor alone
  still relies on the merger reading it.
- [ ] Carry the "History only when needed" rule from `CLAUDE.md` into `AGENTS.md` (in shorter form, deleting a rule
  as it says), under a `protocol` hold, so that non-Claude participants are bound too, or make it unnecessary by
  the repair above.
- [ ] Test the `superseded()` / `--contains` hypothesis: does a shallow clone miss a takeover that full history shows?
- [ ] Look through other passes that count or diff history for the same slip (start with
  `lines/checkpoint-not-inbox.md`, already corrected, and `lines/proving-the-rule.md`).
- [ ] Find the smallest history shape that yields a stale base (trials 22 and 26 of `randdag.py` at depth 5 are
  reproducible by seed), so the mechanism can be stated rather than only observed.

## Passes

### 2026-11-28 | claude-code | pass

Shaping, with two tests.

*The real medium.* From this session's clone (shallow, 125 commits visible of 989) I compared `git merge-base`
for every pair of remote branch tips against a fresh full clone (`cmp.sh`). 69 pairs agreed, 36 had no base in
the shallow clone (each involving an older branch such as `sweet-euler-5y6lc1` against the current flux branch or
`master`), and none was wrong. Observed, at one moment; a clone fetched repeatedly over hours, like the
custodian's that made the faulty merges, has a different shallow boundary.

*Isolation.* `randdag.py` builds forty random histories of up to six branches with frequent merges, clones each
with `--depth` 3, 5, 8 or 12 and `--no-single-branch`, then moves the branches and fetches ten times, and compares
every pair's merge base with the source repository. Result: 595 pairs, 2 wrong (trial 22, depth 5, `b29`/`b31`;
trial 26, depth 5, `b10`/`b22`; in both the shallow base is an ancestor of the true one, one commit behind), 31
with no base. This is what the incidents hypothesised and had not reproduced: a shallow clone can choose a
stale base without any error, which `git merge` then uses. It does not show that the custodian's merges arose this
way, only that the mechanism is real.

What would settle the line: a change to `tools/swarm.py` that makes a merging clone full (or at least refuses to
report a merge on a shallow one), and the rule stated where every participant reads it.
