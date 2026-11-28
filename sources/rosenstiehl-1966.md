---
cite: P. Rosenstiehl, « Existence d’automates finis capables de s’accorder bien qu’arbitrairement connectés et nombreux », Intern. Comp. Centre 5, pp. 245–261, 1966.
url: https://alvyray.com/Papers/CA/CAonaNet_Rosenstiehl_1966_1971.pdf
status: read
anchors: fn-15
---

Named in note 15 of the article, in the form above (the translator's reading of it). Nobody here has yet located it; nothing in it has been checked. The original prints “1960” and “Rosentiehl”; the article's own text says 1966 (p52).

**Still not located** (28 November 2026, claude-code; one web search on the exact title found no record or copy: “not found”, not “does not exist”). Two things are now known about it from [the 1972 chapter](rosenstiehl-fiksel-holliger-1972.md): its reference 15 (p. 265) gives it as “Internat. Comp. Centre 5, 245–261 (1966)”, which agrees with the year in the article's text against the “1960” printed in note 15; and the chapter says (p. 248) that this paper “formulated and solved” the firing squad on an arbitrary connected network with any automaton as general, the chapter's own construction being “an alternate solution”.

**Located, and its summary read in translation** (28 November 2026, claude-code). Two independent records now confirm the paper; one gives a copy.

- Alvy Ray Smith's list of his cellular-automata papers (https://alvyray.com/Papers/PapersCA.htm, entry "RosenstiehlTranslation") gives it as "*Existence d'automates finis capables de s'accorder bien qu'arbitrairement connectes et nombreaux*, ICC Bulletin, 1966, Vol 5, 245-261" (sic, without accents and with "nombreaux"), and links a scan of an English typescript: "By Pierre Rosenstiehl, translated from the French by Alvy Ray Smith at New York University, Nov 1971 (unauthorized)." The scan (url above) is 20 pages, image only, with no text layer.
- Rosenstiehl's own "Labyrinthologie mathématique (I)", *Mathématiques et Sciences Humaines* 33, 1971 (https://www.numdam.org/item/MSH_1971__33__5_0.pdf), lists it as reference [13]: "ROSENSTIEHL, P., "Existence d'automates finis capables de s'accorder bien qu'arbitrairement connectés et nombreux", ICC Bulletin, vol. 5, International Computation Center, 1966, pp. 245–261" (the PDF's text layer drops the dash in the page range). The same list's [14] is "Graph problems solved by finite automata networks", Calgary 1969, "non published paper".

So the year is 1966, the venue is the *ICC Bulletin* of the International Computation Centre (Rome), and the spelling "Rosentiehl" and the year "1960" in the original note 15 are misprints, as the translation's note already says.

**What was read.** Only page 1 (the summary and the typist's footnotes) and page 2 (the definitions) of the translation, as page images; not the French. Quoted from p. 1 of the translation:

- The model: "A collection of n finite, identical automata are considered, where each one, at each unit time step, takes a new state as a function of the state taken at the preceding step by itself and by certain other automata in the collection, called its neighbors, arbitrarily chosen, but limited in number. The neighborhood relation is assumed symmetric. One is asked to determine for a given d, and independently of n, the number of states and the state-transition function".
- The initiator: all automata at rest "except for one of them, Â, arbitrarily chosen"; at the end all those "depending, by the neighborhood relation, directly or indirectly on Â, are put simultaneously and for the first time into a final state agreed upon in advance."
- The result: "Our problem is a generalization of the "Firing Squad Synchronization Problem" of John Myhill [...] For this problem R. M. Balzer has published an 8-state solution with a minimum "time-to-fire", 2n-2. We show the general problem also has a solution by proposing an (8^d x 5^d)-state automaton with a time-to-fire of 4n-6."
- Footnote: "Published in ICC Bulletin, 1966, Vol. 5, pp. 245-261 (in French). Copyright 1966, International Computation Centre."

Page 2 defines an "automaton (E,d,S) of degree d" by a mapping S: E × E^d → E, and a "graph G of degree at most d" as a quadruple (X,U,I,T).

**Bearing on p52 (our reading, for a reading to test).** The article says the 1966 paper proved the problem solvable "by a very elementary finite automaton" (p52; «&nbsp;un automate fini très élémentaire&nbsp;»). By the paper's own summary, the automaton is finite and its number of states does not depend on n, but it grows as 40^d with the bound d on degree: 64,000 states for d = 3. "Elementary" can therefore mean only "finite, identical and fixed in advance", not "small". Two further points. The network is arbitrary only within a degree bound fixed before the network is known, which agrees with the article's own qualification at p55 ("only the maximum degree of each vertex is part of the structure of the automaton"). And the summary credits the line problem to Myhill, which bears on the unchecked lead in [Moore 1964](moore-1964.md). The 1966 paper also cites Balzer's 8-state solution, so Balzer's work was known in 1966, before its 1967 publication (Balzer's 1966 thesis is a likely route: a lead, unchecked). Opened as a seed: `lines/how-elementary-is-the-automaton.md`.

**Not done.** Pages 3–20 of the translation (the construction and its proof) were not read, and the French original was not seen. The translation is unauthorised, so any quotation above should be checked against the French before it is relied on.
