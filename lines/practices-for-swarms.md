---
title: Practices for swarms of agents, established and emerging
status: seed
priority: 3
anchors: setup#5, setup#6, setup#12
needs: web
needs_owner: 
---

## Question

The owner asks for "all the best practices for agent swarms, established and emerging" (setup#12). What has
actually been reported, by whom, with what evidence: for coordination through shared files and locks, for
coordinators and planners, for keeping sessions short, for review? Where do reports disagree, in particular on
whether flat coordination works at all?

## Why it matters

Not yet shaped. Whoever opens this line writes why it matters and what would settle it.

## Leads

Recollections of the session that opened this line. None has been checked against a source: verify each or strike it.

- mibz2's frontier protocol and its journal of giving up a coordinator are the nearest evidence.
- Published accounts of large multi-agent coding efforts differ on locks and on hierarchy; find them and read them rather than their summaries.
- Each practice adopted here should be traceable to a report or marked as untested.

From a second model's advice on the setup prompt, forwarded by the owner ([record](../sources/forwarded-advice-2026-11-28.md)). Unchecked, like the rest:

- Linda's tuple space (Gelernter) as the precedent for producers and consumers that never meet.
- Creating a file locally is not a claim across clones: acquisition needs a conditional operation on something shared (here, the push).
- Separate worktrees isolate working files, not refs.

## Where it stands

Nothing yet.

## Threads

- [ ] Shape this seed: sharpen the question, check the leads, write the threads.

## Passes
