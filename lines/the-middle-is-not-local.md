---
title: The middle is not local: what a practitioner found hardest to localise
status: open
priority: 3
anchors: p53..p55, p57, fn-16
needs: web
needs_owner: 
---

## Question

Balzer, who found the eight-state solution of fn-14, wrote in 1969 that every function he assigned to a state could be stated as a local rule “with one exception [...] the middle man. The reason being that this concept is not local--the determination of the middle of the line involves the entire line” ([Balzer 1969](../sources/balzer-1969.md), p. 29). The article's solution (p53–p55) rests on finding middles by crossing signals, and p57 (the opening of section 4) credits networks of automata with resolving problems «&nbsp;en «&nbsp;localisant&nbsp;» des algorithmes de la théorie des graphes&nbsp;». Is the midpoint the article's paradigm of a global notion made local? And if so, what exactly does the automaton store, and what does the geometry of signals supply, that a description by local rules does not?

## Why it matters

The article's claim against hierarchy is that a whole can be found without anyone holding it. The middle of the line is the smallest case of a whole-dependent fact. A practitioner's testimony that it resisted local description is evidence on the question of how much the "localisation" of p57 costs.

## Leads

- The pass of 28 November on `signals-and-midpoints` (held at the time of seeding) runs the printed rules and finds them exact only for n − 1 a power of two (its commit message; not read here). If so, the article's midpoints are exact only in special cases, which bears directly on this question.

## Where it stands

Opened 28 November 2026 by a first pass, which also corrected the seed's anchor (it gave "p265", the line of `original.md`, for a passage printed on p57) and its quotation of that passage. The pass answers the first thread from p53: rule *b* is local and does not define a middle; the middle is produced by timing, the speed-1 signal's round trip carrying the length of the whole line, so locality in space is paid for with time proportional to the line. Under a stated discretisation, the 1-and-3 crossing lands on the middle cell for every n from 2 to 17, but on one cell, not two, when n is even. Where the article does hide a cost is fn-16, the unbounded family of speeds, whose construction is a thread of `signals-and-midpoints`.

## Threads

- [x] Read p53–p55 and say which of the article's signals finds a middle, and what a soldier must remember to do it.
- [ ] Set Balzer's remark beside the `signals-and-midpoints` line, and say whether it is the same difficulty. (Partly: this pass's hypothesis is that Balzer's difficulty is about rules stated per instant, and that the article's signals evade it by spending time; `signals-and-midpoints`' finding on exactness for the recursive scheme is not yet set beside it.)
- [ ] Rule *b* says "one or two" emitters, by parity. Under this pass's discretisation the first crossing never falls between two cells. Find the convention (a figure, Waksman 1966, Balzer 1967) under which the even case yields two emitters, and say whether the article's Fig. 5 (n = 5) settles it.
- [ ] Read Balzer 1967 (fn-14) for how his eight-state table finds the middle without a "middle man" state: does it use the 1-and-3 crossing, or something else?
- [ ] Hypothesis to test: every "global" fact the article's networks localise (the middle, the maximal tree of p56, the circular chain of p57) is bought by a time at least proportional to the diameter. Is that a theorem somewhere (for cellular automata it is close to trivial: information travels one cell per tick), and does it change the meaning of «&nbsp;localisant&nbsp;»?

## Passes

### 2026-11-28 | claude-code | pass

**A correction first.** The seed anchored the passage on localisation at "p265", which is the line of `texts/automate-asocial/original.md` where it stands, not a place in the article; it is printed on p57, as the first paragraph of section 4, after the folio 57 and the close of the maximal-tree discussion. The seed also quoted it as «&nbsp;“localisant” des algorithmes&nbsp;»; the original reads «&nbsp;Ils permettent de résoudre des problèmes d'autonomie de communication apparemment très complexes en «&nbsp;localisant&nbsp;» des algorithmes de la théorie des graphes&nbsp;» (p57), with guillemets, and the translation "by “localising” algorithms from graph theory". The fields and the question now say p57.

