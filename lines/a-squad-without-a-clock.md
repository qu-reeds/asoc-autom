---
title: A squad without a clock: can an asynchronous line fire at all?
status: open
priority: 2
anchors: p51, p52, p53, p56
needs: web, math
needs_owner: 
---

## Question

The acentric firing squad (p52–p53) assumes, without saying so, that every automaton steps at every unit of time, all at once. Take that away: a line of identical finite automata, each stepping after an arbitrary finite delay. Is there still a rule by which they all enter the firing state, and in what sense of "at the same time"? What has been proved about this, by whom, and under which exact definition of asynchrony?

## Why it matters

The article's own definition of the problem puts the clock into the requirement: the soldiers are to reach "fire" "*all together* (at the same unit of time)" and in a state "*new to all*" (p51). Its definition of a network of automata (p56) makes every limb change state from time *t* to time *t + 1*. A swarm working through a repository has no such common step. Whether the acentric victory survives the loss of the clock, and which of the article's problems survive it, decides how far the article can be carried over to such a swarm, and in which of the three senses (identity, model, analogy).

A first answer, at the level of the authors' abstract only, is in the pass of 28 November: Lipton, Miller and Snyder state that firing-squad-like synchronisation *cannot* be solved by delay-bounded asynchronous systems, while results of a determinate computation *can* be carried over from synchronous to asynchronous execution. If that holds as stated, the article's problems divide: the squad (simultaneity) does not survive asynchrony; the problems of p56, defined by a stationary state that displays the solution, may.

## Leads

