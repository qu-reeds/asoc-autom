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

- Identical processors in a symmetric network cannot break the symmetry by deterministic means (Angluin, 1980): the single initiator is doing real work.
- Agreement is impossible in an asynchronous system if even one process may fail (Fischer, Lynch and Paterson, 1985).

From a second model's advice on the setup prompt, forwarded by the owner ([record](../sources/forwarded-advice-2026-11-28.md)). Unchecked, like the rest:

- Six problems a swarm has, of which the firing squad is only the first: synchronisation, mutual exclusion, agreement, detecting termination, discovering work, recovery.

## Where it stands

One pass, not yet read cold. The article's hypotheses are gathered with their places (nine; the one the article never states is that every automaton steps at every unit, all at once). Its formal definition (p56) admits disconnected networks, which the result cannot cover: a gap in the statement. Checked at source: Halpern and Moses prove that with unbounded delay nothing becomes common knowledge that was not so already, that simultaneous action needs common knowledge, and (footnote 4) that a global clock is "essentially all" that escapes this. Reported but not opened: Nakamura's asynchronous automata simulate synchronous ones, so a clockless network can fire at the same simulated step but not the same instant. The fault-tolerant "distributed firing squad" (from 1985) keeps rounds and simultaneity but drops sparse networks, finite states and the single initiator, so it is a different problem under the same name. Our reading: the clock is not a centre of decision but is a centre of time, and simultaneity is exactly what depends on it; "hidden centre" is an analogy that breaks at information.

## Threads

- [x] List the hypotheses of the acentric firing squad exactly as the article states or implies them, with the place.
- [ ] Hypotheses dropped, still to do: identical automata (2, beyond fn-13), local reading (3), bounded degree (4), fixed network (8, the article's own question at p55 III), stable sleep (9). Done in the pass of 2026-11-28: the clock, failures, the initiator.
- [ ] Reopen the 1972 chapter, §2.3 (pp. 228–230): does the self-synchronised network tolerate arbitrary delays, as Nakamura's does, or does every automaton still step at every tick? This decides whether the chapter already did without the clock or only without its external source.
- [ ] Open Nakamura 1974 (or the 1981 JCSS paper) and check Fatès's account; open Golze (Fatès's ref. 50) for the claim that the firing squad "would not be solvable" without global synchronisation, and say in which model.
- [ ] Is there a firing squad for a sparse network of finite automata in which some automata may stop (crash), in the article's own terms? Not found in this pass.
- [ ] Open Schmid and Worsch (2004) and find Jiang's ring result: does a second initiator break the ring solution of p54?
- [ ] Fischer, Lynch and Paterson (1985) remains a lead: state it from the paper and say whether it bears on the firing squad at all (it concerns agreement, not simultaneity).
- [x] Is the shared clock a hidden centre? Argue both sides.
- [ ] What a swarm without a clock should want in place of simultaneity: test the hypothesis that agreement on order (a common history of commits) is the swarm's substitute, against `checkpoint-not-inbox`.
- [ ] Observed: the definition of p56 says "an arbitrary network" after allowing disconnected ones. The original agrees ("connexe ou non", then "en un réseau quelconque"). Does the 1972 definition (p. 225) say "connected"? Possibly a note for `translation-notes` or for the article's own slips.

## Passes

### 2026-11-28 | claude-code | pass

**What was read.** The article, section 3 and the start of section 4 (p50–p57, fn-13, fn-16), in the translation and against the original where a word mattered. At source, through their PDF text layers: [Halpern and Moses](../sources/halpern-moses-1990.md), §§7–8 (arXiv pp. 18–22); the introduction of [Dolev, Hoch and Moses](../sources/dolev-hoch-moses-2012.md) (author's copy, pp. 1–3, and its references); [Fatès's guided tour of asynchronous cellular automata](../sources/fates-2014.md), §5.1 (arXiv pp. 12–13). Only as records found by a web search: [Coan, Dolev, Dwork and Stockmeyer](../sources/coan-dolev-dwork-stockmeyer-1989.md), [Burns and Lynch](../sources/burns-lynch-1987.md), [Nakamura 1974](../sources/nakamura-1974.md), [Schmid and Worsch](../sources/schmid-worsch-2004.md). The 1972 chapter ([Rosenstiehl, Fiksel and Holliger](../sources/rosenstiehl-fiksel-holliger-1972.md)) could not be reopened here: the download returned a 269-byte HTML page, not the PDF. Where this pass uses it, it relies on that source file and on the quotations checked by the reading of 2026-11-28 in [from the line to any graph](from-the-line-to-any-graph.md), and says so.

