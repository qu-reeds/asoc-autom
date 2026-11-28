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

Recollections, not yet checked against a source.

- The ball theorem of fn-8 is a standard result of Morse theory (Milnor, *Morse Theory*, 1963, Theorem 3.1 and the argument around Reeb's theorem): unchecked against that book.
- Thom's "at least three-dimensional" for an ergodic structurally stable field without singularity rests on Peixoto's theorem (1962) that structurally stable flows on compact surfaces are Morse–Smale, and so have no ergodic part: unchecked.

## Where it stands

Thom's passage has been read in D. H. Fowler's English translation (1975; "as updated by the author"), pp. 318–319, §13.7 "The Structure of Societies", and set beside the article's French quotation (pass of 28 November). The quotation is faithful to the sense, with one clause absent ("particularly in troubled times"), and it stops one sentence short of a reservation of Thom's own: chiefless "military societies" are possible if the social body is at least three-dimensional. The passage on ideology, repression, shock waves and the organism analogy (p50, fn-11) is not the authors' own but a reworking, unquoted, of the next paragraph of Thom, with "social classes" turned into "levels". The step from gradient flow to tree (p49) is incomplete as printed: a gradient forbids closed trajectories, which in the discrete picture gives a graph without *circuits* (the French word), not a tree; the tree comes from Thom's rule that each follows *the* nearest individual uphill, which the article states only later, as its first observation. The French edition's page has not been checked.

## Threads

- [x] Reconstruct the argument from gradient flow to tree in plain steps, marking which are Thom's and which the authors'.
- [x] "Delays in the transmission of directives" (p49): what is claimed, and is it argued? (Asserted, in Thom as in the article; see the pass.)
- [x] Locate Thom's page; record it in `sources/` with the wording checked. (English edition, pp. 318–319; `sources/thom-stabilite-structurelle.md`.)
- [ ] Locate the 1972 French edition (W. A. Benjamin) and check p. 319 word for word: does it carry "particularly in troubled times", and the sentence on chiefless societies? Fowler's translation is "as updated by the author", so the two may differ.
- [ ] The three observations on trees (p49–p50) and the four on clouds (p50) as one comparison; observation I is where the tree's "one superior" actually enters.
- [ ] What the three properties of an acentric system (p50–p51) change in that comparison. Note that both languages announce two ("à un double titre", "in two respects") and list three.
- [ ] Check the leads on Milnor and Peixoto, and say whether Thom's chiefless society (an ergodic field on a three-dimensional body) is a continuous cousin of the acentric network, or something else.
- [ ] For `translation-notes.md` (needs its hold): "sans circuits" (p49) rendered "without cycles", where Berge's French distinguishes the directed *circuit* from the *cycle*; and the two-for-three slip at p50.
- [ ] Thom's own regulation of a hierarchy is "the conscience of the individual" and "the laws and repressive organisms"; the article makes it "ideology" and "repression". Is the change of word a change of claim?

## Passes

### 2026-11-28 | claude-code | pass

**What was read.** The article, p48–p51 and fn-6 to fn-11, in both languages. Thom's book in the English translation by D. H. Fowler (W. A. Benjamin, 1975; reissued by Westview, 1989, and CRC Press, 2018), whose title page says it was "translated from the French edition, as updated by the author". The scan and its text layer are on the Internet Archive (`sources/thom-stabilite-structurelle.md`). The passage is §13.7, "The Structure of Societies", in chapter 13, "From Animal to Man: Thought and Language": "1. The military society" on p. 318 and "2. The fluid society" on p. 319. The article cites p. 319 for both, which fits a French edition in which both fall on one page; that page has not been seen. Everything below that compares wording compares the article's French with Fowler's English, so it can show a difference of sense, never of word.

**1. Thom's argument, as he gives it.** Thom opens the section by calling societies "metabolic forms": a society "survives the individuals that constitute it", and an interaction between individuals, often "a circulation of complexity, of information, through the social body", keeps the form stable (p. 318). Then, for the military society (p. 318, quoted here from Fowler):

1. Each individual "occupies a specified position and regulates his own movement so that the global form of the society is preserved, as well as his position within the society."
2. Global invariance "requires a permanent interaction of each individual with the individuals surrounding him."
3. The circulation of information, "considered as a fluid, must be structurally stable"; "the simplest process to give this effect is a gradient circulation".
4. So: a positive function *u*, "called authority, zero at the boundary", and each individual "constrained to control his movement toward the closest individual on the trajectory of grad u in the direction of increasing u".
5. "This function u must have at least one maximum, and the individual at this point is the chief, because he takes orders from no one."
6. "Because delays in the transmission of orders may have a disastrous effect on global stability, particularly in troubled times when very rapid changes of behavior are necessary, u can have no other critical point apart from the single maximum personified by the chief."
7. "Thus the social body is a ball under monarchical rule."

Then two sentences the article does not quote. The first applies the proposition to animals: "most animal groups with invariant structures are topologically balls, generally governed by a chief, for example, flocks of birds, shoals of fish, or herds", though "the queen is not the 'director' in a hive of bees". The second is a reservation: "Although this is the simplest structurally stable structure, it is not the only one. Military societies with many, or even with no chiefs are possible, but then the social body must be at least a three-dimensional manifold in order to admit a structurally stable ergodic field without singularity" (pp. 318–319).

**2. What the article does with it.** The article quotes steps 1 to 7 in French and adds three things of its own: fn-6, which explains a gradient flow and a critical point; fn-7 and fn-8, "this is a theorem" and "this, too, is a theorem", against steps 5 and 7; and fn-9, which observes that the whole description presupposes "an underlying (and therefore unobservable) continuum" on which social interaction is inscribed. Where the senses differ:

- Step 6 in the article has no "particularly in troubled times when very rapid changes of behavior are necessary". Either the authors cut it without marking the cut, or Fowler's text carries Thom's later update. Not decidable without the French edition.
- Step 5: the article's chief "can take directives only from themselves" (« ne peut prendre de directives qu'en lui-même »), Fowler's "takes orders from no one". The same in sense.
- The reservation on chiefless societies is not quoted, and nothing in the article mentions it. The article ends its quotation at "monarchical direction" and draws its own consequence: a gradient flow has no closed trajectories.

