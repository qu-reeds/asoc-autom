---
title: The gradient of authority: Thom's ball, the cloud of mosquitoes, and the tree
status: open
priority: 1
anchors: p48..p51, fn-6..fn-11
needs: web, math
needs_owner: 
---

## Question

Section 2 quotes René Thom to say that strict hierarchy is the simplest stable form of a society: authority is a
potential, information flows down its gradient, so no path closes on itself, so the structure is a tree. What is
the argument, step by step? And what are the "fluid" and "locally fluid" societies set against it?

## Why it matters

This is where "tree" stops being a picture and gets a definition: a connected graph without cycles, the
discrete shadow of a gradient flow (p49). Without it, the later sentence "graphs other than trees are
permitted" (p51) has nothing to push against. The passage is dense and leans on a book most readers do not have
to hand.

## Leads

Recollections of the session that opened this line. None has been checked against a source: verify each or strike it.

- The quotations are from Thom, Stabilité structurelle et morphogenèse, p. 319 (fn-9, fn-10): the article says so; the book is not yet located.
- "Catastrophically" is used in Thom's technical sense: a discontinuity in behaviour.
- The smooth theorem behind fn-8 is standard Morse theory: a Morse lemma at a non-degenerate maximum plus the deformation lemma with no critical values in between (Milnor, *Morse Theory*, 1963, Lemma 2.2 and Theorem 3.1, unchecked; a fetch of the book was not made). Whether the conclusion survives a degenerate maximum is unchecked.

## Where it stands

One pass (28 November 2026), on the first thread. The argument of p49 is laid out step by step, with the quotation marks of both texts showing which steps are Thom's (as quoted) and which are the authors'. Notes 7 and 8 are identified as the extreme-value theorem and a Morse-theoretic ball theorem; the discrete passage is matched, as an identity under stated assumptions, with Forman's discrete Morse theory on a graph. The main finding is a gap: "no closed trajectories" by itself gives only an acyclic chain of command, not a tree; what yields the tree is Thom's single superior and single critical point. Thom's book is still not located; the smooth theorem of fn-8 rests on an unchecked citation of Milnor.

## Threads

- [x] Reconstruct the argument from gradient flow to tree in plain steps, marking which are Thom's and which the authors'.
- [ ] Check the smooth theorem of fn-8 in Milnor's *Morse Theory* (Lemma 2.2, Theorem 3.1, and the remark after Theorem 4.1 on degenerate critical points); say whether a degenerate maximum breaks "the social body is a ball".
- [ ] Is fn-8's ball the right shape for p50's use of it? Every centre with its dependents is "a ball"; say whether the clouds of p50 can be read as Forman's level subcomplexes, or whether the analogy breaks there.
- [ ] Translation: the French has "en « catastrophe »" inside the mosquito quotation (p50) but "« catastrophiquement »" in the authors' own sentence; the translation renders both as "catastrophically". Propose a note in `translation-notes` (needs that line's hold).
- [ ] The three observations on trees (p49–p50) and the four on clouds (p50) as one comparison.
- [ ] "Delays in the transmission of directives" (p49): what is claimed, and is it argued?
- [ ] What the three properties of an acentric system (p50–p51) change in that comparison.
- [ ] Locate Thom's page; record it in `sources/` with the wording checked.

## Passes

### 2026-11-28 | claude-code | pass

**Whose words are whose.** Observed in both texts: the quotation from Thom on p49 opens at "chaque individu y occupe une place déterminée" ("Each individual occupies a determinate position") and closes after the call to note 9 ("soumise à une direction monarchique⁹ »"). So the gradient, the function u, the leader at the maximum, the exclusion of other critical points and the ball are all inside the quotation, and are given to Thom. The calls to notes 6, 7 and 8 fall inside it too; their content (note 6 glosses the gradient, notes 7 and 8 say only "Il s'agit d'un théorème" and "Il s'agit aussi d'un théorème") reads as the authors' annotation of Thom, not as Thom's own notes. That is our reading; it cannot be settled until page 319 is seen. Everything after the closing mark is the authors': the sentence on closed trajectories, the passage to the discrete, the definition of a tree, the three observations on the tree, and, on p50, the "hierarchically organised human society", the shock waves, and "produced by ideology and maintained by repression". The sentence on ideology is therefore the authors' own, as the lead had it. (Observed in passing: the French note 9 prints "Stabilité struturelle"; the translation silently corrects it.)

**The argument, step by step.** Each step is marked as Thom's premise (T), the authors' inference (A), or a mathematical result (M).

