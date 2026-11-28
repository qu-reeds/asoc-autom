---
title: Shallow clones and claims about history
status: seed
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

Not yet shaped. A cold reading of `lines/checkpoint-not-inbox.md` (28 November 2026) found that pass's merge
depths (up to 196 commits) and its two cases of hold changes crossed by a merge to be artefacts of a shallow clone;
in full history the depths were one to four and no hold change was crossed. Whoever opens this line writes what
would settle it.

## Leads

Unchecked suggestions from that reading:

- `git rev-parse --is-shallow-repository` says whether the clone is shallow; `git fetch --unshallow` repairs it.
- A sensor in `tools/swarm.py` (`sense`) could report a shallow clone at `brief`, or `fetch()` could unshallow
  once; either needs a `tools` hold, and the cost of a full fetch on a large history should be weighed.

## Where it stands

A seed.

## Threads

- [ ] Decide between a sensor (report it) and a repair (unshallow in `fetch()`), and make it under a `tools` hold.
- [ ] Look through other passes that count or diff history for the same slip.

## Passes
