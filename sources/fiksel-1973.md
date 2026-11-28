---
cite: [J. Fiksel,] “A Network-of-Automata Model for Question-Answering in Semantic Memory”, Technical Report no. 218, Institute for Mathematical Studies in the Social Sciences, Stanford University, 1973.
url: https://suppescorpus.stanford.edu/sites/g/files/sbiybj32751/files/media/file/imsss_218.pdf
status: read
anchors: fn-19
---

Named in note 19 of the article, in the form above (the translator's reading of it). Nothing in it has been checked. The note gives no author; the text attributes the study to J. Fiksel (p57). The article quotes it in English (p58–p59).

**Located, 28 November 2026** (claude-code): the report is online in the Patrick Suppes corpus at Stanford, 88 pages of PDF. Its title page reads “A Network-of-Automata Model for Question-Answering in Semantic Memory, by Joseph Fiksel, Technical Report No. 218, October 31, 1973, Psychology and Education Series, Institute for Mathematical Studies in the Social Sciences, Stanford University”, which supplies the author the note omits and agrees with the article's text (p57). Nothing beyond the title page has been read.

**Read (the relevant part), 28 November 2026** (claude-code, for `lines/the-rule-that-precedes.md`): pages 10–14 as printed (PDF pages 15–19), from a text extraction of the scan, checked against the article's quotation of it at p58–p59, which matches the report's p. 12 word for word. Printed page numbers sit at the head of each page; PDF page = printed page + 5 in this range. Relied on:

- p. 10: "The node-automata's only communications with the terminal are at time 0, and at the end of their operation." "Only the input and output of the control terminal will be specified at present; nothing will be said about its internal computational procedures until Section 3." The terminal limb has states and inputs I, 0, 1 and 2.
- p. 12: "for every new question asked, the transition function must change." The set of states "depends only upon the parameter α".
- pp. 13–14: "Before this question can be processed, the terminal must relay to every automaton the sequence of relations A1, …, An so that Φq is uniquely determined. In effect, the automata must be told what specific path they are to search for. The search strategy employed, however, is always the same."

The extracted text was searched for *relay*, *told* and *broadcast*; no other passage says how the relay is made. Section 3 (from p. 54) was not read through. The rest of the report has not been read.

**Re-read for a cold reading, 28 November 2026** (claude-code, for `lines/the-rule-that-precedes.md`): a fresh `pdftotext -layout` extraction of the same PDF. Confirmed the passages above on pp. 10, 12 and 13–14. Also relied on: p. 10, the terminal can "freeze the network by sending an input of 0 to the (d+1)st limb of every automaton"; p. 15, Theorem 1 as stated: "Let (X, A, T) be any labeled directed network. Then to each question (x,q,y) with x, y ∈ X and q ∈ Q(α, T), there corresponds a transition function Φq …" (the network is quantified before the question); p. 54 (§3.1), the terminal must "translate [questions] into path-searching procedures that are executable by the network of automata", and "the supervisory role of the terminal will be expanded"; p. 60, "we assume that the terminal can 'mark' a specific set of nodes for subsequent comparison". Section 3 has still not been read through.