This pass takes the first thread to the bottom (the hypotheses as stated) and the third (is the clock a centre) as far as the sources allow. The second (each hypothesis dropped) is done for three hypotheses out of nine; the rest are threads.

#### 1. The hypotheses, as the article states or implies them

The article never lists its hypotheses in one place. Gathered from where it uses them, the theorem of p52 ("in any connected network organisation, in which any automaton can serve as initiator, the synchronisation problem remains solvable by a very elementary finite automaton") rests on these:

1. **The requirement.** All fire "at the same unit of time", in a state "new to all (none must have assumed it during any earlier unit of time)" (p51). Not "eventually", and not "in a wave".
2. **Identical automata of fixed size.** "Each soldier (identical to every other soldier)"; the question is whether the problem stays solvable "with a *constant* number of states, that is, with an individual of fixed intelligence (independent of $`n`$)" (p52). fn-13 says what this rules out: soldiers "able to count arbitrarily far". fn-16 extends it to the family of signals: "a finite number of states *independent of* $`k`$".
3. **Local reading only.** The rule takes "into account only the present state of the soldier and of their neighbours" (p52); "At every time $`t`$, an automaton reads the state of its neighbours" (p52, observation I); "an automaton 'reads', through one limb, the state of the limb to which it may be connected" (p55, II).
4. **Bounded degree, with numbered limbs.** "Only the maximum degree $`\nu`$ of each vertex is part of the structure of the automaton" (p55, III); "$`\nu`$ limbs numbered from 1 to $`\nu`$" (p56). The numbering is load-bearing: it is what makes "the arbitrary selection" of one spanning tree possible (p56).
5. **A connected network.** "Provided that it has a minimum of organisation (as a connected network)" (p50); "any connected network organisation" (p52); "a spanning tree of a connected graph" (p56). Observed: the formal definition of p56 says "an arbitrary network", and the sentence before it allows the network to be "either connected or not". Read literally, the definition would demand a solution on disconnected networks too, which no automaton can give (a component without the initiator never wakes, by p53, III). The theorem of p57 is stated for "an arbitrary graph" after a construction that needs connection. This is a gap in the statement, not in the result.
6. **One initiator, everyone else asleep.** "At time 0 the soldier is asleep. Only the general awakens" (p52); "placed in the initial state of sleep with the exception of one of them chosen arbitrarily as initiator" (p56). The article's defence (p53, II) is that the initiator can be any automaton and that "an acentric network can be conceived so as to solve several problems at once, starting from different initiators": several problems, each with one initiator, not one problem with several.
7. **Discrete time, the same for all.** "At each unit of time" (p52); "Time is discrete" (p53, III); the transition function gives the state of every limb "at time $`t + 1`$" from the states "at time $`t`$" (p56). Implied and never said: every automaton makes a transition at every unit, and all at once. Nothing in the article is asynchronous.
8. **No failures, a fixed network.** Nowhere stated, everywhere assumed: every automaton follows the rule, every reading is correct. The article names network change as a further question, not as part of the result: "Automata which, for a given problem, can tolerate a modification of the network during computation are particularly interesting" (p55, III).
9. **Sleep is stable.** Implied by p53, III ("asleep until time $`d(x)`$"): an automaton that reads only sleeping neighbours stays asleep. The 1972 chapter states it as a convention (p. 223, per its source file).

#### 2. Three of them dropped

**The common clock (7).** Dropping it makes the requirement (1) undefined before it makes it unsatisfiable: "the same unit of time" has no meaning without a unit shared by all. Two results bear on what can be kept.

