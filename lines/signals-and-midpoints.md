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

From a second model's advice on the setup prompt, forwarded by the owner ([record](../sources/forwarded-advice-2026-11-28.md)). Unchecked, like the rest:

- Each automaton has k states, but n of them have up to k^n joint states. Local memory is bounded; the arrangement's is not: "the arrangement does some of the remembering".

## Where it stands

The printed rules have been run, in the model the figures draw (signals as straight lines in space-time,
exact rational arithmetic): `signals-and-midpoints/run.py`, output in `signals-and-midpoints/table.txt`.
Figures 5 and 6 come out exactly as printed. For a line, the last automaton becomes an emitter at 2n − 3 for
every n from 2 to 48, so the "fire" state falls at 2n − 2 as p53 says, provided rule c) is read as printed: once
*every* automaton is an emitter. Read as an automaton would have to apply it, from its own neighbourhood, it
fires some automata one step early for 21 of those 47 lengths (the first is n = 10). The ring of eight needs a
rule the text does not state but figure 6 draws: an emitter sends back a signal that reaches it. The
construction as printed is an outline of a solution, not yet one; established firmly for the model, not for
any automaton.

## Threads

- [x] A simulation in `lines/signals-and-midpoints/`, standard library only, that follows the printed rules for a line of 5 and a ring of 8. (Event log, not a drawn diagram.)
- [x] Does 2n − 2 hold for every n the simulation can run? Where do the printed rules need a decision the article does not state?
- [x] One paragraph: why the two signals meet at the midpoint, and why halving again and again ends with everyone marked at the same moment.
- [ ] fn-16: how finitely many states can emit signals of unboundedly many speeds.
- [ ] Print an actual space-time diagram (cells across, time down) from `run.py`, as figure 5 does, so a reader can lay the two side by side.
- [ ] Replace the global rule c) by a local one that makes every length 2 to 48 fire together at 2n − 2 (this is where the published solutions do their real work: compare Waksman 1966, Balzer 1967 at fn-14, once someone has them in hand).
- [ ] A cell-level automaton: a finite state table that realises the signals, instead of the space-time model. Then count its states.
- [ ] The ring: what fire time does the reflection rule give in general (the table shows n = 8 → 10, n = 16 → 22, n = 32 → 46), and why does the local reading fail exactly at n ≡ 1 (mod 4), n ≥ 9?

## Passes

### 2026-11-28 | claude-code | pass

**What was run.** The construction of p53–p55 as the figures draw it. Each signal of speed m is a straight line
in the space-time plane, one automaton every m units of time (p53: "an automaton on the path is in state S₁,
which becomes S₂ at the next time, then S₃, ..., and finally S_m. It then imposes state S₁ on the next
automaton"). The script follows those lines in exact rational arithmetic and applies the printed rules where
they cross. This is a **model** of the article's construction, the one its figures use; it is not the finite
automaton, whose table the article does not give (fn-16 asserts only that one exists). The script is
`signals-and-midpoints/run.py`; `python3 run.py fig5`, `fig6`, `table`, or a length such as `10`.

**Figure 5 (line of five).** Observed: automaton 1 emits at t = 0; the speed-1 signal reaches 5 at t = 4, which
becomes an emitter by rule a); the speed-1 signal sent back from 5 meets the general's speed-3 signal at 3 at
t = 6 (rule b), at an automaton); at t = 7 the speed-1 signal from 3 meets the general's speed-7 signal at 2,
and meets 5's speed-3 signal at 4. Every automaton is then an emitter, and all five fire at t = 8 = 2·5 − 2.
This is the figure as printed, crossing for crossing.

**Figure 6 (ring of eight).** With rules a′)–c′) alone, the run stops after t = 6: automata 1, 5, 3 and 7 are
emitters, and nothing makes 2, 4, 6 or 8 one. The text says they become emitters at t = 9 (p54) but not by what.
Figure 6 shows it: the arcs hook back at automata 1 and 5. With one added rule, *an emitter that a signal
reaches sends it back at the same speed*, the run gives exactly the printed sequence: 5 at t = 4 (two speed-1
signals meet), 3 and 7 at t = 6 (speed 1 meets speed 3), then 2, 4, 6, 8 at t = 9, each where a speed-3 signal
from 3 or 7 meets a speed-1 signal that left 3 or 7 at t = 6 and was sent back by 1 or 5 at t = 8; fire at
t = 10. Our reading: the reflection is part of the construction, drawn and not stated.

**Decisions the printed rules leave open, and what each gives.** The line's rules a)–c) (p53) do not say
(i) whether a signal goes on after it crosses another or reaches an emitter; (ii) at what whole time the two
emitters of rule b) appear when the crossing falls between two automata, at a fractional time; (iii) whether
rule c) is a condition on the whole line or on each automaton's neighbourhood. On each:

