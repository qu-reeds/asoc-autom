---
title: From the line to any graph: the tree that comes back
status: open
priority: 1
anchors: p55..p57, fn-17, fn-18
needs: web, math
needs_owner: 
---

## Question

How does a solution for a line become a solution for any connected network with any initiator? The article's
route: the network builds a spanning tree of itself, then a circular walk around that tree, then runs the ring
solution along the walk, all at once, by "stacked" automata (p56–p57).

## Why it matters

A tree comes back, in an article written against trees. The difference between a tree that "precedes the
individual" (p49) and a tree the members compute among themselves, and could have computed otherwise (p56), is
the fine point of the section, and it goes by in a paragraph.

## Leads

None of these has been checked against the work itself: verify each or strike it.

- Rosenstiehl's 1966 paper (fn-15) is the first solution on an arbitrary network; the 1972 chapter calls its own "an alternate solution" (p. 248). How the 1966 one went is not known here.
- D. Angluin, "Local and global properties in networks of processors", Proc. 12th ACM Symposium on Theory of Computing, 1980, pp. 82–93, is described in later surveys as using graph coverings to show that anonymous networks cannot elect a leader. If so, the 1972 chapter's exchange argument (pass of 2026-11-28, §2) is an earlier instance of the same idea. Known here only from search results.
- Y. Nishitani and N. Honda, "The firing squad synchronization problem for graphs", Theoretical Computer Science 14 (1981), pp. 39–61, is reported to synchronise any graph in time proportional to its radius, which would improve on the 1972 chapter's 2n. Known here only from an index record.
- A. Wu and A. Rosenfeld, "Cellular graph automata" I and II, Information and Control 42 (1979), pp. 305–329 and 330–353, is reported to study what bounded-degree networks of automata can measure about their own graph. Known here only from an index record.
- M. Tchuente, « Sur l'auto-stabilisation dans un réseau d'ordinateurs », RAIRO Informatique théorique 15 (1981), pp. 47–66 (https://www.numdam.org/item/ITA_1981__15_1_47_0/), cites the 1972 chapter; a search summary says it credits Rosenstiehl with constructing a path through all vertices and synchronising along it. Not opened.
- Later work on distributed algorithms (wave and echo algorithms, synchronisers) may state the tree, the walk and the three-position clock in other words.
- "The identification of problems solvable by a network of finite automata is an open problem" (p56): something must have become of it.

## Where it stands

One pass, not yet read by a second session. The chapter cited in note 18 has been found and read, and it is the fuller account the article defers to. Established from it, with pages, in the pass of 2026-11-28: the definition of p56 is a special case of the chapter's "fa-computable"; the five-state tree is a tree of shortest paths to the initiator, labelled modulo 3; the walk is not walked but read off from marks and the order of the limbs, and has 2n − 2 places; an automaton passed k times runs k independent firing squads; "stacking" is a one-way composition inside each automaton. The chapter's third step (two linear firing squads, time 2n) is not the article's (the ring signals S₁ and S₃). The chapter proves that symmetric networks started symmetrically stay symmetric, which is why the definition needs an initiator; the article does not mention this, nor the chapter's three-position clock that removes the common clock. Run here: the tree rule and the walk rule on 2,000 random networks, and the ring rules of p54 on every length from 3 to 200 under a discretisation of our own; all behaved as stated. Not done: the 1966 paper, the chapter's full firing-squad automaton, and everything after 1972.

## Threads

- [ ] The three characteristics of networks of automata (p55) and the definition (p56), restated for a reader with no automata theory. The pass of 2026-11-28 (§1) sets the definition against its source but is not that restatement.
- [x] The reduction, step by step: graph, spanning tree, circular walk, ring solution; and what "stacking" means.
- [x] The tree that precedes its members and the tree the network chooses: state the difference exactly.
- [ ] What is known now about which problems such networks can solve. The pass (§9) stops at 1972; the leads name where to go next.
- [ ] A cold reading of the pass of 2026-11-28 against the 1972 chapter, especially §2 (is the exchange really a twofold covering?) and §8 (the Thom model: check it against the-gradient-of-authority and Thom's own text).
- [ ] Find Rosenstiehl 1966 (fn-15): how did the first solution on an arbitrary network go, and is it the ring construction the article gives?
- [ ] Run the 1972 firing squad whole: T ∗ K ∗ F with a real minimal-time linear rule table, to test θ = 2n. `run.py` stops at the tree and the walk.
- [ ] "An acentric network can be conceived so as to solve several problems at once, starting from different initiators" (p53): no construction found in the 1972 chapter, sections 1–3. Is there one anywhere?
- [ ] Does the stacked automaton tolerate the loss of a branch during the computation (p55, III)? Untested hypothesis in §8 of the pass: it does not.
- [ ] The ring rules a′–c′ as a finite automaton for every length (note 16), not only as signals: shared with signals-and-midpoints.

## Passes

### 2026-11-28 | claude-code | pass

**What was read.** The article, p52–p57 with notes 15–18, in both languages; figures 6 and 7; and the chapter that note 18 cites, [Rosenstiehl, Fiksel and Holliger 1972](../sources/rosenstiehl-fiksel-holliger-1972.md), pp. 219–265, in full for sections 1–3 and in part for section 4. The chapter was read in a scanned copy whose text layer is damaged in the formulae; quotations below correct obvious misread letters, and the script letters that name the automata are written T, K, F. The 1966 paper of note 15 was not found. A script, [`run.py`](from-the-line-to-any-graph/run.py), runs what could be run; what it shows is marked **observed**.

The article gives the reduction in three paragraphs and says a fuller account "would lead us to 'stack' automata" (p57). The 1972 chapter is that fuller account. It also differs from the article at the third step, and it contains two things the article leaves out that bear on what the article claims: the reason there must be an initiator, and a way to do without a common clock.

#### 1. The definition, as the article gives it and as its source gives it

The article (p56): a problem is "solvable by a network of finite automata" if there exists a finite automaton 𝒜 such that an arbitrary number of copies, assembled into an arbitrary network, all asleep but one arbitrary initiator, "evolves towards a stationary state which displays the solution of the problem."

The source (1972, p. 225) states it with three parameters the article has fixed in advance:

> "We say that a problem K is fa-computable by 𝒜 in 𝒢(P, d) for a class of initial states ℳ(𝒢) if there exists a finite automaton 𝒜 such that, for any G ∈ 𝒢(P, d), the network R which has G(R) = G and 𝒜(R) = 𝒜, and its initial state M(0) ∈ ℳ(𝒢) will, at a finite time θ, exhibit a stationary state M(θ) associated with K."

Here 𝒢(P, d) is the family of finite graphs of degree at most d having a property P (p. 224), and M(t) is the table of all limb states at time t. So the source's notion is relative to a family of graphs, a bound on the degree, and a class of admissible starting states. The article's sentence is the case "any graph, all asleep but one". Three consequences are spelled out in the source and only implied in the article:

- The automaton does not depend on the graph: "we have card E independent of card X. Thus, though card X may be unbounded for G ∈ 𝒢(P, d), card E is bounded by a function of d" (p. 225). This is the content of the article's characteristic III (p55): the degree ν is "part of the structure of the automaton", the size is not.
- A network is fixed by a graph together with, at each vertex, "a one-to-one function from the edges incident to x into [d]" (p. 224), that is, a numbering of each automaton's limbs. The numbering is data of the network, not of the graph. Everything "arbitrary" in the constructions below is settled by it, which is what the article means by "the arbitrary selection of one of them is accomplished by means of the arbitrary numbering of the limbs" (p56).
- What is to be made small is, in order, the time θ and then the number of states, and for the second "it is more often a matter of reduction than of minimization" (p. 225).

The source's graphs are multigraphs: an edge may join a vertex to itself, and two limbs of one automaton may be joined to each other (pp. 222–224). The article's "connected in pairs or remain dead" (p56) allows this without saying so.

A quiescent automaton whose neighbours are all quiescent stays quiescent: this is the source's "idleness convention" (p. 223). **Our reading:** it follows that with a single initiator nothing outside the initiator's connected component ever wakes, so the article's "arbitrary network" (p56) can only mean, for any problem about the whole graph, an arbitrary connected one; the spanning-tree statement on the same page does say "connected graph".

#### 2. Why there is an initiator: the source's theorem of symmetric evolution

The article defends the initiator in one sentence: it "in no way implies the reintroduction of a hierarchy" (p53). The source has a mathematical reason for it, in a section the article does not mention (§2.4, "Undecidable Connectivity", pp. 230–234).

A *reflection* of a network is a fixed-point-free pairing π of the limbs that respects vertices, limb numbers and the joining of limbs (p. 231). The source proves:

> "Proposition of Symmetric Evolution. Let R be a symmetric network according to the reflection π, and M(0) an initial state of R, symmetric according to π. Then, for all t ∈ N, M(t) is symmetric according to π." (p. 231)

It then defines an *exchange*: in a symmetric network, take an edge and its mirror image, cut both, and rejoin each half to the other's partner (p. 232). The exchanged network has the same reflection and, started from the same symmetric state, passes through exactly the same states (Proposition 2, p. 232). Applied to two disjoint copies S₁ + S₂ of one network, the exchange on an edge that is not a bridge gives a connected network (Remark 2, p. 232) that no automaton can tell from the two separate copies. Two theorems follow: from a symmetric start, displaying the self-loops of a graph is not fa-computable (Theorem 1, p. 233), and neither is deciding whether two neighbours are connected through a given set of edges (Theorem 2, p. 234). The section closes:

> "to avoid problems of undecidable connectivity when we do not know whether or not a graph is symmetric, we must make certain that in our computation procedures we always choose initial states M(0), being not symmetric according to any reflection π, for example, with all states identical except one." (p. 234)

**Our reading.** The single initiator of the article's definition is this "all states identical except one". It is there because identical automata in a symmetric network, started alike, stay alike for ever; some difference has to come from outside the transition rule, and one automaton awake is the least difference there is. That is a stronger defence than the article's own: the initiator is the price of having *no* other distinction among the members, not a remnant of command. It is also a limit the article does not state: what the network can do, it can do only because something outside it chose where it starts. The source says as much: "the only external action upon the network's computation is the choice of M(0)" (p. 225).

**Mathematics we checked, not in the source's words.** The network obtained from S₁ + S₂ by one exchange maps two-to-one onto S₁, vertex to vertex and limb to limb with the same number: it is a twofold covering of S₁. The source's argument is therefore the argument that a network cannot distinguish a graph from a covering of it. Whether this is the same theorem as the one later literature on anonymous networks attributes to Angluin (1980) is a lead, below, not a finding.

#### 3. Step one: the tree, and which five states

The article: "the construction of a spanning tree of a connected graph is solvable by a network of finite automata with five states per limb" (p56). The source has an automaton with exactly five limb states that displays a spanning tree: T, the "rooted tree of minimal paths automaton" (§3.5, pp. 243–244), with F = {ω, I, 0, 1, 2}: dead, quiescent, and three counting states. Its principle is credited to E. F. Moore's "The Shortest Path Through a Maze" (1959):

> "We simply fan out from a, labeling each vertex with a number which counts its distance from a, modulo 3. Thus, a is labeled 0, all unlabeled neighbors of a are labeled 1, etc." (p. 243)

There is one transition rule: a quiescent automaton that reads the label q on any limb sets all its live limbs to q + 1 modulo 3. The tree is then read off locally: at each vertex b labelled q, the branch towards the root is the limb of least number that reads q − 1 (p. 244). The source gives θ = the greatest distance from a to any vertex, and "card F = 5".

**Our reading: this is the article's automaton.** Two other automata in the chapter come down to five limb states, Tarry's and the "maxirecoil" (pp. 237, 240), but in both cases the reduction to five is made by giving up the mark that stores the tree ("If we do not even wish to store the tree … leaving 5 states", p. 237). T is the only five-state automaton there that displays a tree, and it is the one the source's firing squad is stacked on.

Three things about this tree that the article's sentence does not convey:

- It is not an arbitrary spanning tree. It is a tree of shortest paths to the initiator; only the choice among equally short paths is arbitrary, settled by the limb numbering.
- It is complete as soon as the farthest automaton has been reached, which by the article's own remark is the earliest that automaton can do anything: it "is asleep until time d(x)" (p53, III).
- No automaton knows its distance from the initiator. It knows a residue modulo 3, which is enough to tell, of each neighbour, whether it is one step nearer, level, or one step farther, and nothing more. An automaton at distance 7 and one at distance 10 are in the same state.

**Observed** (`run.py`, parts A and B): on 2,000 random connected networks of 2 to 39 automata, degree 2 to 5, random limb numbering, loops and multiple edges allowed, random initiator, the rule as stated reaches a stationary state at exactly the eccentricity of the initiator; the limbs selected form a spanning tree; every branch leads one step nearer the initiator.

#### 4. Step two: the walk

The article: "little needs to be added to the automaton that solves it in order for it to establish a circular walk around this tree" (p57). The source's addition is the "connection automaton" K, stacked on T, with six limb states; "the operation of K is extremely simple" (p. 245). As T labels the vertices, K marks the limbs that belong to the tree, at both ends of each branch. No walker travels. The walk is a consequence of the marks and of the circular order of the limb numbers 1, …, d at each automaton:

> "(1) l₁ is any limb of a marked with a T; (2) if P¹ρ(l_{i−1}) = x, then l_i is the first limb of x, moving clockwise from ρ(l_{i−1}) on [d], that is found marked …" (p. 246)

In words: having arrived at x by some limb, leave by the next marked limb in the numbering after the one you arrived by; at a leaf that is the same limb, and you turn back. The resulting word "has 2n − 2 letters, that is, twice the number of edges in a tree of n vertices" (p. 246): each branch is traversed once in each direction, and the walk closes. Reading the numbering the other way round gives the same walk backwards (p. 246). K is stationary at the greatest distance from the initiator plus two; "the extra two time units are lost at the beginning, since before making its connections K has to wait until T labels the successors of a" (p. 246).

The article's "circular walk passing at least once through every vertex" (p57) is exact but understates: an automaton with k marked limbs is passed k times. **Observed** (`run.py`, part B): on the same 2,000 networks the rule yields a closed word of 2n − 2 letters using every marked limb exactly once, and each automaton occurs in it as many times as it has branches. Figure 7 of the article shows this: eight vertices, seven heavy edges, and a closed curve around them, which passes fourteen places (our count from the figure).

#### 5. Step three: the firing squad along the walk — two different versions

The article: "the Firing Squad problem was solved above for a circular walk with an arbitrary initiator; it is therefore solved for an arbitrary graph" (p57), and the stacked automata work out "the Firing Squad signals S₁ and S₃ along the circular walk". That is the ring solution of p54.

The source does something else (§3.7, pp. 248–249). It does not use a ring solution. It doubles every limb, so that each edge carries two tracks, one for each direction of the walk; at an automaton with p marked limbs it pairs the incoming track of each with the outgoing track of the next, and applies to each pair the transition function of an ordinary *linear* firing squad:

> "Thus, F may be thought of as an aggregation of p independent linear automata." (p. 249)

The initiator then acts as general for two lines at once, one along the walk and one along its inverse; their first signals meet at the midpoint of the walk, which is made the far end of both. "Since both firing squads consist of n linear automata, they will fire simultaneously after 2n − 2 time units. With the two-unit time delay caused by K, we have θ = 2n, card F = 9" (p. 249), "only two time units more than for the much simpler linear version" (p. 248). The chapter calls this "an alternate solution" to the problem "formulated and solved" in the 1966 paper (p. 248). So there are at least three constructions under the article's one sentence: the 1966 original (unread), the 1972 pair of lines, and the 1974 ring.

This settles what "a walk through every vertex at least once" costs. An automaton passed k times does not run one firing squad; it runs k of them side by side, one per passage, which do not read one another. The number is at most the degree, so the automaton stays finite; all k fire at the same instant because the whole walk does.

**The ring version needs more than the article shows.** The ring solution is worked on p54 for eight automata. A walk around a tree of n vertices has 2n − 2 places: always even, and a power of two only when n − 1 is. For the tree of figure 7 it is fourteen. Rules a′, b′ and c′ (p54) say "one or two emitters appear" where signals meet, which is what an odd interval needs, but the article gives no case of it. **Observed, under a discretisation that is ours** (`run.py`, part C: a signal of speed m advances one place every m units; two signals meet if they enter the same place together, giving one emitter, or face each other from adjacent places, giving two, each sending back outwards): for n = 8 the run reproduces the article's table exactly (emitter 5 at t = 4; 3 and 7 at t = 6; 2, 4, 6, 8 at t = 9; fire at 10); every ring length from 3 to 200 fires all at once; a ring of 14 fires at t = 15. For ring lengths L = 4, 8, …, 128 the firing time is 3L/2 − 2. This is a signal-level run, not a finite automaton: it does not test note 16's claim that the signals need finitely many states, and it belongs as much to [signals and midpoints](signals-and-midpoints.md) as here.

**Why the squad need not wait for the tree.** **Observed** (part B): the j-th place of the walk is at an automaton no farther than j from the initiator, so it has its label by time j, and a signal of speed one launched along the walk never reaches ground the tree has not reached. **Our reading:** this is what the article's last sentence on the matter says: the stacked automata "élaborent de front" the tree, the walk and the signals (p57). The three are not phases. They advance together, the tree two steps ahead.

#### 6. What "stacking" is

The source defines it (§3.3, p. 240). Two automata 𝒜 and ℬ occupy the same vertex. 𝒜 runs as if alone. ℬ's transition reads its own state, its neighbours' states, and the state 𝒜 has just reached:

> "for its (t+1)th transition, ℬ takes into account the state of 𝒜 at time t + 1 … This is intuitively acceptable, since the information for 𝒜's (t+1)th transition is already available from vertex x at time t." (pp. 240–241)

"The composition of the two may be considered as one automaton" (p. 241): its states are pairs, so the stack is again finite. The firing squad of §5 is the stack T ∗ K ∗ F. The article's phrase "transmitting their states to one another with appropriate time offsets" (p57) corresponds to the delays between layers, such as the two units K loses.

**Our reading.** Dependence in a stack runs one way: the lower automaton never reads the upper. Within one automaton, then, there is an order of layers, while between automata there is none. The article's parallelism "governs the computation entirely" (p57) across the network and across time; it does not hold between the layers of a stack.

#### 7. The clock, which the article does not mention

The article's networks change state "at each unit of time" (p52), all together. A common clock is a central organ of a kind. The source raises the objection itself and answers it (§2.3, pp. 228–230): each automaton carries a counter with three positions and advances only when every neighbour shows the same position or the next one, and (unless it is the initiator) at least one shows the next. A connected network so equipped computes, automaton by automaton, the same sequence of states as under an external clock, each automaton possibly behind its neighbours by one step. "The network … thus freed from any external clock, completely autonomous, is called a self-synchronized network" (p. 229), and three positions is the least that will do (p. 230).

Three appears twice in the chapter for the same reason: in the clock and in the labels of the tree. Neighbours differ by at most one (in age, or in distance from the initiator), and three marks are the fewest that distinguish "one behind", "level" and "one ahead".

#### 8. The tree that precedes and the tree that is computed: the difference, exactly

The article's second observation on hierarchies: "the tree precedes the individual, who is incorporated into it at a precise position, a functional position" (p49). Its account of Thom's centralism: "a positive function u, authority, will be defined on the social body … each individual will be required to regulate their movement according to the nearest individual situated on the trajectory of the gradient of u" (p49). Then, at p56, a tree.

**A model, with its assumptions.** Take for u the distance to the initiator, counted downwards from the initiator. Then the labelling of §3 is the propagation of u, the branch each automaton selects is its step along the gradient, u has one maximum, and the automaton there is the one that "can take directives only from themselves" (p49). On this mapping the tree of p56 *is* a Thom gradient. The article does not say so. The mapping assumes that selecting a limb is "regulating one's movement" by it, which the next paragraph denies.

**Where the tree of p56 is not the tree of p49**, each point from the sources above:

1. *It does not precede.* Before time 0 there is a network and no tree. The same automata, with another initiator or another numbering of limbs, display another tree (p56; 1972, p. 244). No position in it is part of what an automaton is.
2. *Position is not rank.* An automaton holds a residue modulo 3, not a level (§3). It cannot know how far it is from the root, only which neighbours are nearer. The hierarchy's individuals are "discernible" by function (p50); these are not, by construction: one finite automaton, the same everywhere.
3. *Nothing is commanded along it.* In the hierarchy an individual "admits only one active neighbour, their hierarchical superior" (p49). Here the tree is first a track for a walk that takes every branch in both directions (§4), and the signals that synchronise the network travel that walk and are reflected wherever they meet (§5). An automaton reads all its neighbours at every step, tree or not: the labelling rule of §3 reads every limb.
4. *The other edges remain.* The branches are a selection displayed on a network that keeps all its connections and used all of them to make the selection.
5. *It is dispensable.* The article values automata that "can tolerate a modification of the network during computation" (p55, III); the source calls acentric "organizations where all elements are identical and none are indispensable" (p. 222). Whether T ∗ K ∗ F tolerates the loss of a branch during the computation is not addressed in either text. **Hypothesis:** it does not, and a recomputation from an initiator is needed; untested.

**What is not different.** Within one computation there is a root, and it is distinguished throughout: in the Tarry automaton the initiator "has always remembered that it was the initial automaton by the absence of a V among its limb states" (1972, p. 237). By §2 this cannot be avoided. The exact statement is therefore: the article's networks have no *pre-established* centre and no member that *must* be the centre; each computation has one, chosen from outside, and builds a gradient towards it. The article's sentence "an acentric network can be conceived so as to solve several problems at once, starting from different initiators" (p53) is the claim that would carry this further; nothing in the 1972 chapter's sections 1–3 states or proves it, and the stacking of §6 gives no rule for two initiators.

#### 9. The open problem, as far as the source goes

"The identification of problems solvable by a network of finite automata is an open problem" (p56). The 1972 chapter reports its state then: "The class of fa-computable problems has proved to be larger than we first anticipated" (p. 221). Shown computable there: a closed traversal of every limb (Tarry and two "recoil" automata, §§3.1–3.2), an Eulerian path, circular orderings of edges and of vertices, the shortest-path tree, the firing squad on any network and faster on a star, the "early bird" (which of several automata on a ring was excited first), the decomposition into blocks, a Hamiltonian cycle (after Berstel 1967), and the minimum spanning tree for a given order of the edges (§§3–4). Shown not computable: the two connectivity problems of §2 above, from symmetric starts. The minimum-tree automaton needs two further clocks to escape "the risks of undecidable connectivity due to symmetry" (p. 261), both of which the chapter then builds from its own automata.

What became of the question after 1972 was not pursued in this pass.

#### 10. Smaller things found on the way

- Reference 15 of the 1972 chapter gives the 1966 paper as "Internat. Comp. Centre 5, 245–261 (1966)" (p. 265). This supports the translation's correction of note 15, where the original prints 1960.
- Reference 3 of the chapter gives Berge's *Graphes et hypergraphes* as Dunod, 1970; the article's note 17 says 1974. Possibly two editions; unchecked.
- The chapter uses "acentric" in English in 1972: networks of finite automata offer "an attractive model for acentric systems, that is, organizations where all elements are identical and none are indispensable. They are commonly observed in the biological, sociological, and technological domains" (pp. 221–222). This belongs to [acentric and its neighbours](acentric-and-its-neighbours.md).
- Fiksel's report of note 19 is online in full (recorded in [its source file](../sources/fiksel-1973.md)); it was opened only far enough to confirm the title page.
