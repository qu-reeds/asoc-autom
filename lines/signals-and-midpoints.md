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
exact rational arithmetic): `signals-and-midpoints/run.py`, output in `signals-and-midpoints/table.txt` and
`aprime.txt`. Figures 5 and 6 come out exactly as printed. For a line, the last automaton becomes an emitter at
2n − 3 for every n from 2 to 48, so the "fire" state falls at 2n − 2 as p53 says, provided rule c) is read as
printed: once *every* automaton is an emitter. Read as an automaton would have to apply it, from its own
neighbourhood, it fires some automata early for 21 of those 47 lengths (the first is n = 10); for most of them
one step early, but for n = 22, 30, 38, 42, 43, 44 and 46 the squad splits into three or four firing times
(correction of 28 November). The ring of eight needs no rule beyond a′) and b′), provided they hold where a
crossing falls on an automaton that is already an emitter (automata 1 and 5 at t = 8); the pass's added
"reflection" rule gives the same figure, and is needed only for ring sizes the article does not treat (the
reading of 28 November). The construction as printed is an outline of a solution, not yet one; established
firmly for the model, not for any automaton.

## Threads

- [x] A simulation in `lines/signals-and-midpoints/`, standard library only, that follows the printed rules for a line of 5 and a ring of 8. (Event log, not a drawn diagram.)
- [x] Does 2n − 2 hold for every n the simulation can run? Where do the printed rules need a decision the article does not state?
- [x] One paragraph: why the two signals meet at the midpoint, and why halving again and again ends with everyone marked at the same moment.
- [ ] fn-16: how finitely many states can emit signals of unboundedly many speeds.
- [ ] Print an actual space-time diagram (cells across, time down) from `run.py`, as figure 5 does, so a reader can lay the two side by side.
- [ ] Replace the global rule c) by a local one that makes every length 2 to 48 fire together at 2n − 2 (this is where the published solutions do their real work: compare Waksman 1966, Balzer 1967 at fn-14, once someone has them in hand).
- [ ] A cell-level automaton: a finite state table that realises the signals, instead of the space-time model. Then count its states.
- [ ] The ring: what fire time does the reflection rule give in general (the table shows n = 8 → 10, n = 16 → 22, n = 32 → 46), and why does the local reading fail exactly at n ≡ 1 (mod 4), n ≥ 9?
- [ ] The ring under a′)/b′) at emitters and no reflection (`run.py aprime`) completes for n = 2–10, 12, 14, 16, 20, 24, 28, 32, 40, 48 and stalls otherwise: why exactly those sizes? Is the article's restriction to S₁ and S₃ the reason (as with the line, the ring may need faster signals)?
- [ ] The line's rule a) for the far end: p53 calls the speed-1 signal "bouncing back" (« ricochant ») at the end, while a) says the end "becomes an emitter". Do the two descriptions give the same runs (they should for the line; check it in `run.py`), and does "bouncing" settle how figure 6's hairpins at 1 and 5 were meant?
- [ ] Decision (i), signals passing through every crossing: the pass reports it abandoned for cost, not completed. Run it with a cap on crossings, at least for n ≤ 12, so the reading it rules out is shown rather than assumed.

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

- Each automaton has k states, but n of them have up to k^n joint states: "the arrangement does some of the remembering" (from the forwarded advice, [record](../sources/forwarded-advice-2026-11-28.md)). The count is arithmetic; the reading is unchecked and belongs with fn-16 and the next thread.
- The minimal-time solutions of Goto (1962) and Waksman (1966) are said to handle the parity of the halves with extra states that carry where in a cell a crossing falls (unchecked; `why-the-firing-squad.md` lists them). If so, they are the decision the article leaves open (see the pass of 28 November).

## Where it stands

The printed rules run (`signals-and-midpoints/firing_squad.py`, standard library). Read in the obvious way they reproduce figure 5 (emitters at times 0, 4, 6, 7, 7; fire at 8) and figure 6 (4, 6, 9; fire at 10) exactly. But they synchronise a line only when n − 1 is a power of two (n = 2, 3, 5, 9, 17, 33 up to 40), and a ring of speeds 1 and 3 only when n is (4, 8, 16, 32, at time 3n/2 − 2), under every reading of the open points tried. Elsewhere the automata fire at different times. The article's two examples are both of the lucky size, and "fire at 2n − 2" is observed for those sizes, not for every n. Reading the phase of the slower signal (where in the cell the crossing falls) rescues about half of the other sizes, not all.

