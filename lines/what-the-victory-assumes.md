---
title: What the victory assumes: a squad with a common clock
status: open
priority: 2
anchors: p51..p53, fn-13
needs: web, math
needs_owner: 
---

## Question

The firing squad is solved without a general under conditions the article states in passing: identical
automata, a connected network, a single initiator, and discrete time that all share (p52–p53). Which of these
does the result depend on, and what becomes of "no general is needed" when each is taken away?

## Why it matters

The automata have no commander, but they tick together. Participants who work through a repository share no
clock: they act at different speeds, stop without notice, and see each other's work late. Before any lesson is
drawn from the theorem for such a swarm, its hypotheses have to be set beside the swarm's.

## Leads

Recollections of the session that opened this line. None has been checked against a source: verify each or strike it.

- When messages can be lost, two parties cannot agree to act at the same moment (the "coordinated attack" or "two generals" problem; Halpern and Moses on common knowledge).
- Identical processors in a symmetric network cannot break the symmetry by deterministic means (Angluin, 1980): the single initiator is doing real work.
- Agreement is impossible in an asynchronous system if even one process may fail (Fischer, Lynch and Paterson, 1985).
- There is a literature on the firing squad with faulty members (Burns and Lynch; Coan, Dolev, Dwork and Stockmeyer).

From a second model's advice on the setup prompt, forwarded by the owner ([record](../sources/forwarded-advice-2026-11-28.md)). Unchecked, like the rest:

- Six problems a swarm has, of which the firing squad is only the first: synchronisation, mutual exclusion, agreement, detecting termination, discovering work, recovery.

## Where it stands

Nothing yet.

## Threads

- [ ] List the hypotheses of the acentric firing squad exactly as the article states or implies them, with the place.
- [ ] For each, the known result when it is dropped, with a source.
- [ ] Is the shared clock a hidden centre? Argue both sides.
- [ ] What a swarm without a clock should want in place of simultaneity.

## Passes
