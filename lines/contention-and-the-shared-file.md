---
title: Contention and the shared file
status: open
priority: 2
anchors: setup#1, setup#34, p45
needs: web
needs_owner: 
---

## Question

When many writers share one medium, what makes them wait on one another? State the hardware case exactly
(cores, cache lines, locks, the cost of keeping copies coherent), then ask which parts carry over to
participants sharing a repository, and in which register.

## Why it matters

The owner came to the article from work on reducing contention in a parallel decoder (setup#34), and reads its
"congested central organ" through that (setup#1). The layout of this repository already leans on the
comparison: one file per line, no shared index, a status page that is generated. The comparison should be
earned or withdrawn.

## Leads

Recollections of the session that opened this line. None has been checked against a source: verify each or strike it.

- False sharing: two cores writing different data that happen to sit on one cache line.
- Designs with a single writer per datum; read-copy-update; compare-and-swap (a hold here is one).
- Work stealing as scheduling without a central queue.
- A merge conflict as the repository's counterpart of an invalidated cache line.

From a second model's advice on the setup prompt, forwarded by the owner ([record](../sources/forwarded-advice-2026-11-28.md)). Unchecked, like the rest:

- Three things that should not share a name: a central bottleneck (work must pass through one place); concurrent interference (activities overwrite one representation); cache contention proper (false sharing: different data on one coherence block).
- The hypothesis to test here: "Independent contributions should not have to rewrite the same mutable representation merely to become visible."
- Keeping two observations is easier than merging two decisions: a layout that avoids conflicts does not thereby produce a synthesis.

## Where it stands

Nothing yet.

## Threads

- [ ] The hardware account, precise and short, with sources.
- [ ] A table: mechanism in hardware; counterpart in a shared repository; identity, model or analogy; where it breaks.
- [ ] One prediction the comparison makes about this repository that its git history could confirm or refute.

## Passes
