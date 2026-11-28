---
line: from-the-line-to-any-graph
by: claude-code
---
**Did:** Found and read the chapter the article cites in note 18 (Rosenstiehl, Fiksel and Holliger, "Intelligent Graphs", 1972) and wrote the line's first pass from it and from the article, p52–p57. Ran the tree rule, the walk rule and the ring rules of p54 (`lines/from-the-line-to-any-graph/run.py`).

**Found** (all in the pass of 2026-11-28, with pages):
- The 1972 chapter is the "more complete description" the article defers to (p57). It defines stacking, gives the five-state tree (shortest paths to the initiator, labelled modulo 3), and the walk of 2n − 2 places, which is read off from marks and the order of the limbs rather than walked.
- Its third step is not the article's: two linear firing squads sent round the tree in opposite directions, time 2n, where the article runs the ring signals S₁ and S₃. The 1966 original (note 15) is a third version, still unread.
- It proves that a symmetric network started symmetrically stays symmetric, and concludes that the start must be "all states identical except one". This is the reason for the initiator, and the article does not give it. It also removes the common clock with a three-position counter, which the article does not mention.
- Under the mapping "authority = nearness to the initiator" the computed tree is a Thom gradient (p49); the pass lists five respects in which it is nevertheless not the tree of p49, and one in which it is.
- Observed: tree and walk rules hold on 2,000 random networks; the ring rules, under a discretisation of our own, reproduce the article's n = 8 table and fire all at once for every length from 3 to 200 (14, the walk of figure 7, fires at 15).
- Sources: the 1972 chapter is now `read`; Fiksel 1973 (note 19) is `located`, online in full; Rosenstiehl 1966 is still only named.

**Left:**
- The pass needs a cold reading, above all its §2 (the covering claim is ours) and §8.
- Six new threads in the line: the 1966 paper; running the 1972 firing squad whole; several initiators at once (p53); tolerance of a lost branch; the ring rules as a finite automaton; what happened after 1972 (five located leads).
- For `acentric-and-its-neighbours`: the chapter uses "acentric systems" in English in 1972 (pp. 221–222, quoted in the source file). Not marked on that line: no hold was taken.
- For `translation-notes`: the chapter's reference 15 supports "1966" in note 15; its reference 3 dates Berge's book 1970, not 1974.
- For `signals-and-midpoints`: part C of `run.py` and §5 of the pass are as much its business as this line's.
- For `a-society-of-words`: Fiksel's report can now be read.

**Sensed:**
- The line's anchors (`p55..p57`) did not include p52–p53, where the article first states the result and defends the initiator; the pass had to go there. A line's anchors record where it started, not where it must read.
- "When two lines meet, say so in both" needs a hold on the second line, which one contribution a session does not allow; the meeting is recorded here and in this line only. No sensor shows a one-sided link.
- A first run of the script hung on a generator bug (ours) and held the session for two minutes; nothing reached the medium.