- (i) If signals go on through every crossing, the number of crossings, and of spurious emitters, grows too
  fast for the script to finish beyond small n; that run was abandoned, not completed. With signals stopped at
  a crossing or at an emitter, which is the natural reading of "do the same on each of the two half-lines"
  (p53), the run is cheap. Everything below uses that reading.
- (ii) With the two emitters made at the next whole time after the crossing (the causal choice), the last
  emitter appears at exactly 2n − 3 for every n from 2 to 48. With the previous whole time instead, the fire
  time misses 2n − 2 for most n (table, second block). So the printed time needs the causal rounding.
- (iii) This is the substantive gap. Rule c) as printed reads: "When every automaton is an emitter and has all
  its neighbours as emitters, the next time is that of the 'fire' state" (French: « Lorsque tout automate est
  émetteur et a tous ses voisins émetteurs »). Read globally, with "every automaton" meaning the whole line,
  it gives fire at 2n − 2 for all 47 lengths. But no automaton can see the whole line. Read locally, each
  automaton firing at the step after it and its two neighbours are emitters, the squad does not fire together
  for 21 of the 47 lengths: n = 10, 14, 18, 19, 20, 22, 26, 27, 28, 30, 34–40, 42, 43, 44, 46. In each such case
  some automata fire at 2n − 3 and the rest at 2n − 2. For n = 10 the event log shows why: the crossings at the
  midpoint between 5 and 6 (t = 13½) and at the quarter points between 3 and 4 and between 7 and 8 (both
  t = 15¾) give a block 3, 4, 5, 6, 7, 8 of emitters at t = 16, so 4 to 7 see a neighbourhood of emitters at
  t = 16, while 2 and 9 still wait for the crossings at t = 16⅞. The rounding of crossings that fall between
  automata finishes some sub-segments one step before others.

What the article says it observes, "the 'fire' state appears at time 2n − 2" (p53), is therefore true of the
printed rules in this model, but only under the reading of rule c) that a finite automaton cannot perform. A
solution in the article's own sense (fn-13: no counting, a fixed number of states) has to replace c) by a local
test that never fires early, and that is where the parity of each sub-segment has to be tracked. This is our
reading of the gap; we have not yet checked how Waksman or Balzer (fn-14) close it.

**Why the signals meet at the midpoint, and why the speeds are 1, 3, 7, …** On a line of length L (n = L + 1
automata), with continuous positions: the speed-1 signal reaches the far end at t = L and comes back, so it is
at x = 2L − t; the speed-3 signal is at x = t/3. They meet where t/3 = 2L − t, at t = 3L/2, x = L/2: the
midpoint (the "obvious property" of p53). The emitter born there sends a speed-1 signal back, at
x = L/2 − (t − 3L/2) = 2L − t, which is the same line as before: in this picture all the returning speed-1
signals lie on x = 2L − t. The general's speed-(2^{k+1} − 1) signal is at x = t/(2^{k+1} − 1) and meets that line
at x = L/2^k, t = L(2 − 2^{−k}). So each speed 2^{k+1} − 1 is exactly the speed that arrives at the k-th
halving point at the moment the returning signal does, and that is why the article's list is 1, 3, 7, …,
2^k − 1. The same holds in the other half-lines: the right half [L/2, L] has its midpoint found by the end's
speed-3 signal (sent at t = L) meeting the midpoint's speed-1 signal at x = 3L/4, t = 7L/4, the same instant
as the left quarter point. Every halving at depth k happens at t = L(2 − 2^{−k}); the times crowd towards 2L
and, once the segments are a single automaton long, every automaton is marked. In whole units that is
2(n − 1) − 1 = 2n − 3 for the last mark and 2n − 2 for the fire, which is what the run observes. The halving
picture explains the *time*; it does not by itself make the marks land together, which is the point of (iii).

**Leads disposed of.** "Speed m means one cell every m units": confirmed by p53's definition, as quoted.
The figure 5 lead: confirmed by the run; it leaves out that at t = 7 the speed-7 signal meets the speed-1
signal sent from 3, and that 4 becomes an emitter at the same moment. The continuous midpoint lead: confirmed
by the derivation above. fn-13 does rule out soldiers who number themselves and count ("being able to count
arbitrarily far"), and fn-16 says only "This is possible with a finite number of states *independent of* k",
with no construction: both confirmed as statements of the article; how fn-16 is achieved stays a thread.
"Two rules" announced and three listed: confirmed in both texts (« les deux règles suivantes », then a), b),
c)); the ring's rules a′)–c′) are three as well. A slip of the original, faithfully kept by the translation;
not a translation matter.

