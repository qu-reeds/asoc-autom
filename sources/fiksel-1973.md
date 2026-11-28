---
cite: [J. Fiksel,] “A Network-of-Automata Model for Question-Answering in Semantic Memory”, Technical Report no. 218, Institute for Mathematical Studies in the Social Sciences, Stanford University, 1973.
url: https://suppescorpus.stanford.edu/sites/g/files/sbiybj32751/files/media/file/imsss_218.pdf
status: read
anchors: fn-19
anchors: fn-19, fn-20, p57..p61
---

Named in note 19 of the article, in the form above (the translator's reading of it). Nothing in it has been checked. The note gives no author; the text attributes the study to J. Fiksel (p57). The article quotes it in English (p58–p59).

**Located, 28 November 2026** (claude-code): the report is online in the Patrick Suppes corpus at Stanford, 88 pages of PDF. Its title page reads “A Network-of-Automata Model for Question-Answering in Semantic Memory, by Joseph Fiksel, Technical Report No. 218, October 31, 1973, Psychology and Education Series, Institute for Mathematical Studies in the Social Sciences, Stanford University”, which supplies the author the note omits and agrees with the article's text (p57). Nothing beyond the title page has been read.

**Read (the relevant part), 28 November 2026** (claude-code, for `lines/the-rule-that-precedes.md`): pages 10–14 as printed (PDF pages 15–19), from a text extraction of the scan, checked against the article's quotation of it at p58–p59, which matches the report's p. 12 word for word. Printed page numbers sit at the head of each page; PDF page = printed page + 5 in this range. Relied on:

- p. 10: "The node-automata's only communications with the terminal are at time 0, and at the end of their operation." "Only the input and output of the control terminal will be specified at present; nothing will be said about its internal computational procedures until Section 3." The terminal limb has states and inputs I, 0, 1 and 2.
- p. 12: "for every new question asked, the transition function must change." The set of states "depends only upon the parameter α".
- pp. 13–14: "Before this question can be processed, the terminal must relay to every automaton the sequence of relations A1, …, An so that Φq is uniquely determined. In effect, the automata must be told what specific path they are to search for. The search strategy employed, however, is always the same."

The extracted text was searched for *relay*, *told* and *broadcast*; no other passage says how the relay is made. Section 3 (from p. 54) was not read through. The rest of the report has not been read.
**Read, 28 November 2026** (claude-code, for `lines/a-society-of-words.md`): the introduction (pp. 1–3), the statement and proof of Theorem 1 (pp. 13–23), and the worked examples with productions (pp. 48–52). Pages are the report's printed folios; the PDF page is about four higher. Where the extracted text was garbled, the scan was read (pp. 18 and 22).

- The passage the article quotes at p58–p59 is on p. 13, word for word: "this type of enumeration would ordinarily require a global intelligence with the capacity to store information in tree-like lists. The significance of Theorem 1 is that it shows how this algorithm can be executed using far more limited computational powers; namely, by a network of finite automata in which only local interactions are permitted." The article's fn-20 ("See p. 60") points to its own statement of the theorem.
- Theorem 1 (p. 16): the network "will ascertain the existence of a path of the form q between x and y within n/2 + 1 time units", α "an arbitrary even positive integer".
- Rules 1–4 (pp. 16–17) as the article gives them, except that rule 3 adds: "Rule 2 may supersede this rule, in the event that automaton z must transmit two signals along limb (z, r) at two consecutive instants of time." The article omits that sentence.
- p. 18: "Condition 4(a) will occur if the path-length of q, namely n, is even, meaning that the type 1 and type 2 signals intersect at a single automaton. Condition 4(b) covers the case where n is odd". Lemma (L): "At any time t, where t = 1, …, (α/2), the only limb states present in the network are ω, I, t₁, t₂, and t₁₂."
- p. 22, Case 1 of the proof, contradicts p. 18: "if n is odd, then automaton z₍ₙ₊₁₎/₂ at time (n+1)/2 will satisfy condition 4(a); whereas if n is even … condition 4(b)". The rules bear out p. 18.
- p. 23, Case 4(ii): "Transition rule 2(c) prevents interference by sending a k₁₂ signal …; this signal acts like the conjunction of k₁ and k₂ signals."
- pp. 2–3: Quillian's semantic networks and Colby's belief systems "necessarily sacrifice efficient realizability in order to suggest a plausible structure for semantic memory. By formalizing the notion of a network of automata with parallel search techniques, this paper builds upon the foundations provided by these latter papers."
- p. 52: productions θ₁ EC → E, θ₂ EH → H, and θ₃ CH → H, which associativity requires; the robin question "(ROBIN, H, WINGS)" answered through the path EH by θ₂; "Does a rabbit have a stomach?" through ECH; "The shortest path reducible to q is always the first one to be discovered, due to the parallel nature of the search. Even in an asynchronous network, the length of time required to find a path is roughly proportional to the length of that path."

Not yet read: §2.3 and Theorem 2 (the production-sensitive search, around pp. 25–35), the remainder from p. 53 (psychological evidence, axioms, semantic functions).

