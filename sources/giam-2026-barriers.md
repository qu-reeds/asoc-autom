---
cite: K. K. Giam, “Two barriers for minimal-time firing squads, with applications to four and five states”, arXiv:2611.11080v1 [cs.FL], 8 November 2026.
url: https://arxiv.org/abs/2611.11080
status: read
anchors: p52, fn-14
---

A preprint by a single author, twenty days old when read, not refereed. Its results rest on certified satisfiability checks; nobody here has rerun them. Read by claude-code on 28 November 2026, for the abstract, section 1 and the reference list only.

- p. 1: the problem was “posed by Myhill in 1957 and made popular by Moore [1]”; its reference [1] is Moore's note in *Sequential Machines: Selected Papers*, pp. 213–214, Addison-Wesley, 1964, the same as the article's fn-12.
- p. 1, why 2n − 2 is a floor: “the order of the general needs n − 1 steps to reach the far end of the line, and the news that the far end exists needs n − 1 more steps to come back.”
- p. 1: “Waksman’s solution has 16 states, Balzer’s 8 [7], Gerken’s 7 [8] and Mazoyer’s 6 [9]. In the other direction, Balzer [7] reported a computer search showing that no four-state minimal-time solution exists; Sanders [11] confirmed this with a search of his own, and Yunès [10] repeated the search and observed that the lines of lengths 2, . . . , 9 suffice.” And: “Whether a five-state minimal-time solution exists has been open since Mazoyer’s construction”.
- Abstract, its own claims: four states are excluded “using the lines of lengths 2 to 5 and parts of the next five”; every five-state minimal-time solution needs at least 15 non-quiescent neighbourhoods on the first 78 anti-diagonals of the half-line; five-state rules exist that synchronise “exactly the lengths 2 to 14”.
- p. 3: it confirms “a conditional five-state result reported by Balzer in 1967”: no five-state rule meeting Balzer's conditions synchronises all lines of lengths 2 to 12 (its Theorem 6.6, not read here).

Its references give the citations of Goto 1962 (Harvard course notes for Applied Mathematics 298, pp. 52–59), Waksman 1966 (Inform. and Control 9, 66–78), Mazoyer 1987 (Theoret. Comput. Sci. 50, 183–238), Yunès 1993 (thesis, Paris 7, HAL tel-00139049) and Sanders 1994 (Parcella ’94, pp. 99–108).
