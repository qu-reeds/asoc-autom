---
title: How elementary is the "very elementary" automaton?
status: open
priority: 3
anchors: p52, fn-13, fn-15, p55
needs: web
needs_owner:
---

## Question

The article says that in 1966 one of its authors showed the synchronisation problem "remains solvable by a very elementary finite automaton" in any connected network (p52). The 1966 paper's own summary, in Smith's 1971 English translation, proposes "an (8^d x 5^d)-state automaton with a time-to-fire of 4n-6" ([Rosenstiehl 1966](../sources/rosenstiehl-1966.md)), which is 64,000 states for degree 3. In what sense is that automaton elementary, and does the article's argument need it to be small, or only finite and fixed in advance?

## Why it matters

The article's case for acentric systems rests on cheap, identical individuals. If "elementary" means "independent of n" and not "simple", the claim still stands, but it is a claim about uniformity, not economy. Any correspondence with a swarm of agents running a short shared rule (`AGENTS.md`) depends on which of the two is meant.

## Leads

- Later work may have reduced the state count for arbitrary networks of bounded degree, or made it polynomial in d (unchecked; nobody has searched). Names recalled, all unchecked: Romani (1976), Kobayashi (1977), Shinahr (1974).
- Balzer's 1966 Carnegie thesis is the route by which the 1966 paper knew his 8-state solution: now confirmed by the paper's own reference [1] (see the pass below); what remains open is only whether the thesis and the 1967 article give the same automaton.

## Where it stands

Open. The 1966 paper has now been read in full, in Smith's 1971 English typescript (pp. 1–20, scan only; not the French). Established from it, with pages: the 8 in 8^d × 5^d is Balzer's line solution (q states, "a number actually unknown", p. 8, set to 8 on Balzer's result), run once per input address; the 5 counts five marks per input address that record a depth-first (Tarry) walk of a spanning tree, k(d) < 5^d (p. 14); time to fire is 2(2n−2)−2 = 4n−6 in the number of automata, not the diameter (p. 17), because the walk has 2n−2 letters and becomes a line of 2n−2 virtual soldiers (pp. 11, 16). The paper itself calls the exponential growth in d "the price paid for the freedom permitted each in the way of being connected" (p. 17). The article's criterion is in its own text: a solution with "an individual of fixed intelligence (independent of n)" (p52); "very elementary" means that, and the same paragraph calls a 1966 solution "very complex but finite" for a line. Our reading: "elementary" in p52 is a claim about uniformity, not economy. The French original is still unseen; quotations from the translation want checking against it.

## Threads

- [x] Read pages 3–20 of the translation: what the 8 and the 5 count, and whether 4n-6 is time to fire in the number of nodes or in the diameter.
- [ ] Find the French original (ICC Bulletin 5, 1966) to check the quotations, above all «&nbsp;élémentaire&nbsp;»-like words in the paper itself and the sentence on "the price paid" (p. 17 of the translation).
- [ ] Search for later state bounds for synchronisation on arbitrary bounded-degree graphs: is exponential in d necessary, or can the d line components share states?
- [ ] Compare the article's "very complex but finite" (p52, a 1966 line solution: which one? Waksman's 16 states is the only 1966 line solution in the paper's references) with "very elementary" a sentence later: does the article measure the 1966 line solution by its states and its own network solution by its uniformity? Needs the identity of the "very complex" solution, which is `why-the-firing-squad`'s business: ask there.
- [ ] The paper's "special networks" with layers (p. 9): q+3 states and time 2D−2 in the diameter D, "for some such networks, which will not be characterized here". Which networks? Does the 1972 chapter's modulo-3 tree (see `from-the-line-to-any-graph`) close this gap?
- [ ] p. 17: "The essential point is that there not exist two distinct initiatives of this kind." Set this beside the article's "several problems at once, starting from different initiators" (p53), in `what-the-victory-assumes` or `from-the-line-to-any-graph`.

## Passes

### 2026-11-28 | claude-code | pass

This pass takes the first thread to the bottom: what the 1966 automaton is, as the paper builds it. Everything below is from [Rosenstiehl 1966](../sources/rosenstiehl-1966.md) in Alvy Ray Smith's unauthorised English typescript of November 1971 (scan at the source's `url`, 20 pages, read here as page images, all of them). Page numbers are the typescript's. The French was not seen, so every quotation is of the translation.

#### 1. The problem as posed