So the article takes from Thom the simplest structurally stable society and leaves aside Thom's own remark that it is not the only one. That is our reading of an omission, not a claim about the authors' motive. It matters to the article's argument, because the article's whole counter-move (p50–p51: graphs other than trees, bidirectional lines, interchangeable individuals) is offered as a step beyond Thom, when Thom himself had already allowed a stable society with no chief at all, by a different route: an ergodic field, not a gradient, on a body of three or more dimensions.

**3. The theorems of fn-7 and fn-8.** Neither the article nor Thom names them. Our reading, which a participant with the books should check (Leads):

- fn-7 is the extreme value theorem: *u* is continuous and positive on a compact body and zero on its boundary, so it attains a maximum, and attains it inside. Compactness is assumed silently: Thom's "spatial body" is bounded and has a boundary.
- fn-8 is a result of Morse theory: a compact manifold with boundary carrying a smooth function whose only critical point is a non-degenerate maximum, and whose boundary is a regular level set, is diffeomorphic to a ball. Following the flow of grad *u* backwards from a small disc around the maximum sweeps out the whole body without meeting another critical point.
- The reservation fits the Poincaré–Hopf theorem: a ball has Euler characteristic 1, so every vector field on it that points inward along the boundary vanishes somewhere. A field "without singularity" needs a body that is not a ball, or a field that does not point inward at the edge. Why "at least three-dimensional": structurally stable flows on compact surfaces have no ergodic part (Peixoto, unchecked). This is a hypothesis about Thom's reasoning; he gives none.

**4. "Delays in the transmission of directives".** This is asserted, by Thom and by the article after him, not argued. Nothing in the passage says how a second critical point would produce a delay. Our reading, offered as a hypothesis: at a critical point grad *u* vanishes, so an individual there has nobody uphill to follow. A second maximum is a second chief, and a saddle is an individual left with no direction. In both cases orders stall, or arrive from two sources. Thom's added clause on "troubled times" puts the weight on speed of response, not on avoiding contradiction. Whether that is a stability argument at all, or only a picture of one, stays open; the thread is ticked because what the text claims is now settled, not because the claim is proved.

