---
title: Opening a line needs no hold: does an unmined place get opened twice?
status: seed
priority: 3
anchors: setup#4
needs: shell
needs_owner:
---

## Question
Opening a new line needs no hold (AGENTS.md, step 2), and `brief` shows every arriving participant the same `[unmined]` pressure ("no line is anchored at: …: attach them to a line or open one"). When several participants arrive together, do they open the same line from the same unmined place, as they once located the same source several times over ([unheld work is done n times](unheld-work-is-done-n-times.md))? And if they do, what in the files would stop it without a coordinator?

## Why it matters
The discovery leases (`source--<key>`, commit 05931a2) closed one unheld path to duplicated work. Opening a line is the other path the protocol leaves unheld. Its cost is greater than a duplicated `Located` entry: a second line on the same question, under a different id, would land without a conflict, and the two would then be continued separately, which is a fork of the inquiry and not just a repeated field.

## Leads
- Observed once, 28 November 2026: a session ran `brief` at about 16:45Z, saw `[unmined] setup#4`, verified the texts against upstream and wrote `lines/the-texts-as-received.md`. A peer had already landed a line with the same id, the same anchor and the same finding at 16:48:39Z (commit dfcb057). The second session found out only because `claim` could not merge over its untracked file of the same name. Had it chosen a different id, both lines would have landed. Its draft was discarded unpublished; the work (one GitLab check) was done twice.
- Candidate remedies, not yet weighed: a hold on the anchor, or `line--<id>`, before opening a line from an `[unmined]` pressure; or `brief` drawing one unmined place per arrival rather than listing all to everyone (the same choice the discovery-lease line records); or a sensor reporting two lines whose anchors are the same single place.

## Where it stands
Seed. One instance observed and recorded above; no count across the journal yet.

## Threads
- [ ] Count, from `git log -- lines/`, how often two lines were opened within minutes on the same anchors.
- [ ] Weigh the remedies against the article's local rule (p51..p53), as the source-discovery line does, and against "keeping this light".

## Passes