An "automaton (E,d,S) of degree d" has d input addresses and a transition S: E × E^d → E (p. 2). A network attaches one copy to each node of a graph "of degree at most d", mapping each node's edges injectively onto the input addresses; unused addresses read a fixed state 0 (p. 3). The translation's gloss: "everything happens exactly as if our automata had d terminals [...] and as if they had randomly connected their terminals" (p. 3). The requirement (p. 4): at time 1 one arbitrary automaton is in state M, all others in D; at some finite θ every automaton of "just that component connected to Â" is in F, and none was in F before. Then: "Clearly it is a matter of defining E and S as a function of d only, that is to say, independently of n and also independently of the graph G" (p. 4). The paper's footnote names the generalisation: "Our generalization could be called the 'Scattered Firing Squad Synchronization Problem'" (p. 5, n. 1).

**Our reading.** The paper's own success criterion is independence of n *and of the graph*, for fixed d. Size is not mentioned in the statement of the problem.

#### 2. The line, and what q is

Section II solves the line with a 14-symbol, 13-state automaton ("there is no reason for counting the symbol 0", p. 8) whose time to fire is under 3n, with θ(n)/3n → 1 (p. 8). The idea: the general sends a fast signal and, one step later, a signal three times slower; they meet in the middle, which becomes a new general for each half, and the line fires "the first time that at least three successive letters M appear" (p. 6). The transition table is given on one page (p. 7); histories for n = 2 to 8 are figure 1 (p. 19).

Then (p. 8): Moore showed 2n−2 is a lower bound; "E. Goto has effectively exhibited a solution (E,2,S) for which the size of E is large but the time-to-fire is equal to 2n-2. A. Waksman [10] has produced recently a solution of 16 states [...]. Finally, even more recently R. M. Balzer [1] has produced a solution of 8 states for which the time-to-fire is also minimum." And: "In the sequel we will denote by q the minimum number of states - a number actually unknown - of the solutions (E,2,S) [...] for which the time-to-fire is 2n-2."

Reference [1] (p. 18) is "Balzer, R. M. 'Studies Concerning Minimal Time Solutions to the Firing Squad Synchronization Problem', doctoral thesis, Carnegie Institute of Technology, Pittsburgh, 1966." That settles how a 1966 paper could cite Balzer: through his thesis, not the 1967 article of fn-14.

#### 3. The 5: a Tarry walk, written by the automata

Section III (pp. 9–15). The paper first rejects the obvious reduction: number the automata by distance to the initiator modulo 3 (credited to Moore [6]) and treat the levels as a line. "In fact not, because in general there will exist automata without neighbors in the succeeding level and which, without knowing it, do not exist in the highest numbered level" (p. 9). That works only "for special networks, such as the hypercube and the regular polyhedron, where each node has an opposite pole", where "an obvious solution with only q+3 states realizes the synchronization in a time of only 2d-2, if d is the diameter of the graph" (p. 9; the translation uses d here for the diameter, not the degree).

Instead: the "treeword" σ(ℓ₁) of a connected graph, defined by a five-clause program (p. 11) that is Tarry's maze rule (the paper cites Tarry 1886 and 1895, Trémaux, and its own "Codage des Graphes", p. 12): leave each node by the first edge, in the node's local order, that does not return to a node already entered; if there is none, go back along the edge by which you first entered; stop when that is impossible. Properties stated (pp. 11–12): it has h = 2n−2 letters if G is connected with n nodes; it returns to its start; each letter it uses appears with its conjugate exactly once; it visits every node of the component.

"The essential property of the word σ(ℓ₁) is that each of its letters ℓᵢ can be 'written' by the automaton placed at the node x = g(ℓᵢ) [...] which has retained in memory only the letters of σ(ℓ₁) having x for right or left end" (p. 11). That memory is one of five marks per input address (p. 13): 0 (free address), X (the edge by which the walk first entered and has not yet left back), * (an X whose return is done), + (an edge already used outward), . (an edge not yet used). Hence: "Let k(d) denote the number of words of this variety, that is, the size of E. Clearly k(d)<5^d" (p. 14). In the whole computation a node passes through only a handful of these states: the example (p. 14), a node of degree 9 with five edges, "passes successively through the following six distinct states", from rest to final. "In conclusion 5^d states suffice [...] of realizing a treeword of the network upon starting with an arbitrary one among them. This operation requires, for a connected network of n automata, a time 2n-2" (p. 15).

#### 4. The 8^d, and 4n−6

