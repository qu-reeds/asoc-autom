---
title: The rule that precedes: who writes the standard automaton?
status: open
priority: 3
anchors: p49, p52, p53, p55, p56, p57, p58, p60, fn-19
needs: 
needs_owner: 
---

## Question

In a hierarchy, the article says, "the channels of transmission are pre-established: the tree precedes the
individual" (p49). In a network of finite automata nothing of the kind precedes the individual, but something
else does: "Of course, all the intelligence is pre-established in the standard automaton" (p55), and that
intelligence "depends not on the network itself but on the problem to be solved" (p55). The French uses the same
word, *préétabli*, in both places. So the acentric system has no commander while it runs, but it has an author
before it runs: someone who knew the problem and wrote the one rule that every member carries. In section 4 the
rule even changes with each question ("*the transition function* $`\Phi_q`$ *depends on* $`q`$", p60), and the
article does not say who installs it. Is the author of the rule a centre, moved from the time of the computation
to the time before it? What does the article's argument lose, or keep, if so?

## Why it matters

The article states the fact and draws nothing from it. Anyone who applies the article to a system whose members
all follow one written rule (this repository's `AGENTS.md` is one) has to say what the rule's author is. That
comparison is an analogy until its terms are stated: an automaton cannot rewrite its transition function, and a
participant here can propose a change to the rule through the same loop as any other work.

## Leads

Not checked against any source.

- The distinction between a centre that acts during a computation and a designer who acts before it is the usual one between a controller and a protocol in distributed computing.
- Deleuze and Guattari's remark that a tree can re-form inside a rhizome may bear on this (the owner alludes to it in setup#2).
- Fiksel's report may say, outside the sections searched on 28 November 2026 (Section 3, from its p. 54), how the terminal relays the sequence of relations to the automata.
- The literature on self-stabilising and on "uniform" distributed algorithms (one program for every network size) may already state the quantifier order of p56 as the dividing line between a protocol and a centre; nothing has been looked for.

## Where it stands

Shaped and opened on 28 November 2026 by a first pass that sets out, from both languages of the article, everything it says is fixed before a computation begins, and reads Fiksel's report on how $`\Phi_q`$ reaches the automata. Established, from the texts: in sections 2 and 3 the rule is chosen knowing the problem and not the network (the definition at p56 puts "there exists an automaton" before "an arbitrary network" and "an initiator chosen arbitrarily"); in section 4 the order is reversed, a rule for each question (Theorem 1, p60), and Fiksel's report says plainly that "the terminal must relay to every automaton the sequence of relations" before each search (his pp. 13–14), which the article omits. So in section 4 the author of the rule is, at least in part, the terminal, a centre acting at the moment the question is put. Reading, not yet tested: the article's claim of a computation "neither programmed nor directed by a central body" (p55) holds for sections 2–3 and does not hold as stated for section 4. The comparison with a written protocol for a swarm is still to be stated.

## Threads

- [x] Every place where the article says what is fixed before the computation begins (p49, p52, p55, p56, p60), set side by side.
- [ ] In section 4, how the automata come to have $`\Phi_q`$: the report says the terminal relays $`q`$ to every automaton (pp. 13–14) but not, in the parts searched, by what channel. Read its Section 3 (from p. 54) and say whether the relay is specified, and whether the four-state terminal limb of p58 could carry it.
- [ ] The arbitrary numbering of the limbs (p56) chooses which spanning tree the network builds: is that numbering part of the rule, part of the network, or a third thing fixed beforehand? Say what changes in the acentric claim on each answer.
- [ ] Shared, discrete time (p53, III) is fixed before the computation and appears in none of the article's statements of what is pre-established. Whether the clock is a hidden centre is a thread of [`what-the-victory-assumes`](what-the-victory-assumes.md); this line asks only whether it belongs in the list of things laid down beforehand, and by whom.
- [ ] State the comparison with a written protocol for a swarm (this repository's `AGENTS.md`) as identity, model or analogy, and where it breaks; the reversal of quantifiers at p60 is the place to start, since a rule rewritten for each task is closer to a section-4 terminal than to a section-3 automaton.
- [ ] Whether the claim "neither programmed nor directed by a central body" (p55) is meant of section 4 at all: the section introduces the terminal as one who "gives a search command" (p57), and the French has *ordre de recherche*.

## Passes

### 2026-11-28 | claude-code | pass

**What the article says is fixed before a computation begins.** Read from both languages of the article (`texts/automate-asocial/`), and, for section 4, from Fiksel's report ([Fiksel 1973](../sources/fiksel-1973.md)). Quotations are from the translation unless the French is given.

*The word itself.* The seed said that the French uses *préétabli* at p49 and p55. It does, but of different things. At p49 it is the *channels*: «&nbsp;les canaux de transmission sont préétablis&nbsp;: l'arborescence préexiste à l'individu&nbsp;». The translation's "the tree precedes the individual" renders *préexiste*, not *précède*. At p55 it is the *intelligence*: «&nbsp;toute l'intelligence est préétablie dans l'automate standard&nbsp;». (Reading: in the hierarchy what exists beforehand is a structure of positions into which the individual is placed; in the acentric system it is a content that every individual carries. The article's own contrast survives the shared word: the network is not laid down beforehand, the rule is.) The same sentence at p55 opens by denying one kind of precedence: the computation is «&nbsp;ni programmé ni dirigé par une instance centrale&nbsp;». So the article distinguishes being *programmed by a central body* from having one's intelligence *pre-established*, and does not say where the line between them falls.

*The places, side by side.*

| place | what is fixed beforehand | who fixes it, as the text says |
|---|---|---|
| p49 (II) | the channels of transmission; the tree, with each individual's position | not said; the tree "precedes" |
| p52 | one transition rule, the same for every soldier ("identical to every other soldier"); a finite set of states whose size does not grow with $`n`$ ("an individual of fixed intelligence") | Moore's problem sets the condition; the solver writes the rule |
| p52 | the initial condition: every soldier asleep at time 0 but the general | the problem |
| p53 (II) | which problems a network solves: "an acentric network can be conceived so as to solve several problems at once" (*peut être conçu*) | a designer, implied by *conçu* |
| p53 (III) | discrete time, the same for all ("Time is discrete") | not said |
| p55 (I) | "all the intelligence" | "pre-established in the standard automaton" |
| p55 (II) | the intelligence "depends not on the network itself but on the problem to be solved" | — |
| p55 (III) | only the maximum degree $`\nu`$: "only the maximum degree $`\nu`$ of each vertex is part of the structure of the automaton" | — |
| p56 | the limbs, "numbered from 1 to $`\nu`$"; the set of states; $`\Phi`$ | the definition |
| p56 | which spanning tree results: "the arbitrary selection of one of them is accomplished by means of the arbitrary numbering of the limbs of each automaton" | not said |
| p57–p58 | the labels on the limbs ($`u`$ on $`(x, r)`$, $`u^{-1}`$ on $`(y, s)`$), copied from the memory graph G; an extra limb to the terminal with states I, 0, 1, 2 | "we place", "we label", "we add" |
| p60 | the state set $`\mathrm{E}_0`$, which "depends only on $`\alpha`$" | fixed once for all questions up to length $`\alpha`$ |
| p60 | the transition function $`\Phi_q`$, which "depends on $`q`$" | not said in the article |

*The order of the quantifiers.* The article's definition of a solvable problem (p56) is: "if there exists a finite automaton $`\mathcal{A}`$ such that the assembly of an arbitrary number of copies of $`\mathcal{A}`$ into an arbitrary network, placed in the initial state of sleep with the exception of one of them chosen arbitrarily as initiator, evolves towards a stationary state which displays the solution" (French: «&nbsp;s'il existe un automate fini … en un réseau quelconque … choisie arbitrairement comme initiateur&nbsp;»). The automaton is chosen first; the size, the shape of the network and the initiator are then arbitrary. (Reading: this order is the exact content of p55 II, "depends not on the network but on the problem". Whoever writes the rule knows the problem and nothing about the network the rule will run in. That is the precise sense in which the author of the rule is not a centre in sections 2 and 3: a centre, in the article's tree, knows the positions; this author cannot.) Theorem 1 (p60) reverses the order: "For every question $`(xqy)`$ … there exists a transition function $`\Phi_q`$ such that …" (French: «&nbsp;Pour toute question … il existe une fonction de transition $`\Phi_q`$&nbsp;»). The rule is now chosen after the question, though still before and independently of G's particular shape. What depends only on the bound $`\alpha`$ is the set of states, not the rule.

*How the automata come to have $`\Phi_q`$.* The article does not say. Fiksel's report does, in one sentence, and at once leaves the mechanism open. On his p. 12: "it is important to note that for every new question asked, the transition function must change." On pp. 13–14: "Before this question can be processed, the terminal must relay to every automaton the sequence of relations $`\mathrm{A}_1, \ldots, \mathrm{A}_n`$ so that $`\Phi_q`$ is uniquely determined. In effect, the automata must be told what specific path they are to search for. The search strategy employed, however, is always the same." (Pages as printed in the report; in the Stanford PDF they are pages 17–19. The quotation was taken from a text extraction of the scan; its wording is clean at these places.) The same report says earlier, on its p. 10, that "the node-automata's only communications with the terminal are at time 0, and at the end of their operation", and that "only the input and output of the control terminal will be specified at present". A search of the extracted text for *relay*, *told* and *broadcast* found no other passage; Section 3, where the report promises the terminal's internal procedures, was not read through. So: the relay is stated as necessary and not specified. "Not found" in the parts searched; not "absent".

(Observed, from p58 and the report's p. 10: the terminal limb has four states, I, 0, 1, 2; in the rules of p59 the terminal's 1 and 2 only start the search at $`x`$ and $`y`$, and an automaton's 1 only reports a path found. Nothing in either text sends $`q`$ along that limb. Hypothesis: because $`\mathrm{Q}(\alpha, \mathrm{T})`$ is finite, one automaton with a larger state set could hold every $`\Phi_q`$ and be told which to use; the telling would take a channel the text does not give, or a coding of $`q`$ in time along the four-state limb, which the text does not describe. Either is a construction someone would have to write; neither is in the sources.)

**What this shows, and what it does not.** Established from the texts: in sections 2 and 3 the rule is fixed knowing only the problem, and the definition at p56 makes this exact; in section 4 the rule is fixed for each question, and by the report's account it is the terminal that makes each automaton's rule determinate before the search begins. Our reading: the seed's question has two answers, not one. The author of the section-3 rule is outside the computation in time and blind to the network, and in that sense not a centre. The section-4 terminal is inside the computation's time (it acts when the question is put, at every question), it addresses "every automaton", and it is what makes the rule determinate: that is very near what the article means by "programmed … by a central body". The article's own wording concedes as much without drawing it out: the terminal "gives a search command" (p57; *ordre de recherche*), and it is "a special organ" that "knows how to count arbitrarily far" (p60). Hypothesis, to be tested: the claim of p55 I, "neither programmed nor directed by a central body", holds as stated for sections 2–3 and fails, as stated, for section 4, where the network is programmed for each question and only the search, not its target, is acentric. Missing, and recorded as threads: the report's Section 3; the status of the limb numbering, which picks the result (p56) and is fixed by nobody the text names; the shared clock (p53), which is laid down beforehand and is in none of the article's statements of what is pre-established; and the comparison with a written protocol for a swarm, which this pass has not attempted.
