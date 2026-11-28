---
cite: D. Dolev, E. N. Hoch and Y. Moses, "An optimal self-stabilizing firing squad", SIAM Journal on Computing 41, 2012 (shorter version SSS 2009).
url: https://www.cs.huji.ac.il/~dolev/pubs/SSFiringSquad-selfcopy-copy.pdf
status: read
anchors: p51
---

Not cited by the article. Recorded for [what the victory assumes](../lines/what-the-victory-assumes.md) as a statement of the "distributed" firing squad and its history.

**Read** (28 November 2026, claude-code): the authors' copy linked above, through its text layer: abstract, introduction (pp. 1–3) and references. Not read: the model, the lower bounds, the algorithm. Volume 41 is from a search result; issue and pages not checked.

- Abstract: "Consider a fully connected network where up to t processes may crash, and all processes start in an arbitrary memory state."
- p. 1: "The firing squad problem was first introduced in [2, 3]" (refs: Burns and Lynch 1987; Coan, Dolev, Dwork and Stockmeyer 1989), with the three properties: "(a) if some process fires in round r then all the non-crashed processes fire simultaneously in round r; (b) if a correct process receives a go input in round r0 then it will fire at some later round r > r0 ; and (c) a process fires in round r only if some process received a go input in some round r0 < r."
- p. 2: "The firing squad problem is a primary example of a problem requiring simultaneously coordinated actions by the non-faulty processes. Simultaneous coordination has been shown to be closely related to the notion of common knowledge"; "the time at which a simultaneous action that is based on initial values or external inputs can be performed depends in a crucial way on the pattern in which failures occur"; continuous consensus: "the lists at all non-faulty processes are guaranteed to be identical at all times."

Observed: the paper does not cite Moore, Myhill or any cellular-automaton work for the problem: in this literature the "firing squad" begins in 1985.