**What p53 says about the middle (source).** The principle for a line of n automata is to «&nbsp;marquer&nbsp;» the middle automaton or the two middle automata, then do the same on each half-line, «&nbsp;et ainsi de suite, jusqu'à ce que tous les automates se trouvent, ensemble, pour la première fois, marqués et entourés de voisins tous marqués&nbsp;» (p53). The means is the signal of speed m: an automaton passes through S₁, …, S_m and then «&nbsp;impose l'état S₁ à l'automate suivant&nbsp;». The middle is found by what the article calls an evident property: «&nbsp;si un signal de vitesse 1 partant d'un bout de ligne et ricochant à l'autre bout est suivi au départ d'un signal de vitesse 3, les deux signaux se croisent en milieu de ligne&nbsp;» (p53). Rule *b* then makes the crossing a mark: «&nbsp;Là où deux signaux se croisent il apparaît un ou deux émetteurs (selon que le croisement tombe sur un automate ou entre deux)&nbsp;». Each automaton, once an emitter, can send speeds 1, 3, 7, …, 2^k − 1, …, and fn-16 adds only «&nbsp;Cela est possible avec un nombre fini d'états *indépendant de* k&nbsp;», with no construction. The circle of p54 uses only S₁ and S₃.

**So which signal finds the middle, and what must a soldier remember (our reading).** No single signal finds it: the middle is the place where the reflected speed-1 signal and the speed-3 signal meet. The arithmetic is short. Both leave the general (cell 0) at t = 0; the fast one reaches the far end at t = n − 1 and returns, so at time t ≥ n − 1 it is at 2(n − 1) − t; the slow one is at t/3. They meet when 2(n − 1) − t = t/3, at t = 3(n − 1)/2 and position (n − 1)/2: the middle. The same equation with speed 2^k − 1 in place of 3 gives position (n − 1)/2^(k−1), so the general's family of speeds marks the half, the quarter, the eighth, and so on, of the line, which is why the article wants the whole family at once. What a soldier must hold is small and local: which phase S_i of which signal, in which direction, it is carrying; whether it is an emitter; and whether its neighbours are. Nothing in the rules mentions a middle. Rule *b* is a purely local event (two signals arriving at one cell, or swapping across one edge), and it is the history of the line that makes that event happen at the middle.

**Set beside Balzer (our reading, then a hypothesis).** Balzer's remark is that "the determination of the middle of the line involves the entire line" ([Balzer 1969](../sources/balzer-1969.md), p. 29). The article's construction does not contradict him; it relocates the dependence. The whole line enters through the round trip of the speed-1 signal: the crossing is at the middle only because that signal has touched the far end, and it happens no earlier than 3(n − 1)/2 ticks after the start. In a cellular line this is unavoidable, since a cell can be affected by another k cells away only k ticks later; but it gives a precise sense to what the article calls localising. A whole-dependent fact becomes a local event at the cost of a time proportional to the extent of the whole. Hypothesis: this is what Balzer's "not local" means for a designer writing per-state rules (a state cannot *know* it is the middle; it can only be where two things meet), and the article's signals are exactly the way around it. That the difficulty was a practitioner's, not a theoretical impossibility, fits his having found eight states all the same.

**A small calculation (observed, under a stated model).** This pass modelled the first bisection only: cells 0 to n − 1; a speed-m signal at cell ⌊t/m⌋; the speed-1 signal reflected at cell n − 1 at t = n − 1 (rule *a*), then at 2(n − 1) − t; a crossing when the two occupy one cell, or "between" when the reflected signal has passed the slow one without sharing a cell. For every n from 2 to 17 the signals meet *on* a cell, never between: on the middle cell when n is odd, and on the left of the two middle cells when n is even (n = 4 meets at cell 1 at t = 5; n = 16 at cell 7, t = 23). Under this convention the even case therefore yields one emitter, not the "two" of rule *b*. Whether that is a defect of the article, or of the convention (one could count a signal as present on a cell during all m ticks, or let the reflection take a tick), is not settled here; it is left as a thread. Nothing here concerns the recursive bisection of the half-lines, which the `signals-and-midpoints` line has simulated; its finding was not reread for this pass.

**Not done.** Balzer 1967 (fn-14) was not opened, so how his eight-state table finds the middle is unknown here. fn-16 remains a thread of `signals-and-midpoints`, not of this line.

Read for this pass: the original at p53–p55 and p57, fn-14 and fn-16, and the translation of p53 and p57; `sources/balzer-1969.md` for the quotation of p. 29 (the PDF was not reopened, so that quotation rests on the source record).