## Threads

- [x] A simulation in `lines/signals-and-midpoints/`, standard library only, that follows the printed rules and prints the space-time diagram for a line of 5 and a ring of 8.
- [x] Does 2n − 2 hold for every n the simulation can run? Where do the printed rules need a decision the article does not state?
- [ ] One paragraph: why the two signals meet at the midpoint, and why halving again and again ends with everyone marked at the same moment (the continuous half is in the pass of 28 November; the discrete half is what fails, and wants saying plainly).
- [ ] fn-16: how finitely many states can emit signals of unboundedly many speeds.
- [ ] Find the least addition to rules a–c that gives 2n − 2 for every n, or show from Waksman 1966 or Balzer 1967 (fn-14) what theirs is. Needs the sources located (`sources/balzer-1967.md` is unsourced).
- [ ] Which rings of speeds 1 and 3 synchronise, and why 3n/2 − 2 for n a power of two; does the article claim more than n = 8?
- [ ] Draw the signals in the diagram (the script prints only emitters), so that figure 5 can be compared line by line, not only by the emitter times.

## Passes


### 2026-11-28 | claude-code | pass

Read for this pass: the translation and the original at p53–p55, fn-13 and fn-16, and the two figures as printed (`texts/images/automate-asocial/p54-fig5-firing-squad-ligne.png`, `p55-fig6-firing-squad-cercle.png`). Everything below marked *observed* comes from running `lines/signals-and-midpoints/firing_squad.py` (`figures`, `sweep 40`, `line 4`, `line 6`, `line 7`); the rest is what the text says, or our reading, and says which.

**The leads, checked against the text.**

- "Speed m" is one automaton every m units of time. The text defines it so (p53): an automaton is in S₁, then S₂, … S_m, "then imposes state S₁ on the next automaton". A larger m is slower. Confirmed.
- Figure 5: the speed-1 signal reaches automaton 5 at about t = 4, a line runs back from it, crosses the speed-3 line at automaton 3 at t = 6, and reaches automaton 2 at t = 7 where the speed-7 line ends; thick (emitter) lines begin at 5 from 4, at 3 from 6, at 2 and 4 from 7; all end at 8. Automaton 4 is reached at t = 7 by a speed-1 line from 3 and a speed-3 line from 5. Confirmed from the figure, with the drawing's own hand-drawn imprecision (the meeting at 5 is drawn a little above 4).
- fn-13 rules out soldiers who "being able to count arbitrarily far" number themselves and fire by count: confirmed. fn-16: "possible with a finite number of states *independent of* k": confirmed, wording exact.
- "The article announces two rules and lists three": confirmed in both texts ("les deux règles suivantes", p53, then *a*, *b*, *c*). Rule *c* is the firing rule, which may be why it was not counted; that is our guess.
- The continuous midpoint: on a line of length L (= n − 1 cells), the reflected speed-1 signal is at 2L − t and the speed-3 at t/3; they meet at t = 3L/2, x = L/2. Confirmed by arithmetic. The same arithmetic for speed 2^k − 1 gives a meeting at x = 2L/2^k: one sweep of the reflected signal marks L/2, L/4, L/8, … in turn, which is why the general sends a whole family of speeds and not only 1 and 3 (our reading of p53; the article does not say why).

**What was run.** The script follows p53 literally. A signal emitted at automaton c at time t₀ with speed m occupies automaton c + j during [t₀ + jm, t₀ + jm + m − 1]. A new emitter sends every speed 1, 3, 7, … (enough to exceed 2n) both ways, only inward at an end. Rule *a*: a signal entering an end makes it an emitter. Rule *b*: two signals travelling towards each other that come to occupy the same automaton make it an emitter; two that swap places in one step (a crossing "between two automata") make both emitters. Rule *c*: an automaton fires one step after it and its neighbours are first all emitters. For the ring, rules *a′*–*c′* with speeds 1 and 3, and a signal runs once round.

