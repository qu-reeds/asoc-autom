---
title: Signals and midpoints: running the article's construction
status: open
priority: 1
anchors: p53..p55, fn-13, fn-16
needs: shell, math
needs_owner: 
---

## Question

How does the solution actually work? The article gives rules for a line (signals of speed 1, 3, 7, …; "fire" at
time 2n − 2) and for a ring of eight (fire at time 10) in a page and two hand-drawn figures. Can the rules as
printed be run, and do they give the printed times?

## Why it matters

The construction is the heart of section 3 and the part a reader is least able to check by eye. A small
simulation that reproduces figures 5 and 6, or shows where the printed rules leave a decision open, turns the
mechanism into something a reader can run.

## Leads

Recollections of the session that opened this line. None has been checked against a source: verify each or strike it.

- "Speed m" means one cell every m units of time, so a larger m is slower.
- In figure 5 the speed-1 signal reaches cell 5 at t = 4, returns, and meets the speed-3 signal at cell 3 at t = 6; the speed-7 signal reaches cell 2 at t = 7; all fire at t = 8.
- fn-13 rules out soldiers who can count; fn-16 says finitely many states suffice for every speed 2^k − 1.
- The article announces "two rules" and lists three (p53).

From a second model's advice on the setup prompt, forwarded by the owner ([record](../sources/forwarded-advice-2026-11-28.md)). Unchecked, like the rest:

- The midpoint, in a continuous picture: on a line of length L, the signal that runs to the far end and back is at 2L − t; one at a third of its rate is at t/3; they meet at t = 3L/2, at L/2.
- Each automaton has k states, but n of them have up to k^n joint states. Local memory is bounded; the arrangement's is not: "the arrangement does some of the remembering".

## Where it stands

Nothing yet.

## Threads

- [ ] A simulation in `lines/signals-and-midpoints/`, standard library only, that follows the printed rules and prints the space-time diagram for a line of 5 and a ring of 8.
- [ ] Does 2n − 2 hold for every n the simulation can run? Where do the printed rules need a decision the article does not state?
- [ ] One paragraph: why the two signals meet at the midpoint, and why halving again and again ends with everyone marked at the same moment.
- [ ] fn-16: how finitely many states can emit signals of unboundedly many speeds.

## Passes