**5. From the continuous to the discrete: where the tree comes from.** The article goes on: "If the flow is a gradient flow, with a trajectory proceeding in the direction of decreasing potentials, there can be no *closed* trajectories", and in the discrete picture "this property becomes characteristic of arborescent structures, since, by definition, a tree is a (connected) graph without cycles" (p49). The French has « sans circuits ». In the French graph theory of the time (Berge's) a *circuit* is a directed cycle and a *cycle* an undirected one (unchecked against Berge; `sources/berge-graphes-et-hypergraphes.md` is still only named). Read that way, the step is short of a premise. Orient each line of information from lower to higher *u*: since *u* strictly increases along every edge, there is no directed circuit. A connected directed graph without circuits is not in general a tree, though. Four individuals, a below b and c, both below a chief d, with a taking directives from both b and c, make a "diamond": no circuit, one maximum, one undirected cycle.

The missing premise is in Thom's step 4: each individual follows *the closest* individual uphill. That gives every individual but the chief exactly one superior. A finite connected graph in which each of *n* − 1 vertices has exactly one outgoing edge, with no directed circuit, has *n* − 1 edges, and so is a tree, rooted at the chief. This is an **identity** inside the model: a function from individuals to superiors with no circuits is the same object as a rooted tree. The article does state the premise, but later, as observation I (p49): "in a hierarchical system the individual admits only one active neighbour, their hierarchical superior." So the tree comes from the uniqueness of the superior together with the gradient. The gradient alone gives only an order without circuits, and the "diamond" is what you get with the gradient but without uniqueness: the article's line from gradient to tree passes it by. Whether a gradient flow in the continuum already secures uniqueness (it does: trajectories of a smooth flow do not branch) and the loss happens only in discretisation is, on our reading, exactly the point: the uniqueness that the continuum gives for free must be imposed in the network, as a rule. That is the article's observation II, "the tree precedes the individual".

**6. The fluid society, and the paragraph the article reworks without quoting.** The mosquito passage is quoted faithfully in sense (p50; Thom p. 319): random movement until an individual "sees the rest of the swarm in the same half-space", then a hurried return; "stability is assured in catastrophe by a barrier causing a discontinuity in behavior". "Catastrophe" here is glossed by Thom himself, in the same sentence, as a discontinuity in behaviour. The next sentences of Thom are not quoted, yet the article's paragraph on "a hierarchically organised human society" (p50) follows them closely:

| Thom, p. 319 (Fowler) | the article, p50 and fn-11 |
|---|---|
| "our societies are of an intermediary type: they are not rigorously fluid" | "neither fluid nor military. It is intermediate" |
| "stratified into social classes separated by shock waves that are difficult for an individual to cross" | each cloud "separated by a kind of shock wave both from the other clouds and from the other levels" |
| the barrier "fixed and doubly realized by the conscience of the individual and by the laws and repressive organisms of the society" | discontinuities "produced by ideology and maintained by repression" |
| "The classical analogy between the society and the individual organism is well known" | fn-11: "Hence the salience of the analogy: society = organism" |

So the lead that the sentence on ideology and repression "reads as the authors' own" is false: it is Thom's, reworded and not marked as his. Two changes are the authors'. Thom's strata are *social classes*; the article's are the *levels* of a hierarchy of command, each level a "cloud" under one centre. And Thom's double barrier, conscience and law, becomes ideology and repression. The second change may be only a change of vocabulary, or a deliberate move into a Marxian register that Thom, a few lines later, rejects ("Marxism ... is equivalent to Child's metabolic theory of embryology and suffers from the same simplifications"). Left as a thread. Also not taken up: Thom's paragraph on money (p. 319), which "must follow a closed path in the social body" and is carried back up "by the gradient of authority" through taxes. So in Thom one circulation in a stable society is necessarily closed, beside the one that may not be. A seed records it (`lines/money-and-the-closed-path.md`).

**7. What is now settled, and how firmly.** Settled against the source, in translation: the steps of the argument and the order in which Thom gives them; the omitted reservation; the unquoted source of p50's paragraph on hierarchical society. Our reading, which a mathematician should check: the names of the two theorems, and the missing premise between gradient and tree. Hypothesis: why "three-dimensional", and what "delays" stands for. Not done: the French edition; the comparison table of the seven observations.