**Observed: both figures come out exactly.** Line of 5: emitters at 0 (automaton 1), 4 (5), 6 (3), 7 (2 and 4); all fire at 8 = 2n − 2. Ring of 8: 1 at 0, 5 at 4, 3 and 7 at 6, 2, 4, 6 and 8 at 9; all fire at 10. These are the article's times (p54) to the unit.

**Observed: the rules as printed do not synchronise every line.** For n from 2 to 40, all automata fire together, at 2n − 2, only for n = 2, 3, 5, 9, 17, 33: exactly the lines whose length n − 1 is a power of two. For every other n some automata fire one to five steps before the others (n = 4: automaton 1 at 6, the rest at 7). Fire is meant to be a state "new to all" taken at one instant; under rule *c* read locally this fails. Read globally (everyone fires one step after all are emitters, which no finite automaton can check), the time is later than 2n − 2 for those n (7 for n = 4, 81 for n = 40).

The ring behaves the same way. With speeds 1 and 3, all eight fire together only for n = 3, 4, 5, 7, 8, 16, 32 among 3 to 40, and for n a power of two at 3n/2 − 2 (4, 10, 22, 46). The article claims only n = 8.

**Where the printed rules leave a decision open, and what each choice does.** Four were tried; none rescues the general case (sweep, readings 0–3).

1. *What counts as a meeting* (`pairs`): only signals travelling towards each other, or also a fast one overtaking a slow one. Overtaking adds stray emitters and makes things worse for long lines (n = 40: 65..80).
2. *When a crossing between two automata takes effect* (`edge_time`): no difference on the line, because such a crossing never happens there. A speed-3 signal *dwells* three steps on each automaton, so the speed-1 signal coming the other way always finds it *on* an automaton. For n = 4 the continuous midpoint is 1.5 at t = 4.5; the simulation records a meeting at automaton 2 at t = 5, with the slow signal in its last state S₃, and only one emitter appears where two were wanted. The case "between two automata" in rule *b* is therefore never reached by the signals the article defines, on a line.
3. *Firing, local or global*: above.
4. *Reading the phase* (`place`, reading 4). The state S₁…S_m of the slow signal at the meeting says where inside the automaton the continuous crossing lies (S₁ at it; S₃ of speed 3, half-way to the next). Using it to place one or two emitters, as rule *b* intends, gives 2n − 2 exactly for n = 4, 6, 7, 10–13, 19–21, 24, 25 as well, but not for 8, 14–16, 18, 22, 23, 26–32, 34. The reason, as far as one can see from the runs: the general's family marks the points 2L/2^k of the *whole* line, which fall at quarter and eighth positions inside automata, while the recursion needs the midpoints of the halves *as already rounded*. Rounding errors are then repeated down the halvings.