*What a source says.* Fatès (2014, p. 12) reports that Nakamura (1974) showed "how to simulate a given q-state deterministic rule with an asynchronous rule that has the same neighbourhood and whose state space is extended to 3q² states", by a construction in which "when a cell is updated, it then waits the neighbouring cells to 'catch up' and makes the next transition only when all its neighbours are up to date". Of Golze's alternative, which adds a dimension, Fatès writes that "this technique, called 'global synchronisation', is presented as a means to solve various problems, such as the Firing Squad Synchronisation Problem, which would not be solvable without this requirement" (pp. 12–13). Nakamura's paper itself was not reached.

*Our reading.* An asynchronous network of finite automata can run any synchronous one, the firing squad included, and still have identical automata of fixed size (multiplied by 3q²). What it gives is a firing at the same *simulated* step: each automaton enters "fire" when its own copy of the simulated computation reaches step 2n − 2. In real time those moments are spread out. The construction keeps every hypothesis of the article except (7), and keeps the letter of (1) only in the simulated time. The 1972 chapter's self-synchronised network (§2.3, pp. 228–230; three positions, "freed from any external clock", p. 229) appears to be the same move, with each automaton "possibly behind its neighbours by one step"; whether it also tolerates arbitrary delays, as Nakamura's does, or assumes that every automaton still steps at every tick, could not be checked here and is left as a thread.

*What a source says, on the stronger requirement.* Halpern and Moses prove that in a system where communication is not guaranteed, "nothing can become common knowledge unless it is also common knowledge in the absence of communication" (arXiv p. 21, after Theorem 5, p. 20), and that "simultaneous coordinated attack requires common knowledge (as is shown in Proposition 4); nothing less will do" (p. 21). Theorem 7 (p. 22) extends Theorem 5 to systems where every message arrives but "there is no bound on message delivery times", which they note is how asynchronous systems are often defined. Their footnote 4 (p. 21) is the sentence this line was looking for: "the possible presence of some sort of global clock is essentially all that stops us from saying that no fact can become common knowledge if it was not already common knowledge at the beginning of a run."

*Our reading.* Here the correspondence with the article is a **model**, not an identity: Halpern and Moses's agents are processors exchanging messages, not finite automata reading neighbours' states, and their impossibility is about acting at the same real instant on information that arrived by unreliable or unboundedly slow channels. Under that mapping, the article's firing squad works because its channels are perfect and its clock global: reading a neighbour at time t is a message delivered in exactly one unit, and the firing at 2n − 2 is an action on a fact (that the computation has ended) which the global clock makes common knowledge at that tick. Take away the bound on delay, and real-time simultaneity is impossible however clever the automaton.

**Reliability (8).** *What a source says.* Dolev, Hoch and Moses (pp. 1–2) state the problem as the distributed literature has it since Burns and Lynch (1987) and Coan, Dolev, Dwork and Stockmeyer (1989), their references [2, 3]: "(a) if some process fires in round r then all the non-crashed processes fire simultaneously in round r; (b) if a correct process receives a go input in round r0 then it will fire at some later round r > r0 ; and (c) a process fires in round r only if some process received a go input in some round r0 < r." Their model is "a fully connected network where up to t processes may crash" (abstract). They add that "the firing squad problem is a primary example of a problem requiring simultaneously coordinated actions by the non-faulty processes", that "simultaneous coordination has been shown to be closely related to the notion of common knowledge", and that "the time at which a simultaneous action that is based on initial values or external inputs can be performed depends in a crucial way on the pattern in which failures occur" (p. 2). A retrospective found by web search says that Burns and Lynch's problem "assumes that processes operate in synchronous rounds but do not have a common start time" (second-hand; [Burns and Lynch](../sources/burns-lynch-1987.md)).

