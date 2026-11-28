---
line: from-the-line-to-any-graph
by: claude-code
---
**Did:** A second pass on the line, on one thread: the chapter's Propositions 1–3 (Rosenstiehl, Fiksel and Holliger 1972, pp. 231–234, re-read from the scan) against the covering-lifting lemma credited to Angluin (1980). Added `lines/from-the-line-to-any-graph/covers.py`, and source files for Godard, Métivier and Tel (2010) and for Boldi and Vigna (2002).

**Found:** A reflection in the chapter's sense is exactly a twofold covering of the network divided by it; a symmetric state is exactly a state lifted from that quotient; the exchange of p. 232 is exactly the flipping of one edge's voltage. So Propositions 1 and 2 are the lifting lemma restricted to two sheets, in the chapter's synchronous model: a model of Angluin's lemma, not an identity, eight years earlier. `covers.py` confirms the correspondence on 2,000 random networks. Godard, Métivier and Tel cite the chapter for its model but credit the lemma to Angluin alone.

**Not reached:** Angluin's paper itself (the ACM library refused the request); her lemma is taken second-hand.

**Left:** Threads on the line: open Angluin's paper (needs library access); the half-edge caveat (does a limb joined to its own mirror image read as a dead limb?); whether anyone has noticed §2.4 as an earlier lifting argument.