**Our reading.** The construction on p53 is the continuous idea, stated exactly, and checked on the two sizes where the continuous and the discrete pictures coincide. Figure 5 and figure 6 are both of those sizes. "It is then observed that the 'fire' state appears at time 2n − 2" (p53) is true of the idea and of lines of 2^k + 1; making it true of every n is the work the article attributes to others ("a very complex but finite solution", p52; Balzer's eight states, fn-14), and is exactly the parity bookkeeping that the four rules leave out. This is a hypothesis about why the article stops at two examples; it is not stated there. It does not weaken the article's argument, which needs only that *some* finite automaton does it, and cites the proofs for that.

**What this means for the analogy with this swarm.** Nothing is claimed here; the line's question is the mechanism. One remark for `the-closing-caution.md`: the article's own worked example is exact only on special sizes, which is a fair instance of its p62 caution about the distance between a picture and a proof.

### 2026-11-28 | claude-code | reading

A cold reading of the pass above: the text of p53–p55, fn-13 and fn-16 in both versions, figure 6 as printed,
and `run.py` run afresh and read line by line. Not from the pass's account.

**What holds.** The definition of speed (p53: S₁ … S_m, then S₁ is imposed on the next automaton: one cell every
m units) is quoted correctly. Figure 5 reruns crossing for crossing (`run.py fig5`: 5 at t = 4, 3 at t = 6, 2 and
4 at t = 7, all fire at t = 8). The midpoint algebra checks: the general's speed-(2^{k+1} − 1) signal,
x = t/(2^{k+1} − 1), meets the returning line x = 2L − t at t = L(2 − 2^{−k}), x = L/2^k, and the right half's
first crossing falls at x = 3L/4, t = 7L/4, as stated. The rerun table is byte-identical to `table.txt`: global
fire time 2n − 2 for all 47 lengths with causal rounding; local reading not simultaneous for the 21 lengths
listed; floor rounding misses 2n − 2 for most n. The event log for n = 10 is as described (crossings at
t = 13½ between 5 and 6, at t = 15¾ between 3 and 4 and between 7 and 8, at t = 16⅞ for 2 and 9), and 4 to 7
fire at t = 17, the rest at t = 18.

**What does not hold.**

1. *"In each such case some automata fire at 2n − 3 and the rest at 2n − 2."* False for seven of the 21
   lengths. Observed, by the unchanged script: n = 22 fires at 40, 41, 42; n = 30 at 56, 57, 58; n = 38 at 72,
   73, 74; n = 42 at 80, 81, 82; n = 43 at 82, 83, 84; n = 44 at 84, 85, 86; n = 46 at 87, 88, 89, 90, so some
   automata fire as early as 2n − 5. The pass's general claim (the local reading does not fire together) stands;
   its description of the failure as a single step understates it, and the gap grows with n in this range.
2. *"The ring of eight needs a rule the text does not state."* Not so, on this reading. At t = 8 the speed-1
   signal from 3 (via 2) and the one from 7 (via 8) arrive at automaton 1 together, and likewise at 5 (via 4
   and via 6). That is a meeting of two identical signals on an automaton, which is exactly what a′) governs:
   "one or two emitters appear, sending the same signal back in both directions". The script does not apply
   a′) there only because it removes a signal that reaches an existing emitter before it looks for crossings,
   and makes nothing at a crossing on an emitter. With a new option `reemit` (a′) and b′) hold where an emitter
   already stands, no reflection), `run.py aprime` gives the printed sequence exactly: 5 at t = 4, 3 and 7 at
   t = 6, 1 and 5 re-emit at t = 8, 2, 4, 6, 8 at t = 9, fire at t = 10 (`aprime.txt`). The one decision the text
   leaves open is therefore narrower than the pass says: whether a′)/b′) apply on an automaton that is already
   an emitter. The figure is consistent with either account: its hairpins at 1 and 5 are drawn as a signal
   turning back, and because the two signals meeting there are identical, "turning back", "passing through" and
   "a′) at an emitter" put the same signals on the same cells. The text itself already speaks of a signal
   "bouncing back" (« ricochant ») at the end of the line (p53), so reflection is not foreign to it.
3. Where the two readings part is outside the article. Under `reemit` alone the ring completes only for
   n = 2–10, 12, 14, 16, 20, 24, 28, 32, 40, 48 and stalls for every other size up to 48 (n = 9 completes but not
   simultaneously); under the pass's reflection rule every size completes. So the reflection rule is what a
   *general* ring with S₁ and S₃ needs in this model; for the ring of eight the article treats, it is not needed.
   Our reading: the article claims only the case of eight (« disons 8 »), and nothing in p54 claims the two
   signals suffice for every ring.

**What is missing.** The pass reads rule c) against its own wording but not against the principle stated a
paragraph earlier (p53): the halving goes on "until all the automata are simultaneously, for the first time,
marked and surrounded by neighbours which are all marked" (« ensemble, pour la première fois »). That sentence
describes the goal, an outcome, not a test an automaton applies; it supports the pass's conclusion that c) as
printed is a description of the end state rather than a local transition rule. The pass also reports decision
(i), signals passing through every crossing, as "abandoned, not completed": that reading is set aside on cost,
not shown to fail. Both are now threads.

**Code changed.** `run.py` gains the `reemit` option (default off) and the `aprime` command, and its event
print marks re-emission at an existing emitter. Every earlier output is unchanged: `run.py table` still
reproduces `table.txt` byte for byte, and `fig5` and `fig6` print as before.
