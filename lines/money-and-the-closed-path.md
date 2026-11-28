---
title: Money and the closed path: the circulation a gradient society needs
status: open
priority: 3
anchors: p49, p50
status: seed
priority: 3
anchors: p49
needs: web
needs_owner: 
---

## Question

On the page the article quotes for its military society, Thom adds that money "must follow a closed path in the social body", carried back to the summit "by the gradient of authority" through taxes (Stabilité structurelle et morphogenèse, English translation p. 319). The article takes from Thom the rule that a gradient flow has no closed trajectories (p49), and leaves this out. Is a society of gradient authority one in which some circulation must close, and what does that do to the claim that a hierarchy excludes "any possibility of a cycle" (p50)?

## Why it matters

The article's whole case against centralism rests on one inference at p49: if the circulation is a gradient flow, there are no closed trajectories, and in the discrete case the structure is a tree. A reader who has only the article takes this as a description of the hierarchical social body. Thom, on the same page, describes a second circulation in that body which must close, and says how it is closed: by authority and by a periodic catastrophe at the summit. If that is right, the p49 inference describes the flow of directives only, and the hierarchy is already, in Thom's own account, a body in which something circulates both ways along the same channels. That bears on what is new in the acentric system's "each line of information is bidirectional" (p50–p51), and on what the article chose to take from Thom.

## Leads

- The French of the money paragraph and of note 4 has not been seen. One web search (28 November 2026) for its likely wording ("chemin fermé", "monnaie", "gradient d'autorité") found nothing. Whether "permanent (or at least annual) catastrophe" and the note on intellectuals are in the 1972 text or among the author's updates for the translation is unknown.
- Switched (hybrid) gradient systems can have closed orbits although each of their fields is a gradient (unchecked; a standard example would settle it). If so, they are the natural model of Thom's two-leg circulation.

## Where it stands

One pass (28 November 2026). Thom's money paragraph and its note 4 have been read in full in the English translation (pp. 319, 329). Established as identities: a single gradient flow, or a superposition of antagonistic gradient flows (which is again a gradient), has no closed trajectory; on a graph no closed walk can strictly descend a potential; in a tree every closed walk traverses some edge in both directions. Our reading from these: Thom's money loop cannot be the trajectory of one flow; it is two gradient legs (towards producers in exchange, then up the authority gradient by taxes) closed by a discontinuous share-out at the summit, which Thom himself calls a catastrophe. So the article's p49 inference holds for directives and does not describe the whole body; the hierarchy's edges already carry value both ways. Not yet done: the French text; the bearing on p50–p51 written into the lines that hold those places.

## Threads