1. (T) A society is a "metabolic" form: it keeps its shape by regulation, each member adjusting to those around it (p49).
2. (T) The circulation of information must be structurally stable; "the simplest way" is a gradient flow of a positive function u, authority, "vanishing at the boundary", and each member follows "the nearest individual situated on the trajectory of the gradient of u, for higher values of u". Two assumptions are packed here: that the social body is a region with a boundary on which u can be defined at all (note 9 itself names the cost: an "underlying (and therefore unobservable) continuum", the "geometrising" of social space), and that each member has *one* guide, the nearest higher one.
3. (M, note 7) u has at least one maximum. This is the extreme-value theorem: a continuous function on a compact set attains its maximum; since u > 0 inside and u = 0 on the boundary, the maximum is inside. Our identification; the article names no theorem. Its hypotheses (compactness of the body, continuity of u) are not stated in the article.
4. (T) The member at a maximum takes directives only from himself: he is the leader. Note 6 gives the dynamical reason: a critical point is an equilibrium, "stable if x is a maximum of u".
5. (T) "Since delays in the transmission of directives can have a disastrous effect on global stability", u has no critical point but the maximum. This is a premise about societies, not a deduction: nothing in the quotation shows why another critical point would cause delay. Our reading of what it excludes: a second maximum is a second member who answers to nobody; a saddle or an interior minimum is a member at rest whom the flow divides around, an equilibrium with no directive. (The thread on "delays" stays open.)
6. (M, note 8) "It follows that the social body is a ball." This is a Morse-theoretic result: a compact manifold with boundary carrying a function whose only critical point is a non-degenerate maximum, with the boundary a regular level set, is a ball (near the maximum the superlevel sets are small balls by the Morse lemma; with no critical values between, the deformation lemma carries that ball out to the whole body). Our identification, from memory of Milnor's *Morse Theory*, unchecked; recorded as a lead. If the maximum is degenerate, more is needed; unchecked.
7. (A) "If the flow is a gradient flow, with a trajectory proceeding in the direction of decreasing potentials, there can be no *closed* trajectories." True, and elementary: u changes strictly along every non-constant trajectory, so none can return to its start. (M)
8. (A) Passing to the discrete, "this property becomes characteristic of arborescent structures, since, by definition, a tree is a (connected) graph without cycles."

**The gap at step 8.** Step 7 forbids closed *directed* paths of command. A tree forbids *undirected* cycles. These are different. Forman's Theorem 3.6 ([Forman 2002](../sources/forman-2002.md), p. 16), stated there as standard, is the discrete form of step 7: a directed graph carries a function strictly decreasing along every directed path "if and only if there are no directed loops". Such a graph need not be a tree. A diamond is the smallest counter-example: one leader, two deputies who answer to him, and one member who answers to both deputies; there is a potential (3, 2, 2, 1), no directed loop, and an undirected cycle. So "no closed trajectories" yields an acyclic chain of command, not a tree, and the authors' sentence, read literally, does not get them to the tree. What does is already in Thom's quotation: the member follows *the* nearest higher individual (one guide each: this is observation I, p49, "the individual admits only one active neighbour, their hierarchical superior"), and u has a *single* critical point. With both, the graph of command is connected with one edge per member except the leader, hence n − 1 edges on n vertices and no cycle: a tree. Our reading: the tree comes from Thom's single guide and single critical point, and the authors' gloss puts the weight on the wrong property.

**The discrete version is an identity, not an analogy.** Derived here from Forman's definitions; the paper itself says nothing specifically about graphs. Take a graph as a one-dimensional simplicial complex. A discrete vector field (Definition 3.3, p. 15) pairs some vertices with an incident edge, each simplex in at most one pair. Read the pair {w < e} as "w takes its directives along e": the V-path w, e, w′ then runs from a member to the other end of its edge, its superior. Theorem 3.5 (p. 16) says such a field is the gradient of a discrete Morse function exactly when there is no closed V-path; along a V-path f decreases (Theorem 3.4, p. 15), so authority is −f and the leader is f's minimum. Now suppose the only critical simplex is one vertex, the leader. Every other vertex is paired with exactly one edge (one superior each) and every edge with exactly one vertex, so the edges number one fewer than the vertices; and by Theorem 2.5 (p. 10) the graph is homotopy equivalent to a single point, so it is connected with no cycle: a tree. Conversely, any tree rooted at a leader, each member paired with the edge to its parent, is such a field. So "a single guide each, no other critical point" is, on a graph, *exactly* "a tree with a root". The undirected cycles of the diamond show up here as critical *edges*: by Theorem 2.5, each unpaired edge adds a one-cell, a loop. Thom's exclusion of all critical points but the maximum is what forbids them; the absence of closed trajectories is only what makes the field a gradient at all.

The parallel extends to note 8. Forman's Theorem 8.1 (p. 26), a special case of Whitehead's: a combinatorial manifold with boundary "which simplicially collapses to a vertex" is "a combinatorial d-ball", and Lemma 2.6 (p. 10) says that a complex whose only critical simplex is a vertex collapses to it. So the discrete counterpart of "one critical point, so the social body is a ball" is a theorem in print. It concerns manifolds, though, and a graph of command is not one; for a graph the counterpart of the ball is the tree.

**Bearing on p51.** The acentric system's three departures (p50–p51) each break a different hypothesis of this argument: "the graph has no reason to be a tree" admits critical edges; "each line of information is bidirectional" removes the orientation that a potential needs, since a two-way line is a closed path of length two and so, by Theorem 3.6, no u can decrease along both directions; "the individuals are *all* interchangeable" removes the distinguished critical vertex. Our reading, offered for the thread on the three properties.

**Not reached.** Thom's book was not located, so none of the quoted wording is checked against page 319. Milnor's *Morse Theory* was not read. Two requests to fetch pages were refused in this session, so the smooth theorem of note 8 rests on an unchecked recollection.
