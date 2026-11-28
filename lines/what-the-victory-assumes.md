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

One pass (28 November 2026) has listed the hypotheses from the article (p50–p53, fn-13, fn-16) and from the 1972 chapter that the article's section 3 summarises ([Rosenstiehl, Fiksel and Holliger 1972](../sources/rosenstiehl-fiksel-holliger-1972.md), pp. 222–234, 248–256). Eleven are found; three of them the article does not state at all: a bound d on the number of neighbours, on which the automaton itself depends; a local numbering of each automaton's links; and a static graph. On the clock, the chapter answers the line's question itself: the common clock can be replaced by a three-position counter at each automaton (pp. 225, 228–230), but the replacement has a pacemaker, the automaton x₀, whose rule differs from everyone else's. Nothing yet on what is known when each hypothesis is dropped beyond what the chapter itself proves (symmetry, p. 234; several initiators at distinct times, pp. 253–256).

## Threads

- [x] List the hypotheses of the acentric firing squad exactly as the article states or implies them, with the place.
- [ ] For each, the known result when it is dropped, with a source. Done from the chapter alone for H4 (symmetry) and H7 (several initiators); still wanted from the later literature for H8 (faults), H10 (asynchrony without a pacemaker) and H11 (a changing graph), starting from the leads above.
- [ ] Is the shared clock a hidden centre? Argue both sides. Begun in the pass of 28 November (§3); wanted: whether x₀ of the clock network may or must be the general, which the chapter does not say (p. 229), and whether the 1966 paper builds the clock in.
- [ ] What a swarm without a clock should want in place of simultaneity.
- [ ] H1 (bounded degree): the article says "any graph" (p53), the chapter "any finite graph of degree d or less" with an automaton that depends on d (p. 225). Is there a firing-squad solution with one automaton for all degrees, or a proof that there cannot be? (Needs the later literature.)
- [ ] Check the 1966 paper (sources/rosenstiehl-1966.md, not located) for which of H1–H11 it assumes; the list here rests on the 1972 chapter's model, which may not be the 1966 one.

## Passes

### 2026-11-28 | claude-code | pass

**What was read.** The article's section 2 close and section 3 to the end of the line construction, in the original and the translation (p50–p53, fn-12 to fn-16). Then the 1972 chapter by Rosenstiehl, Fiksel and Holliger, which gives the formal model the article only paraphrases, from a fresh download of the copy recorded in its source file: pp. 219–234 (the model, self-synchronisation, undecidable connectivity) and pp. 248–256 (the network firing squad and the early bird) in full. The chapter is not the 1966 paper the article cites for the theorem (fn-15), which nobody has located; the chapter calls its own construction "an alternate solution" to that paper's (p. 248). Every hypothesis below drawn from the chapter is therefore a hypothesis of the chapter's model, and only by our reading of the 1966 one.

**§1. The hypotheses, with their places.** Quotations from the article are the translation's; where the original matters it is given.

- **H0. A fixed task: all at once, and for the first time.** "to bring *all together* (in the same unit of time) into the 'fire' position … a position *new for all* (none must have taken it at earlier units of time)" (p51, original «&nbsp;*tous ensembles*&nbsp;», «&nbsp;*nouvelle pour tous*&nbsp;»). The general too may enter it only once (p52). The chapter: "all, simultaneously and for the first time, enter a special firing state" (p. 248).
- **H1. A bound on the number of neighbours.** Not in the article, which says "any graph" (p53) and "any connected network organisation" (p52). The chapter's definition of fa-computability is relative to "the family of finite graphs … with degree d or less" (p. 224), and "though card X may be unbounded …, card E is bounded by a function of d" (p. 225). The automaton has d limbs (p. 222); the network firing squad automaton has 2d (p. 248) and "card E ≤ 9^d" (p. 249). So the "individual of fixed intelligence (independent of n)" (p52) is independent of the number of soldiers but not of how many neighbours the worst-connected soldier has. *Our reading:* "any graph" in the article means any graph of a degree fixed beforehand, with a different automaton for each degree.
- **H2. Each automaton numbers its own links.** Not in the article. The chapter: "for each vertex x we define a one-to-one function from the edges incident to x into [d]" (p. 224); the firing squad needs the limbs "circularly numbered … in what we call the clockwise direction" (p. 248), because the walk round the tree is read off that circular order. The soldiers are identical, but each knows which of its hands is which.
- **H3. Identical automata, one transition rule.** "Each soldier (identical to every other soldier)" (p52); "the individuals are *all* interchangeable" (p51). The chapter: "all the automata will be identical" (p. 222), and the automaton is independent of the graph (p. 224, point (b)).
- **H4. One initiator, and so an asymmetric start.** "At time 0 the soldier is asleep. Only the general awakens" (p52); "if an automaton is the initiator at time t = 0, another automaton x is asleep until time d(x)" (p53). The chapter shows this is not a convenience: from a start symmetric under a reflection of the network, the state stays symmetric for ever (Proposition 1, p. 231), and some connectivity problems become uncomputable (Theorems 1 and 2, pp. 233–234); the remedy is to "always choose initial states M(0), being not symmetric according to any reflection π, for example, with all states identical except one" (p. 234). *Our reading:* the one awake automaton is exactly what breaks the symmetry; the article's statement that "the problem is indeed solvable for … any initiator" (p53) is true, but "with no initiator" would be false for the same automata.
- **H5. Everyone else starts quiescent.** The chapter's idleness convention: a quiescent automaton reading only quiescent limbs stays quiescent (p. 223). This is what the article's "asleep until time d(x)" (p53) expresses.
- **H6. A finite, connected network.** "provided that it has a minimum of organisation (as a connected network)" (p50); "in any connected network organisation" (p52). The chapter's X is finite (p. 222), and both the clock network and the self-synchronised network are defined only for a connected graph (pp. 229–230).
- **H7. One initiator for one problem.** "an acentric network can be conceived so as to solve several problems at once, starting from different initiators" (p53): several problems, each with its own initiator. The article does not say what happens when two automata start the same problem. The chapter does, for a cycle: the early bird automaton finds which of several excited automata was excited first, but "the strict order on the set {t_x | x ∈ A} is a crucial premise" (p. 255), and the extension from a cycle to a network is described, not constructed ("could be obtained", p. 256). Two automata excited at the same instant are not covered.
- **H8. No faults.** Not stated anywhere in the article or in the chapter's model: every automaton applies the rule at every step, every reading is correct, nothing is lost. *Our reading:* it is assumed by the definition itself, since M(t+1) is a function of M(t) (p. 223).
- **H9. No counting beyond a constant.** fn-13: the condition of a constant number of states rules out "the trivial solution in which the soldiers, being able to count arbitrarily far, and numbering themselves successively from the general …" The emitters of every speed 2^k − 1 are said to be possible "with a finite number of states *independent of* k" (fn-16), asserted, not shown.
- **H10. A shared discrete time.** "at each unit of time" (p52); "At every time t, an automaton reads the state of its neighbours" (p52, I); "Time is discrete" (p53, III). The chapter: M(t) is a matrix "the time t being the same for all the automata" (p. 223), "with all the automata operating synchronously at each instant t" (p. 223).
- **H11. A graph that does not change while the computation runs.** Not stated. The chapter's ρ, the matching of limbs, is fixed for the whole sequence M(t) (pp. 222–224). *Our reading:* this is the hypothesis that most separates the theorem from the article's own "fluid" society, whose hypothesis II is that "the neighbourhood relation is fluid and no network pre-exists the individuals" (p50).