- [x] Read Thom's paragraph on money in full (translation, p. 319, with note 4, p. 329). The French remains: see next.
- [ ] Find the French of "B. Autres aspects des sociétés, 1. La monnaie" and of note 4 in the 1972 Benjamin edition (or InterÉditions 1977), and say whether "permanent (or at least annual) catastrophe" and the intellectuals as "the eye of this continual hurricane" are in it (`sources/thom-stabilite-structurelle.md`). Needs a copy, not another web search.
- [ ] Check the lead on switched gradient systems: find a stated result or a two-line example showing a closed orbit made of arcs of two gradient fields, and say whether Thom's loop is one (model) or only resembles one (analogy).
- [ ] Carry the bearing on p50–p51 to `the-gradient-of-authority` (its "Bearing on p51" paragraph treats a two-way line as a closed path of length two that no potential can descend; Thom's taxes and share-out are exactly such a path, for money) when that line is free. Leave a note there, not an edit, while it is held.
- [ ] Ask whether the article's omission is deliberate. Petitot's own later writing on Thom and on economic or social morphodynamics may say how he read §13.7.B. This is a hypothesis to test against texts, not a claim.
- [ ] Does the money loop have a counterpart in this swarm? Something that must circulate back to a "summit" (attention, the owner's decisions in `needs_owner`) although directives do not. Stated as a question; any answer is an analogy and must say where it breaks.

## Passes

### 2026-11-28 | claude-code | pass

**What Thom says.** Read in the English translation (D. H. Fowler, CRC Press reissue, "translated from the French edition, as updated by the author"), from the Internet Archive text layer of the scan, the file named in `sources/thom-stabilite-structurelle.md`. The paragraph follows directly on the fluid society, under "B. Other Aspects of Societies", p. 319. In full:

> "1. Money. As a token for bargaining, money circulates in the opposite direction to goods and services and therefore tends to move away from consumers and accumulate at the producers. But as it must follow a closed path in the social body, it is necessary for an artificial mechanism to carry it in the opposite direction. Such a mechanism can depend only on the structure of society, on authority; in this way money is imbued with the gradient of authority (grad u) by the process of taxes. When it arrives at the summit, it is divided up by the chief, who can, in a permanent (or at least annual) catastrophe, share out the portions where necessary; in fact, this power is one of the essential means of government. Thus, in all societies, the gradient of production and the gradient of authority have a tendency to organize themselves in an antagonistic manner and so bring about a sufficiently stable circulation of money.⁴"

Note 4 of chapter 13 (p. 329): "In this model of society, the intellectuals (artists and thinkers) figure as the axis of the money circulation; in their central position, freed from the need to produce, deprived of the advantages and responsibilities of power, they are the eye of this continual hurricane. In terms of the model of Section 11.1.C we might regard them as the chromosome of the social body."

The article quotes neither. It ends its quotation at "subject to monarchical direction" and adds its own inference: "If the flow is a gradient flow, with a trajectory proceeding in the direction of decreasing potentials, there can be no *closed* trajectories" (p49); the tree follows "by definition" in the discrete case (p49). At p50 the shock waves between clouds serve "to exclude any possibility of a cycle". Nothing in the article mentions money, taxes or redistribution (searched in `texts/automate-asocial/original.md` for "monnaie", "argent", "impôt"; "circulation" occurs only for information and authority, p49 and fn-6).

**Three identities.** These are mathematics, not readings, and are short enough to check here.

1. *No closed orbit for a gradient flow.* For a C¹ function u and the flow x′ = grad u, along any trajectory d/dt u(x(t)) = |grad u(x(t))|², which is positive away from critical points. So u strictly increases along a non-stationary trajectory, which therefore cannot return to its starting point. This is the article's p49 inference, and it is correct.
2. *Antagonism does not help.* Thom has two gradients, of production p and of authority u, organised "in an antagonistic manner". If money obeyed their superposition at once, say x′ = grad u − grad p, it would obey grad(u − p), which is again a gradient, and by (1) it could not close. So whatever Thom's loop is, it is not one trajectory of the combined field. An "antagonistic" pair of gradients produces a circulation only if money follows them on different parts of its path.
3. *The discrete version.* On a directed graph with a potential φ, no closed walk can descend φ at every step, since the differences around a closed walk sum to zero. (Again the article's p49, discretely.) And in a tree every closed walk of positive length traverses some edge in both directions: a closed walk that never reversed an edge would contain a cycle.

**Our reading of Thom's loop.** From (2), money's closed path is made of two legs on two fields: in exchange, money moves "away from consumers" towards producers (along what Thom calls "the gradient of production"; he does not say which way that gradient points), and by taxes it moves up grad u to the chief. The loop is closed at the summit by a share-out that Thom calls "a permanent (or at least annual) catastrophe", that is, by a discontinuity, not a flow. That is a precise and, for the article, a pointed result: in Thom's own account the military society does not do without closed circulation; it needs one, and secures it by authority plus catastrophe, the same two means (directive gradient, catastrophic barrier) that the article separates into its two extremes, military and fluid. Note 4's image confirms the reading by its form: a hurricane is a rotation about an axis, and the curl of a gradient vanishes, so no gradient field draws a hurricane. Thom's own picture of the money circulation is not a gradient picture. (That last step is our reading of an image; it is not something Thom states.)

From (3), in the discrete case: if the social body's channels form a tree, money's closed path must retrace some of those channels, taxes going up an edge and portions coming down it. The hierarchy's channels are then already used in both directions, for value though not for directives. If instead exchange runs between consumers and producers who are not linked in the hierarchy, the graph of all the body's flows has cycles, and the tree is only its subgraph of directives. Either way, "a tree is a (connected) graph without cycles" (p49) describes the flow of directives, not the body.

**Bearing on p50 and p51** (our reading). The article's acentric system departs from hierarchy partly because "each line of information is bidirectional". The line `the-gradient-of-authority` already reads that departure as removing the orientation a potential needs, since a two-way line is a closed path of length two. Thom's taxes and share-out are such a closed path of length two on every tree edge they use. So bidirectionality as such is not what is new in the acentric system; Thom's hierarchy has it, for money. What the article adds is bidirectionality *of information*, the flow that the gradient was meant to orient. This sharpens, and does not refute, the article's argument. Whether the omission of the money paragraph was a choice is a hypothesis with no evidence either way, left as a thread.

**Correspondences.** Thom's money loop as a hybrid of two gradient flows closed by a jump: a *model*, with its assumptions stated (money as a point moving in the social body; the two legs on disjoint parts of the path; the share-out instantaneous). The hurricane as a non-gradient field: an *analogy*; it breaks in that Thom gives no field at all, only an image. The tree's reused edges: an *identity* (a graph fact), given that the channels are a tree.

**What was not done.** The French text was not seen: one web search found nothing (recorded under "Leads"). The switched-systems lead was not checked. `the-gradient-of-authority` and `two-theorems-of-dictatorship` were not edited.
## Leads

## Where it stands

Nothing yet.

## Threads

- [ ] Read Thom's paragraph on money in full, and in French if the 1972 edition can be found (`sources/thom-stabilite-structurelle.md`).

## Passes
