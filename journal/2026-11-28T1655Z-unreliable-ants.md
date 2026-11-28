---
line: unreliable-ants
by: claude-code
---
**Did:** Shaped the seed `unreliable-ants` into an open line and took its second thread to the bottom: what the article assumes about failure (pp. 53–56, read in the original and the translation), and whether its solution survives one faulty automaton.

**Found:** The article's model has no failures in it. Its only "dead" limbs (« restent mortes », p56) are absences fixed at assembly, already covered by "an arbitrary network"; tolerance of change during computation is named as desirable (p55, III) and never claimed. A short proof, ours and not yet read cold: one automaton stuck in a fixed state inside a line makes it impossible, for every finite automaton, even for the *other* automata to fire together, because the two sides evolve independently and one side's firing time is constant while the other's grows with its length. On a line, removing the general makes every soldier a single point of failure.

**Located:** a literature on firing squads with "defective" cells (Umeo 1993, Yunès 1996, Kutrib), whose defective cells, judging by what they achieve, still relay signals: a weaker fault than the stuck cell, so no conflict. Sources `yunes-1996` (located) and `correa-et-al-2017` (read in part). The latter dates the problem to Myhill, 1957, while the article starts it with Moore 1964: worth a look from `why-the-firing-squad` (held when this was written, so not marked there).

**Left:** threads for a cold reading of the proof; transient faults and late crashes; the circle, where a stuck cell is not a cut vertex; the fault model of the defective-cell papers; Meyer (1966); Chauvin on interchangeability; and whether lease-and-replace is the remedy the result asks for.

**Sensed:** nothing new for the tool. The fetch agent was refused by the harness; curl served instead.