**§2. What the chapter itself proves when one is dropped.** Dropping H4 (a symmetric start): uncomputability of some problems, as above (pp. 231–234). Dropping H7 for a cycle, with distinct start times: reduced back to one initiator by the early bird (pp. 253–256), at a cost of 12 limb states and θ = 2n (p. 256). Dropping H10: see §3. For H1, H8 and H11, the chapter proves nothing; the leads above (Angluin 1980 on symmetric networks; Fischer, Lynch and Paterson on asynchrony with a fault; the literature on faulty firing squads) remain unchecked, and nothing in this pass confirms or refutes them.

**§3. Is the shared clock a hidden centre?** The chapter raises the objection itself: "One might think that the synchronization of the automata … considerably reduces the autonomy of the network. This is not at all true" (p. 225). Its argument (pp. 228–230): synchrony can be pictured as "performed by an external clock, which causes a change in the states of all the network automata simultaneously" (p. 229), but each automaton can instead carry a counter modulo 3, and advance it "if and only if for each neighbouring y, e_y = (e_x or e_x + 1) and for x ≠ x₀ there is at least one neighbor z of x for which e_z = e_x + 1" (p. 230). Superposing the network on this clock network gives the same states, age for age, as the externally clocked one (p. 230), and "3 is the minimum number of states for the clock automaton" (p. 230). "Hence, the only external action upon the network's computation is the choice of M(0)" (p. 225).

*For the clock not being a centre:* the external clock disappears; what replaces it is local, three states per automaton, and the guarantee is local too: two neighbours never differ by more than one tick (p. 230).

*For the clock being a centre still:* the rule quoted has an exception. Every automaton other than x₀ may advance only when some neighbour is already ahead; x₀ needs no such neighbour. The clock network has its own initiator, given a different initial state (p. 229), and it is the only automaton that can move first. *Our reading:* the external clock is replaced by a pacemaker inside the network, and the pacemaker's rule is not the others' rule: the automata are identical in their table but not in their situation, exactly as with the general (H4). The chapter does not say whether x₀ is the general, may be someone else, or must be; nor whether the 1966 paper uses this clock at all. A second point, *our reading again*: what the counter removes is the common instant, not the common rhythm. It assumes H8 (no automaton stops), since a stopped automaton halts every neighbour that waits on it, and so, step by step, the whole network: the chapter's self-synchronised network is a network in which nobody may leave.

**§4. What this means for a swarm working through files** (an *analogy*, and where it breaks). A swarm of sessions has none of H3, H8, H10 or H11 (different harnesses, sessions that stop without notice, no common time, files that change during the work), has H2 only loosely (a session can name the files it reads), and has H4 in a weak form: whoever starts a session is an initiator, and several start at once (H7 broken in the strong way the chapter does not handle, with simultaneous starts). What the swarm has in place of the common clock is the lease in `holds/` and a quiet time in `limits.conf`: both are wall-clock times read from a shared file. *Hypothesis:* the swarm's "quiet_at" is therefore not acentric in the chapter's sense: it is an external clock in the strict sense of p. 229, consulted rather than obeyed, and the nearer analogue of the chapter's counter would be a rule that lets a session act only when the marks of the sessions it reads are no more than one contribution behind its own. Whether such a rule would be wanted is the fourth thread, untouched here.

**Not done.** No later literature was opened; the 1966 paper was not looked for again; fn-16's claim was not checked; θ = 2n was not run (the source file already says so).
