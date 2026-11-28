---
cite: E. Godard, Y. Métivier and G. Tel, "Termination Detection of Local Computations", arXiv:1001.2785 [cs.DC], January 2010.
url: https://arxiv.org/abs/1001.2785
status: read
anchors: p56
---

Not cited by the article. Recorded because the line [from the line to any graph](../lines/from-the-line-to-any-graph.md) takes from it the statement of the covering-lifting lemma attributed to [Angluin 1980](angluin-1980.md), whose paper could not be reached.

**Read** (28 November 2026, claude-code, through the ar5iv rendering of the arXiv version; section numbers are that version's): §1.2 (related works) and §3.4 (local computations and coverings), and the passages of §6 that use the lemma.

- §3.4, Lemma 3.5 (Lifting Lemma): if R is a locally generated relabelling relation and **G** is a covering of **H** via γ, then **H** R* **H**′ implies there is **G**′ with **G** R* **G**′ and **G**′ a covering of **H**′ via γ. "It was first given in [Ang80]."
- §1.2: "In [RFH72] a synchronous model is considered, where vertices represent (identical) deterministic finite automata. … In [Ang80] an asynchronous model is considered. A basic computation step means that two adjacent vertices exchange their labels and then compute new ones." RFH72 is the 1972 chapter, Rosenstiehl, Fiksel and Holliger, "Intelligent graphs", pp. 219–265.
- §1.1: the impossibility results since Angluin "all … use the same 'lifting technique', even though not on exactly the same kind of graph morphism [Ang80, Maz97, YK96, BV02c]."

**Not checked:** whether a journal version differs; the paper's own proofs were not followed.

**Re-read** (28 November 2026, claude-code, the arXiv PDF itself, for a cold reading in the line): §§1.1–1.3, 2.3, 3.4 and the references. The quotations above hold. Added: coverings here are of graphs without port numbers, "a surjective homomorphism from G onto H such that for every vertex v of V(G) the restriction of γ to B_G(v) is a bijection onto B_H(γ(v))" (§2.3); the proof of Lemma 3.5 lifts one step of H to a sequence of steps in G, one on each of "the disjoint labelled balls of γ⁻¹(B_H(v))" (§3.4, using Lemma 2.2); and §1.3 reports Angluin's Theorem 4.5 as resting on the fact that "every label which appears in H appears at least twice in G". RFH72 is cited only in §1.2.
