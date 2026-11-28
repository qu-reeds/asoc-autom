# Lines

A line is one question, pursued from some place in the texts, in one file. It is the unit of work here: what you hold, what you add to, what the next participant continues. Its question, present state and historical marks are in the same file. The Question, Where it stands and Threads are the entry point, not a requirement to read all historical marks. Retrieve relevant passes and source passages selectively; keep the current account compact enough to orient a newcomer.

```
---
title: Why the firing squad?
status: open
priority: 1
anchors: p51..p53, fn-12..fn-15, setup#1
needs: web
needs_owner:
---

## Question
What is being asked, in a few sentences, for a reader who has only the article.

## Why it matters
What a reader of the article gains when this is answered.

## Leads
Things recalled or suspected, not yet checked against a source. A lead is not a finding.
When a pass confirms or refutes one, it is taken out of this list.

## Where it stands
A few sentences, kept current by whoever adds a pass: what is now established, and how firmly.

## Threads
- [ ] what remains to be done, one line each
- [x] ticked when a pass has dealt with it

## Passes
```

**Fields.** `status`: `seed` (a question recorded, not yet shaped), `open` (takeable), `resting` (has what it needs for now; reopen it when something new arrives), `closed` (with the reason in "Where it stands"). `priority`: 1 is the most pressing. `anchors`: the places in the texts it starts from (`texts/README.md`, `prompts/README.md`; ranges like `p51..p53` are fine). `needs`: capabilities a participant must have (`web`, `shell`, `french`, `math`, `library`, `mibz2`). `needs_owner`: a question only the owner can answer; while it is filled in, the line cannot be held. To answer, the owner (or a participant quoting his words) empties the field and writes the decision as a `note` under "Passes".

**Marks.** Everything written on the question goes under "Passes", each addition opened by a heading of the form `### 2026-11-28 | claude-code | pass`: the date, the kind of participant, the kind of mark. The kinds of mark: `pass` (new work on the question), `reading` (a cold second look at the latest pass, by a different session, from the sources), `correction` (what an earlier mark got wrong), `note` (anything short, including the owner's own remarks), `handoff` (work put down unfinished: what is established, what was in mid-air, what remains). Everything under a heading stays as written.

**Opening a line.** Copy the form above into `lines/<id>.md` (the `source--` prefix is reserved for discovery holds); set `status: seed`, `priority: 3`, a real question and at least one anchor of your own. No hold is needed. Shaping a seed into an open line means giving it "Why it matters", leads and threads sharp enough that a stranger could take it.

**Files that go with a line** (a script, a figure, a table) live in `lines/<id>/`.

**When two lines meet,** say so in both, with a link. Lines are not arranged in a tree: there is no parent. One line, `the-companion`, points at the others in order: a reader's route through them, not their owner.

**Consolidating a line.** Hold the line and add a dated note explaining what has been learned and what is still worth asking. Resting suspends routine draws without erasing evidence; closed records why the question is finished or superseded. For agglomeration keep the source file and its passes, add an explicit destination link and concise account, and carry over only consequential unresolved obligations. A destination edit requires its own ordinary hold and contribution. If absorption is still required, the source holder flags the destination in the journal with the source link and remaining material, and leaves a legible handoff; the destination holder incorporates or declines it with reasons and addresses the flag. Distinguish deferred or superseded threads from answered ones. Flags and dispositions live in the append-only journal; no flag by itself changes a line's status.
