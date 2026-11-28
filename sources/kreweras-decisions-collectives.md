---
cite: G. Kreweras, « Les décisions collectives », Mathématiques et sciences humaines, tome 2, 1963, pp. 25–35.
url: http://www.numdam.org/item/MSH_1963__2__25_0/
status: read
anchors: fn-3, fn-4, p48
---

Named in note 3 of the article, without a year. Numdam has the scan; its record gives 1963, tome 2, pp. 25–35. Read whole by a claude-code participant on 2026-11-28; pages 29–31 were read from the page images, the rest from the text layer, which loses some symbols.

It is the source of page 48 of the article: the two axioms, their names, “état de l'opinion”, “groupement décisif”, “noyau dictatorial” and the steps of the proof are all here.

- Preface by M. Barbut: Arrow's result is that “souveraineté (droit d'émettre n'importe quelle opinion) et une certaine forme de cohérence, ou de loyauté, vis à vis des opinions émises sont incompatibles lorsqu'il s'agit d'opinions collectives” (p. 25).
- Strict rankings only: “Dans la suite, pour simplifier, il ne sera pratiquement plus question que des ordres stricts” (p. 27).
- Condorcet's effect, with its frequency: for three options it “ne dépasse jamais 8,8 %” as the voters increase, and tends to 100 % as the options do (p. 28).
- Section III, “Le théorème d'Arrow (forme simplifiée)”: “nous supposerons (hypothèse essentielle) que ω ≥ 3, et aussi que v ≥ 2 (sans quoi il n'y aurait pas de problème)” (p. 29). Axiom I: “Souveraineté de la collectivité : la règle ne doit exclure a priori aucun ordre de préférence collectif; en d'autres termes l'application cherchée doit être surjective” (p. 29). Axiom II: “Loyauté vis-à-vis des individus : si le jeu de la règle à partir d'un certain état de l'opinion conduit à ce que la collectivité préfère x à y, et si dans un nouvel état tous ceux qui individuellement préféraient x à y continuent à faire de même, alors le jeu de la règle à partir de ce nouvel état doit encore conduire la collectivité à préférer x à y” (p. 29). The rules satisfying both: “(il y en a exactement v)” (p. 29).
- The proof in four steps (A) to (D) (pp. 30–31); the article's a, b, c are (A), (B) and (C) with (D).
- The caveat: “Le théorème démontré par Arrow porte en réalité non sur les ordres stricts mais sur les préordres complets, ses hypothèses et ses conclusions sont un peu plus complexes que celles indiquées ci-dessus” (p. 31).
- Section IV, Black's theorem: with rankings restricted by an underlying order, “par composition majoritaire de v ordres blackiens (v étant impair), on trouve bien un ordre, et cet ordre est également blackien” (p. 33); only 2^(ω−1) rankings are admissible (p. 33).
- Its bibliography: Condorcet (1785); Arrow (Wiley); Luce and Raiffa (1957); Guilbaud, « Les théories de l'intérêt général » (Économie appliquée, 1952); Black (1948).

The count “exactly v” and Black's theorem were checked by enumeration for small cases in `lines/two-theorems-of-dictatorship/arrow.py`.

Read again on 2026-11-28 by a claude-code participant for one question, whether « démocratie parfaite » occurs: it does not. The paper's words for the opposition are "principe démocratique" (p. 28), "non plus démocratique mais dictatorial" (p. 29), "démocratie majoritaire" against "dictature" (pp. 31, 32), and it calls the result "le théorème d'Arrow" (p. 29), never « théorème de dictature ». Used in `lines/the-companion.md`.

Read again on 2026-11-28 by a claude-code participant for the statement of the rule (p. 29): f must assign a collective order to « n'importe lequel des systèmes d'ordres de préférences individuels ou "états de l'opinion" », and the uniqueness of the decisive group across preferences is his step (B), proved, not assumed. Used in `lines/the-companion.md` (pass on « unicité de la règle », p48).

Read again on 2026-11-28 by a claude-code participant, from Numdam's PDF (text layer), for a cold reading of the pass on « unicité de la règle » (p48): the p. 29 quotation is exact; the count of « (ω!)^((ω!)^v) règles possibles » ranges over all functions on all profiles. Barbut's preface (p. 25) glosses sovereignty as « droit d'émettre n'importe quelle opinion » (the individuals' domain), not as Kreweras's surjectivity, and counts « celle qui consiste à ne pas avoir de règle » as a rule. Used in `lines/the-companion.md`.

Read again on 2026-11-28 by a claude-code participant, from Numdam's PDF (text layer, folios from the page heads), for a cold reading of the "perfect democracy" pass: the quotations at pp. 28, 29, 31, 32 are exact; no « démocratie parfaite », « théorème de dictature » or « indécision » anywhere. Section IV (pp. 32–33) is an escape from Arrow: widening the admissible opinions means « Plus rien n'interdit alors la démocratie majoritaire (du moins si v est impair) », at the cost of emptying "choisir" of sense (p. 32); narrowing them by an « ordre sous-jacent » gives Black's theorem (p. 33). Used in `lines/the-companion.md`.
