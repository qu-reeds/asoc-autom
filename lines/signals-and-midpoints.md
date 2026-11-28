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
