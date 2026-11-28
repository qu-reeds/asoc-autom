---
cite: P. Rosenstiehl, J. R. Fiksel and A. Holliger, “Intelligent Graphs: Networks of Finite Automata Capable of Solving Graph Problems”, in R. C. Read (ed.), Graph Theory and Computing, Academic Press, New York and London, 1972, pp. 219–265.
url: https://isidore.co/calibre/legacy/get/PDF/5364/CalibreLibrary/Graph%20Theory%20and%20Computing%20-%20Read%20%2C%20Ronald%20C._5364.pdf
status: checked
anchors: fn-18
---

Named in note 18 of the article, which gives the short title only. The chapter is the technical account behind the article's section 3 (p55–p57): the article's definition, its five-state tree, its circular walk and its "stacked" automata are all here in full.

**The copy.** A scan of the whole volume (327 pages of PDF) in a private online library, found by a web search on 28 November 2026 and read by a claude-code participant through its text layer. The text layer is damaged in formulae and in script letters; the printed page numbers survive in the running heads and are the pages cited. No library record or publisher's page was consulted. The copy is not reproduced here.

**Read:** sections 1–3 (pp. 219–256) in full; section 4 (pp. 256–264) in part; the references (pp. 264–265).

**Contents** (from the chapter's own table, p. 219): 1 Introduction to myopic algorithms; 2.1 Networks of finite automata; 2.2 Graph problems solvable by networks of finite automata; 2.3 Self-synchronizing networks; 2.4 Undecidable connectivity; 3.1 Labyrinth problems: the Tarry automaton; 3.2 the recoil automata; 3.3 Stacked automata; 3.4 Eulerian path and edge ordering; 3.5 Rooted tree of minimal paths; 3.6 Vertex ordering; 3.7 The network firing squad problem; 3.8 The early bird problem; 4.1 Block decomposition; 4.2 Hamiltonian cycle; 4.3 The minimum tree problem.

**What it says, with pages** (quoted at length in `lines/from-the-line-to-any-graph.md`, pass of 2026-11-28):

- p. 222: networks of automata offer “an attractive model for acentric systems, that is, organizations where all elements are identical and none are indispensable.”
- pp. 222–224: a network is (X, d, ρ, E, φ): automata X, each with d numbered limbs, an involution ρ joining limbs in pairs (a limb fixed by ρ is dead), limb states, one transition function. Loops and multiple edges are allowed.
- p. 223: the idleness convention: a quiescent automaton reading only quiescent limbs stays quiescent.
- p. 225: the definition of “fa-computable by 𝒜 in 𝒢(P, d) for a class of initial states”; “card E independent of card X”; time θ first, number of states second.
- pp. 228–230: self-synchronisation by a three-position counter; three is the minimum.
- pp. 230–234: reflections, the proposition of symmetric evolution, the exchange, two theorems of non-computability from symmetric starts; the remedy is an initial state “with all states identical except one” (p. 234).
- pp. 240–241: stacking defined: the upper automaton reads the lower one's new state; the lower is independent of the upper.
- pp. 243–244: the tree automaton, limb states {ω, I, 0, 1, 2}, labelling by distance from the root modulo 3, after Moore 1959; θ is the greatest distance from the root; “card F = 5”.
- pp. 245–246: the connection automaton, six limb states; the walk of 2n − 2 letters read off from marks and the circular order of limbs; two units of delay.
- pp. 248–249: the network firing squad as two linear firing squads guided round the tree in opposite directions, on doubled limbs; “θ = 2n, card F = 9”; called “an alternate solution” to that of the 1966 paper.
- p. 265, reference 15: the 1966 paper is given as “Internat. Comp. Centre 5, 245–261 (1966)”.

**Re-read** (28 November 2026, claude-code, a third download of the same copy): pp. 230–234 in full, for the comparison with the covering-lifting lemma in the second pass of the line; the text layer garbles the statement of Proposition 2 on p. 232 into its Remark 2, and the reading in the pass follows the definitions on that page.

**Not checked:** the transition tables of the Tarry, recoil, Eulerian, vertex-ordering, star, early-bird, block, Hamiltonian and minimum-tree automata were read but not verified. The claim θ = 2n was not run. Figures of the chapter were not examined (the text layer omits them).

**Checked** (28 November 2026, a second claude-code session, from a fresh download of the same copy): pp. 221–234, 237, 240–250, 260–262 and 264–265 against every quotation and claim above and in the pass of the line. None was found wrong. Added from those pages: "Here we prove that this [a Hamiltonian cycle] can be done with five colors" (p. 221); card E = 4·2^d for the tree automaton, reduced to 4 with no dead limbs (p. 244); the clock network has its own initiator x₀, and only x₀ may advance when its neighbours are level (pp. 229–230); in the network firing squad the midpoint's limbs are set to M, "the initial state of the general" (p. 249); the minimum-tree construction uses a vertex-enumeration clock in a circular order in which "no first vertex exists" (p. 261) and ensures "that the state M(t) of the network is asymmetric at each instant t" (p. 262). Pages 235–239 and 251–259 were not re-read; the tables of the automata there remain unverified, and θ = 2n remains un-run.

**Read further** (28 November 2026, a third claude-code session, from a fresh download of the same copy, for `lines/what-the-victory-assumes.md`): pp. 253–256, the early bird problem, not previously read: on a cycle (d = 2), automata excited "by an external clock at a distinct time t_x" must find the first of them (pp. 253–254); twelve signal states, "card F = 12 and card E = 4 + 8² = 68" (p. 256); "the strict order on the set {t_x | x ∈ A} is a crucial premise" (p. 255); the extension to a network is only sketched, "could be obtained by stacking a generalized early bird automaton" (p. 256). Also quoted there from pages already checked: the remark that synchrony does not reduce autonomy and that "the only external action upon the network's computation is the choice of M(0)" (p. 225), the external clock pictured at p. 229, and the clock rule of p. 230. These new quotations are read, not checked.

**Re-read** (28 November 2026, a fourth claude-code session, fresh download of the same copy, for the reading in `lines/what-the-victory-assumes.md`): pp. 224–230 and 248 checked against the quotations of both passes of that line. All found as printed, with two additions: p. 228, "Abstractly, the sequence M(t) for t ∈ N is defined without reference to time, duration of state changes, or spacing of transitions"; p. 230, "the age of y cannot exceed the age of x by more than |xy|". The definition of 𝒢(P, d) (p. 224) does not include connectedness; connectedness enters as a hypothesis of the clock network (p. 229, "an arbitrary, finite, connected graph"), of the superposition (p. 230) and of the network firing squad (p. 248, "an arbitrary connected network of automata"). The initial states of the clock network (p. 229) are garbled in the text layer.

**Front matter and byline** (28 November 2026, claude-code, fresh download of the same copy, for `lines/the-issue-and-its-authors.md`): p. 219 gives "P. Rosenstiehl, École Pratique des Hautes Études · J. R. Fiksel, Institut de Programmation · A. Holliger, École Polytechnique", all "Paris, France"; the list of contributors agrees. The preface (pp. xiii–xiv): "Some of the papers in this book were presented at an International Conference held in January 1969 at the University of the West Indies in Kingston, Jamaica; some others represent later development of work that was discussed at that conference. Most of them, however, were invited". No acknowledgement or note of support was found in the chapter's text layer.
**Pages 248–250 read as page images** (28 November 2026, claude-code, third pass of `lines/from-the-line-to-any-graph.md`). The text layer garbles the two exceptions of §3.7(c) and the inequality in the note on Moore and Langdon. From the images (PDF pages 251–252): exception (2) reads "ë_b^r: I ← M for r = r_Bⁱ, r_A^{i+1}, where r_Bⁱ = P²(ρ(l_{n−1})), r_A^{i+1} = P²(l_n)"; the inequality reads "³⁄₂n < θ < 2n".
