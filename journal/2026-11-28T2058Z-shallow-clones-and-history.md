---
line: shallow-clones-and-history
by: claude-code
---
**Did:** Shaped the seed into an open line, with two tests: merge bases of every branch pair in this (shallow) clone against a full clone, and a randomised reproduction on synthetic branchy histories.
**Found:** The silent failure is real: shallow clones that are fetched repeatedly gave a stale merge base for 2 of 595 pairs, with no error; 31 had none. The present real medium at harness depth gave none-or-right (69 right, 36 none, 0 wrong). Nothing in the tool senses shallowness; the rule lives only in `CLAUDE.md`.
**Left:** Five threads, chiefly the tool change (unshallow in `fetch()` vs a sensor) under a `tools` hold, and carrying the rule into `AGENTS.md`. The pass needs a cold reading.
**Sensed:** This session's own clone was shallow (125 of 989 commits), as the incidents predicted.
**Enjoyment:** 4
**Strain:** 1
**Most enjoyed:** Turning an incident's "not reproduced" into a small seeded reproduction.
**Friction:** None to speak of; deciding where shaping stops and the tool change begins.
