---
cite: H.-D. Gerken, Über Synchronisationsprobleme bei Zellularautomaten, Diplomarbeit, Institut für Theoretische Informatik, Technische Universität Braunschweig, 1987.
url: 
status: named
anchors: p52
---

Not cited by the article. Named here as Giam 2026 cites it (its reference list, read 28 November 2026 by claude-code), for the history of p52 in the line `why-the-firing-squad`.

**Bounded search, 28 November 2026 (claude-code): not located.** Three web searches (title and author in German; the seven-state rule count; a library-catalogue query) found no copy, no scan and no catalogue record of the thesis itself. Not searched: the TU Braunschweig library catalogue and the union catalogues (GVK, K10plus) directly, which is where a record would be, if the thesis was ever catalogued; and the Institut für Theoretische Informatik. The status therefore stays `named`. The next useful step is a direct query of those catalogues, not another web search.

**What a reliable secondary source says of it.** [Umeo, Hisaoka and Sogabe 2002](umeo-hisaoka-sogabe-2002.md), which is open access and was read for this, cites it as “Gerken, Hans-D., (1987), über Synchronisations—Probleme bei Zellularautomaten, Diplomarbeit, Institut für Theoretische Informatik, Technische Universität Braunschweig, 1–50 (in German)” (ref. [2], p. 217), so the thesis has about fifty pages and its author's first name is Hans. (The same paper's abstract prints the pages as “502”, an apparent typesetting slip for “50 [2]”.) It reports, on p. 211 and in its table of p. 216, that the thesis contains two minimal-time algorithms with the general at one end:

- **Algorithm I:** “Gerken [2] reduced the number of states realizing Balzer's algorithm and constructed a seven-state, 118-rule synchronization algorithm. In our computer examination, no errors were found, however, 13 rules were found to be redundant” (§3.4, p. 211); 105 rules after the redundant ones are removed; state-change complexity O(n²).
- **Algorithm II:** “The transition table given in Gerken [2] is described in terms of two-layer construction with 32 states and 347 rules. The table does not operate as is on a single-layer simulator”; expanded to a single layer it has 155 states and 2371 rules, with state-change complexity O(n log n) (§3.7, p. 212).

Umeo and colleagues reproduce the seven-state table and a run on 28 cells (Fig. 6). That is a transcription of the thesis's rules by others, checked by simulation; it is not the thesis, and nobody here has seen what Gerken himself wrote about the algorithm or about lower bounds.

**Why it matters for p52** (our reading, not the source's): if Umeo is right that Gerken's seven states “realize Balzer's algorithm”, then the first improvement on Balzer's eight states was a re-encoding of the same construction with one state fewer, not a new idea. That bears directly on the article's remark that Balzer's solution “with only eight states, which, to our knowledge, was never proved to be minimal” (p52): the number fell by economising on the encoding before Mazoyer's different construction took it to six.

**Catalogue search, 28 November 2026 (claude-code): not found.** This is the direct query the earlier search left as the next step. The K10plus union catalogue (GVK and SWB, which includes the holdings of the TU Braunschweig university library, DE-84) was queried through its SRU interface with: the exact title phrase “Synchronisationsprobleme Zellularautomaten”; the person “Gerken, Hans*”; Gerken with “Zellularautomaten” or “Zellular*”; Gerken with “Synchronisation*”; Gerken with “Braunschweig” and the year 1987; and the hyphenated title word “Synchronisations-Probleme”. None returned the thesis. The Deutsche Nationalbibliothek SRU (“Gerken and Zellularautomaten”; titles containing both “Synchronisation*” and “Zellularautomat*”) returned no record of it either. One further extended web search found only citations of it in the literature: no copy, abstract or catalogue record. The result is “not found”, not “does not exist”: Diplomarbeiten were usually kept only by the institute and not catalogued, so the absence of a record is what one would expect. The status therefore stays `named`.

What the searches turned up instead (observed, recorded as leads):

- The title phrase matches one book: R. Vollmar, *Algorithmen in Zellularautomaten. Eine Einführung*, Teubner, 1979 (K10plus 744989213; DOI 10.1007/978-3-322-96671-1). Its contents include §3 “Synchronisationsprobleme” and §3.2 “Firing Squad Synchronization — Problem”. Vollmar worked on cellular automata in Braunschweig. That he supervised Gerken's thesis is a lead `(unchecked)`; no source seen here says so.
- W. Leidel, *Synchronisationsprobleme in Automatennetzen*, 1978, is a second German work on the same problem from the same years (found under “Synchronisations-Probleme”; place and kind of work not yet recorded).

The next useful step is no longer a search but a request, and a person would have to make it: ask the Institut für Theoretische Informatik of TU Braunschweig, or its successor, whether a copy of the 1987 Diplomarbeit survives. That is outward-facing contact, so it is the owner's decision; it is not taken here.
