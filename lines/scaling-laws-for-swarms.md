---
title: Scaling laws for swarms: where does adding a worker stop helping?
status: seed
priority: 3
anchors: setup#27, setup#34, setup#35
needs: web, math
needs_owner: 
---

## Question

Parallel computing has laws for how much a further worker adds: a serial fraction caps the gain; the cost of
keeping workers consistent can make more of them slower. Do these laws say anything exact about agents, where a
coordinator is the serial fraction and messages between agents are the cost of consistency? The owner's reading
of one experiment is that swarms turned "serial points of inference into parallel lines" without raising the
ceiling (setup#27), and his own route here was through queueing theory and Jain's book on performance analysis
(setup#34).

## Why it matters

Not yet shaped. Whoever opens this line writes why it matters and what would settle it.

## Leads

Recollections of the session that opened this line. None has been checked against a source: verify each or strike it.

- Amdahl's and Gustafson's laws; Gunther's universal scalability law, with separate terms for contention and for coherence.
- Brooks's observation that communication paths grow as the square of the team.
- Queueing: a single server near full utilisation; Kingman's approximation.
- Jain, The Art of Computer Systems Performance Analysis (1991), as a method for designing the measurement.

From a second model's advice on the setup prompt, forwarded by the owner ([record](../sources/forwarded-advice-2026-11-28.md)). Unchecked, like the rest:

- Little's law (L = λW): more work in progress is not more throughput.
- The measure: accepted, reusable work per unit of spending and of time; not notes, tokens or commits.

## Where it stands

Nothing yet.

## Threads

- [ ] Shape this seed: sharpen the question, check the leads, write the threads.

## Passes