*Our reading.* When failures are admitted, the problem that keeps the name is no longer the article's. Four of its hypotheses go at once: the network is complete rather than sparse and of bounded degree (4); processes exchange messages of unbounded content rather than finite states (2); the "go" comes from outside, to any process, rather than from a sleeping network's one initiator (6); and the round structure is kept (7) while a common start is dropped. Simultaneity survives, but it is bought with full connection and unbounded messages, and it is paid for in time that depends on how many fail. Nothing found here answers the question in the article's own terms: a sparse network of fixed-size automata in which some automata may stop. That is left as a thread.

**One initiator (6).** *What a source says.* A search found Schmid and Worsch (2004) on a line with "a number k ≤ n of generals and arbitrary initial positions", including an "asynchronous multi-general FSSP" where generals begin at different times, and a 2019 preprint that credits Jiang with showing that "if more than one general are allowed then FSSP for rings has no solutions even if we require all generals to be activated simultaneously". Neither was opened (the first refused a secure connection; the second is a citation of a citation). The 1972 chapter's Theorems 1 and 2, as checked in the neighbouring line, show that networks started in symmetric states cannot compute connectivity; its remedy is a start "with all states identical except one" (p. 234).

*Our reading, a hypothesis.* The initiator does real work: it is the only asymmetry in the initial state. The article is right that it is not a hierarchy (it gives no orders and anyone may be it), but it is not dispensable either, and if the ring result is right, two of them already break the ring solution of p54.

#### 3. Is the shared clock a hidden centre?

*For.* The article defines the centre it wants to do without as "a decision-making centre external to the line, giving a common order" (p51, figure 3). The tick is external to the network, it reaches every automaton at once, and it is a common order: change state now. Halpern and Moses's footnote 4 says that a global clock is essentially the only thing that lets a fact become common knowledge without communication; the general of figure 3 is the other. In this precise sense the clock does for the automata what the general does for the soldiers: it is the one thing they all receive together.

*Against.* The centre of the article is a vertex of the graph of information: hierarchy is a matter of discernible vertices and of a tree (p50–p51). The clock is not a vertex, gathers nothing, "totalises" nothing (p50), and carries no content that depends on the problem: the same tick serves every problem the network solves. It belongs with the transition rule and with the number of limbs, among the things "pre-established in the standard automaton" (p55, I), not among the things the network computes. And the 1972 chapter removes it from inside the network, by automata of three positions (pp. 228–230).

*Our reading.* Both are right about different things, and the difference is the useful result. The clock is not a centre of *decision*; it is a centre of *time*, and simultaneity is exactly the property that depends on it. When the 1972 chapter takes the external clock away, it keeps a pacemaker, the initiator x₀, from which every tick spreads (the reading of 2026-11-28 in the neighbouring line, from the chapter's pp. 229–230); and Nakamura's construction, as reported, keeps simultaneity only in the simulated time. So "no general is needed" holds in the article's sense, no vertex directs another, and fails in a weaker sense the article does not discuss: something shared by all has to supply the instant. Calling the clock a "hidden centre" is therefore an **analogy**, and it breaks at information: a centre receives and decides; a clock does neither.

#### 4. What a swarm without a clock should want instead (begun)

*Observed in the files.* This swarm is not without a clock. `limits.conf` carries a `quiet_at` time in UTC, holds are leases with an `until`, and AGENTS.md asks each participant to pass a checkpoint "at least every ten minutes". A `quiet_at` is a firing squad of the weaker kind: every participant stops at its first checkpoint after the time, so the stops are spread over about ten minutes, not simultaneous, and nobody needs them to be.

*Our reading, a hypothesis.* Halpern and Moses's own suggestion (p. 21) is to weaken simultaneity, and they show that even "if one party attacks then the other will eventually attack" cannot be guaranteed over unreliable channels, while a probabilistic version can. What a swarm working through a repository can have instead is agreement on order rather than on time: a push either lands or is rejected, so every participant who fetches sees the same sequence of commits. That is close to what Dolev, Hoch and Moses call "continuous consensus", "the lists at all non-faulty processes are guaranteed to be identical at all times" (p. 2), with "at all times" weakened to "at each checkpoint". The correspondence is untested; it is a thread, and it overlaps [checkpoint, not inbox](checkpoint-not-inbox.md).
