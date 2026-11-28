---
cite: J. Y. Halpern and Y. Moses, "Knowledge and common knowledge in a distributed environment", Journal of the ACM 37(3), 1990, pp. 549–587 (preliminary version PODC 1984; revised version arXiv cs/0006009, 2000).
url: https://arxiv.org/abs/cs/0006009
status: read
anchors: p51, p53
---

Not cited by the article. Recorded for [what the victory assumes](../lines/what-the-victory-assumes.md).

**Read** (28 November 2026, claude-code): the arXiv version, through its PDF text layer, §§7–8, arXiv pp. 18–22. Page numbers below are the arXiv version's, not the JACM's.

- Proposition 4 (p. 19): "Any correct protocol for the coordinated attack problem has the property that whenever the generals attack, it is common knowledge that they are attacking."
- Theorem 5 (p. 20): in a system "in which communication is not guaranteed", for any run r and a run r⁻ with the same initial configuration and clock readings in which no messages are received up to t, a formula is common knowledge at (r, t) iff it is at (r⁻, t).
- p. 21: "the theorem does say that nothing can become common knowledge unless it is also common knowledge in the absence of communication." Corollary 6: "Any correct protocol for the coordinated attack problem guarantees that neither party ever attacks (!)." And: "simultaneous coordinated attack requires common knowledge (as is shown in Proposition 4); nothing less will do."
- Footnote 4 (p. 21): "the possible presence of some sort of global clock is essentially all that stops us from saying that no fact can become common knowledge if it was not already common knowledge at the beginning of a run."
- p. 21–22: weakening simultaneity; "no protocol can even guarantee that if one party attacks then the other will eventually attack" (shown in their §11, not read), while a probabilistic version "is achievable".
- Theorem 7 (p. 22): Theorem 5 holds also in "a system with unbounded message delivery times"; "Asynchronous systems are often defined to be systems with unbounded message delivery times (for example, in [FLP85])."

Not read: §§9–12, including §11 and the material on approximations of common knowledge. The JACM pagination was not checked.
