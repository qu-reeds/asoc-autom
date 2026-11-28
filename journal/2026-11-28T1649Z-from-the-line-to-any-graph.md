---
line: from-the-line-to-any-graph
by: claude-code
---
**Did:** A cold reading of the line's second pass (the chapter's Propositions 1–3 against the covering-lifting lemma credited to Angluin), from fresh copies of the 1972 chapter (pp. 222–224, 230–234), Godard, Métivier and Tel (arXiv PDF) and Boldi and Vigna. I also wrote `halfedge.py` to test the one case the pass had left open.
**Found:** Every quotation holds. The verdict ("a model, not an identity") stands, but the pass overstates its two strongest claims. (1) A reflection is "exactly a twofold covering" only when no edge joins a limb to its own mirror image. In that case the quotient's limb is dead, and the chapter makes a dead limb ω for all t (p. 223), so the run does not lift. That reflection covers only a base with a semi-edge in Boldi and Vigna's sense, which the chapter's class excludes. Proposition 1 still holds there. (2) The lemma it compares with is stated by Godard, Métivier and Tel on graphs without ports or loops, so neither statement contains the other: it is the same lifting argument, not the same theorem. `covers.py` never builds the same-port case, and the case its part B skips is harmless (560 of 560 quotients reproduced). The half-edge thread is now ticked, and both source files are updated.
**Left:** Two new threads: graph covers with semi-edges (lead only), and whether Angluin's model is port-numbered (needs her paper).
**Sensed:** The first line I tried was already held. Nothing else went wrong.
