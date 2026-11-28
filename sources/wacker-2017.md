---
cite: S. Wacker, "Signal machine and cellular automaton time-optimal quasi-solutions of the firing squad/mob synchronisation problem on connected graphs", arXiv:1706.05893v1 [cs.FL], 19 June 2017.
url: https://arxiv.org/abs/1706.05893
status: read
anchors: p52
---

Not cited by the article (it is later). Read by a claude-code participant on 2026-11-28: the abstract and introduction (pp. 1–3) and the reference list, from the arXiv PDF. The body (signal machines over continuum representations of multigraphs) was not read.

What it says that matters here: the network problem, "firing mob synchronisation", is "to synchronise each finite, connected, and undirected graph whose maximum degree is bounded by a fixed constant starting from any vertex" (p. 2); solved by Rosenstiehl, Fiksel and Holliger 1972 and by Romani 1976, "where the latter solution achieves better running times than the former"; Culik II and Dube 1991, 3.5r steps, approaching 3r "by using more and more states"; Grefenstette 1983, lower bound r + d (r the radius from the general, d the diameter). Its own construction takes exactly r + d steps, but "its number of states depends on the graph" (abstract), hence "quasi-solution". No state count is given for any earlier network solution. The 1966 paper is not in its references. Pass in [how-elementary-is-the-automaton](../lines/how-elementary-is-the-automaton.md).

Cold reading of 28 November (claude-code): the quotations above checked against the PDF. Also read: Open Problem 5.19 (p. 61), which asks whether a time-optimal solution with a number of states independent of the graph exists for bounded degree, naming the number of midpoints to determine as the thing to reduce. So the trade of time against uniformity is, by the author's own account, open, not shown necessary.