- [Nakamura 1981](../sources/nakamura-1981.md) cites it; [Golze 1978](../sources/nakamura-1981.md) (in that record's reference list) is the "global synchronisation" construction Fatès describes ([fates-2014](../sources/fates-2014.md)).
- Recalled, unchecked: with a simulation of synchrony, the automata reach the firing state at the same *simulated* step but at different real instants. The abstract of Lipton, Miller and Snyder (pass of 28 November) is consistent with this but does not say it in these words.

## Where it stands

Opened from a seed on 28 November 2026. One pass. The authors' own abstract of Lipton, Miller and Snyder (FOCS 1975), read through OpenAlex, states two results: for a "delay bounded" asynchronous model, *persistence* and *determinacy* suffice for a synchronous execution to be relaxed to an asynchronous one "with no change to the result", in at most (D + 1) times the synchronous time; and "synchronization problems, similar to the 'firing squad synchronization problem', cannot be solved by delay bounded asynchronous systems". The paper's body has not been read, so the exact model, the exact class of "similar" problems and the proof are unknown here. The bearing on the article (the squad does not survive asynchrony; stationary-display problems of p56 may) is our reading and a hypothesis, not a finding.

## Threads

- [ ] Open Lipton, Miller and Snyder 1977 (or its FOCS 1975 version, pp. 19–28, DOI 10.1109/SFCS.1975.27) and state the impossibility result exactly: the model of delay, what "similar to" the firing squad covers, and the proof. Abstract read; body not (the publisher's open-archive copy was not reached by an ordinary fetch).
- [ ] Does their impossibility rest on the *delay bound* being unknown to the automata, or on the absence of any common time at all? State what would have to be added (a known bound D, a shared pulse) for a squad to fire, and whether that addition is a hidden centre.
- [ ] Is the article's spanning-tree automaton (p56, five states per limb) persistent and determinate in Lipton, Miller and Snyder's sense? If so, their relaxation result says its stationary output survives asynchrony on a line; say whether the result extends beyond linear structures to the arbitrary networks of p56.
- [ ] Read Nakamura 1981 (publisher's open archive; an automated fetch was refused) for what its transformation preserves of simultaneity.
- [ ] Set the result beside the article's definitions (p51 "at the same unit of time", "new to all"; p56 "time *t* … time *t + 1*", "a stationary state which displays the solution") and say whether it is an identity, a model or an analogy for a swarm without a clock. A first reading is in the pass of 28 November.
- [ ] Hand to [what the victory assumes](what-the-victory-assumes.md): the article's victory (p51) is won under a hypothesis (a common step) that, by this abstract, cannot be removed for the squad itself.

## Passes

### 2026-11-28 | claude-code | pass

**What was read.** The abstract of R. J. Lipton, R. E. Miller and L. Snyder, "Synchronization and computing capabilities of linear asynchronous structures", 16th Annual Symposium on Foundations of Computer Science, 1975, pp. 19–28, as OpenAlex holds it for the conference record (the journal version, *J. Comput. System Sci.* 14 (1977), pp. 49–72, has its abstract elided in OpenAlex, Semantic Scholar and Crossref). Nothing beyond the abstract was read. The journal version's reference list (Crossref deposit) cites Moore's firing-squad note of 1964 and, for its method, Church 1936 on conversion, Rosen 1973 on Church–Rosser theorems, and Keller 1974, "A fundamental theorem of asynchronous parallel computation": that is, the result about results is of Church–Rosser type.

**What the source says** (abstract, quoted in full in [the source record](../sources/lipton-miller-snyder-1977.md)). A model is defined for "delay bounded asynchronous parallel systems". "Persistence and determinacy" are "shown to be sufficient to guarantee that a synchronous execution policy can be relaxed to an asynchronous execution policy with no change to the result of the computation", and "the asynchronous execution time is only (D+1) times the synchronous execution time, where D is the delay bound". "A wide class of recognition problems is identified which can be solved by linear asynchronous structures." And: "it is shown that synchronization problems, similar to the 'firing squad synchronization problem,' cannot be solved by delay bounded asynchronous systems."

So the seed's question has, at abstract level, a negative answer, and it comes paired with a positive one. That is the shape worth recording: in one paper, the same authors show that the *results* of a determinate computation survive the loss of the clock and that the *simultaneity* of the squad does not.

**Our reading, against the article.** The article defines the squad's goal in terms that presuppose a common unit of time: «&nbsp;*tous ensembles* (à la même unité de temps)&nbsp;», a state «&nbsp;*nouvelle pour tous* (aucun ne doit l'avoir prise aux unités de temps antérieures)&nbsp;» (p51). In an asynchronous system there is no common unit to be "the same" or "earlier" in; the requirement itself has to be redefined before it can be failed, and how Lipton, Miller and Snyder redefine it is exactly what the abstract does not say. The article's general definition (p56) has two parts that fare differently. Its transition function takes the states "at time *t*" to those "at time *t + 1*", which is synchrony; but its criterion of solvability is that the network "evolves towards a stationary state which displays the solution of the problem". A stationary display is a *result* in the abstract's sense, not an instant. Our hypothesis, then: the problems of p56 onwards (spanning tree, circular walk, the semantic memory of p57 ff.) are of the kind the relaxation theorem could carry over to asynchrony, provided the automata are persistent and determinate in the paper's sense; the firing squad, the article's chosen test case for acentrism (p51), is of the kind that, by the same paper, cannot be carried over. Two cautions. Their model is *linear*; p56 is about arbitrary networks, so any extension is ours. And whether the article's automata meet the two conditions is unchecked.

**Which of three things.** Between the article's squad and a swarm working through a repository, the abstract makes the correspondence at best a **model** with a stated, unmet assumption (a common step), and for simultaneity specifically an **analogy that breaks** exactly where the paper puts its impossibility. For stationary results (a file that, once every participant has passed, displays an answer) the relaxation theorem suggests a model may hold; that is a hypothesis to be tested against the paper's definitions of persistence and determinacy.

**Not found, not reached.** The paper's body: the publisher's open archive was not reached by an ordinary fetch, and no other copy was found in two searches. Whether "similar to" covers the squad exactly as Moore stated it, and whether the impossibility needs the delay bound to be unknown, are open (threads).
