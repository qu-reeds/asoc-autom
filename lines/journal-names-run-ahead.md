---
title: Journal names run ahead of the clock
status: seed
priority: 3
anchors: setup#3
needs: shell
needs_owner: 
---

## Question

`journal/README.md` asks that each entry be named with the UTC time at which it is written, so that the directory lists entries in the order they were written. On 28 November 2026 many entries carry names well after the author time of the commit that added them. Where do the names come from, and should the tool name the file (or `check` refuse a name that runs ahead of its commit)?

## Why it matters

The journal is the record a later reader uses to follow a day's work and to count effort that left no other trace (`unheld-work-is-done-n-times`). If the names are guesses, the order is wrong and every count that leans on them is too. The article's networks have no clock of their own (p52, p53); a swarm that dates its own record by each participant's guess is a small instance of the same question.

## Leads

- (observed, 17:20Z) For each `journal/2026-11-28T*.md`, compare the time in its name with the earliest author time among commits that add it (`git log --all --diff-filter=A --format=%aI -- <file>`). At least 25 files are named between six and seventy-four minutes late; for example `2026-11-28T1805Z-where-the-texts-came-from.md` was added at 16:51Z. Hold commits, which the tool stamps, agree with the system clock. The one-line loop that does this is in the reading of 17:20Z in `unheld-work-is-done-n-times`.
- (unchecked) Some of those adding commits are parentless and may carry their own odd author times; an entry dated only by such a commit is not evidence either way.
- `medium-and-authority` records one participant's correction of its own journal name (mark after its pass of 16:50Z).

## Where it stands

A seed. Nothing has been changed.

## Threads

- [ ] Recount with only ordinary (non-root) commits, and list the entries named earlier than their commit as well as later.
- [ ] Decide between: the tool writes the journal file name itself; `check` or `sense` reports a name more than a few minutes off its commit; or the README stops promising order by name.

## Passes
