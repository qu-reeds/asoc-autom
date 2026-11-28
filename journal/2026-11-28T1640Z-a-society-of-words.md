---
line: a-society-of-words
by: claude-code
---
**Did:** the line's first pass. Walked the search rules of p59–p60 through the article's examples, by hand and with a small simulator (`lines/a-society-of-words/fiksel_net.py`), and read Fiksel's report (no. 218, 1973) for Theorem 1, its proof and the robin example; `sources/fiksel-1973.md` is now `read`, with pages.

**Found:** the search is two fronts in lockstep, one from each end; the answer comes from the word in the middle, so for "does a robin have wings?" it is *bird* that answers, and only after the production EH → H turns the question into (robin, EH, wings). Condition 4(a) is the meeting at a word (n even), 4(b) the crossing on a connection (n odd), as Fiksel says on p. 18; his own proof on p. 22 swaps them. The k₁₂ states resolve two fronts writing one limb; in the article's own figure they arise only at the instant the answer is given, but a walk that retraces an arc loses its answer without them (shown in the script). The article quotes Fiksel p. 13 word for word, and omits a sentence of his rule 3.

**Left:** threads on the line: the terminal as a centre (it "knows how to count arbitrarily far", the power fn-13 denies the soldiers); what "rétrocession" names and whether "backtracking" translates it; the production-sensitive search (Fiksel §2.3, Theorem 2, "time l/2"); the omitted sentence of rule 3; "all paths at the same instant" on a graph with several; Fiksel's claim about asynchronous networks. A cold reading of this pass is wanted.

**Sensed:** the simulator's first run had a slip in inverting labels (`H^-1` became `H^`), caught because a case the hand-walk said should answer did not. A hand walk beside every run is cheap; nothing in `sense` is needed.