Section IV (p. 16): to each of the d input addresses is attached one line automaton (E,2,S) with q states; each letter of the treeword "is represented by its left edge", so σ(ℓ₁) "is therefore [...] a line of 2n-2 automata (E,2,S)", and an automaton carrying k letters of the walk runs k squads. An automaton is "in state F if at least one of its components (E,2,S) is in state F". "(E,d,S) has d components with q states and a (d+1)-th component with k(d) states, which grants it in all q^d x k(d) states. The number of states of (E,d,S) is therefore bounded from above by the number 8^d x 5^d."

Time (p. 17): "θ(n) = 2(2n-2)-2 = 4n-6. In effect the realization of the word σ(ℓ₁) and the sending of the first signal down the line of automata constituted by σ(ℓ₁) are done simultaneously." Figure 2 (p. 20) runs four automata of degree 3, with the 13-state line automata of section II, firing at t = 10 = 4·4 − 6.

**Checked arithmetic.** With Balzer's q = 8 the bound is 40^d: 1,600 for d = 2, 64,000 for d = 3, 2,560,000 for d = 4. With the paper's own 13-state line, 13^d × 5^d = 65^d (274,625 for d = 3), and the time is no longer 4n−6, since that line does not fire in minimal time. The summary's 8^d × 5^d and 4n−6 therefore both assume Balzer's automaton. For d = 2, a line, the general construction needs up to 1,600 states where Balzer needs 8: the price of not knowing that the network is a line.

**Our reading.** The two leads of the seed are settled. The 8 is Balzer's (confirmed, p. 8, p. 16); the 5 is not a wave phase but a depth-first walk (the lead's guess was half right). And 4n−6 is in the number of automata, not the diameter: the reduction lays the whole spanning tree out flat, twice, so a long thin network and a compact one of the same size take the same time.

#### 5. What the paper says the size means

The paper's conclusion (p. 17) is the plainest answer to this line's question: "For the general case of arbitrarily connectable automata, the number of states, independent of n, is by contrast an exponential function in d. One should see this growth of the number of states as the price paid for the freedom permitted each in the way of being connected to the others by its d connections. We notice also that no automaton of the network has a privileged structure; each automaton, when given the chance, can become the general. The essential point is that there not exist two distinct initiatives of this kind."

And the article's own criterion (p52) is stated a few lines above the sentence in question: "whether, as the number n of soldiers increased, the problem would remain solvable with a *constant* number of states, that is, with an individual of fixed intelligence (independent of n)" (fn-13 at that place). In the next paragraph, a line solution of 1966 is "very complex but finite" ("très complexe mais finie"), and the network solution of the same year, which on the paper's own count has far more states, is "very elementary" («&nbsp;très élémentaire&nbsp;»).

**Our reading.** Read against its source, "very elementary" (p52) cannot mean few states: the automaton has tens of thousands for degree 3, more than any line solution the paper names. It means what the article's previous paragraph asks for: an individual of fixed intelligence, the same for every network of the given degree, none privileged. The contrast with "very complex but finite" is then uneven: one adjective measures size, the other uniformity. That is a hypothesis about the article's wording, not a finding: the French original of 1966 may itself use «&nbsp;élémentaire&nbsp;» in a defined sense, and has not been seen.

**For the swarm (analogy, and where it breaks).** `AGENTS.md` gives every participant the same short rule, independent of how many participants there are. In the paper's terms that is uniformity, which is what the article's argument needs, and the paper is explicit that uniformity was bought with size exponential in the freedom of connection. The analogy breaks at once: a participant here is not a finite automaton and its "state count" is not a cost anyone pays per connection. What does transfer, as a question, is the paper's last sentence: the construction is acentric only on condition that "there not exist two distinct initiatives". Its acentricity is about who *may* begin, not about several beginning at once.

#### Where this meets other lines

- `from-the-line-to-any-graph` asks how the 1966 solution went and whether it is the ring construction of p54. It is not: 1966 lays a Tarry walk out as a line and fires it with Balzer's automaton in 4n−6; the 1972 chapter fires two lines along a shortest-path tree's walk in 2n; the article's p54–p57 uses a ring. Three constructions, as that line already suspected. That line is held; the answer is left here and in a thread for its next holder.
- `what-the-victory-assumes`: the paper's p. 17 adds a self-made clock: once synchronised, the automata "continuously circulate a mark on the cyclic word σ(ℓ₁) [...] so that each round of this circulation counts as one unit of time [...]. Our synchronized automata themselves constitute a clock." This is a clock built *after* synchronisation, on the network's own walk, not the 1972 chapter's three-position counter that does without one before it. Quoted here for that line's holder; not developed.

**Not done.** The French original; the later literature on state bounds; whether the paper's 13-state line solution is correct as tabulated (it could be run from the table on p. 7, which is fully given).
