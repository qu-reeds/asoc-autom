---
title: Notes on the translation, and on the original's own slips
status: open
priority: 2
anchors: p50, p52, p53, p59, p60, fn-1, fn-15
needs: french
needs_owner: 
---

## Question

Where does the English depart from the French, on purpose or not, and where is the French itself inconsistent?

## Why it matters

The translation is what the companion accompanies. A reader who checks it against the original should find the
choices recorded, and the translator should hear of any slip. The texts here are byte-exact: nothing is changed
in `texts/`; findings are listed here for the owner to carry upstream.

## Leads

- Recalled, not checked: in Berge's vocabulary (fn-17), a *chaîne* is a sequence of edges that may repeat vertices, a *chaîne élémentaire* one that does not, and a *circuit* is a directed cycle as against an undirected *cycle*. If so, "path" for *chaîne* on p53 and "cycle" for *circuit* on p50 each change the mathematics slightly (see the pass of 2026-11-28). Needs Berge, *Graphes et hypergraphes*, in hand.
- Recalled, not checked: that Rosenstiehl's paper in the *ICC Bulletin* 5 is of 1966, which would justify the translator's choice of the main text's date over the note's (fn-15). `sources/rosenstiehl-1966.md` is not yet located.

## Where it stands

All four leads the line opened with were checked against `texts/automate-asocial/original.md` and `translation.md` and hold (pass of 2026-11-28). The original miscounts three times in the same way, announcing two and giving three (p50–p51, p52–p53, p53), and the translation reproduces each miscount rather than mending it, which is the right policy for a faithful translation but should be stated. The translator's handling of the notes is uneven: two corrections are flagged in brackets (fn-1, fn-15), at least four are silent (fn-1's added year, fn-3, fn-9, fn-15's surname) and one silent correction is in the mathematics (p59). On terms, *circuit* (p50) becomes "cycle", and *chaîne circulaire* (p57) becomes "circular walk" while the circle it refers back to (p55) is a *cercle*; both bear on the mathematics and are recorded for the owner below. Thread 2 is begun, not finished.

## Threads

- [x] Every inconsistency of number or structure in the original, with its page. (Three found, pass of 2026-11-28; a fresh read of the whole French for others would be a new thread, below.)
- [ ] Translation choices that affect the mathematics or a term a reader would search for, with the French beside them. Begun: *circuit*, *chaîne*, *chaîne circulaire*, *valence*, *patte*, *rétrocession* counted; *acentré* and its family not yet compared occurrence by occurrence (27 French forms against 23 English).
- [ ] Anything that reads as a slip in the English, for the owner. None found in the passages read (p50–p55, p57, p59–p60, all notes).
- [ ] Decide, for the owner, a single policy for the notes: either flag every correction in brackets or none. The list of silent ones is in the pass of 2026-11-28.
- [ ] Check fn-1's year (1971) and fn-15's (1966) against the sources themselves (`sources/wilf-1971.md`, `sources/rosenstiehl-1966.md`).
- [ ] A cold reading of the whole French text for further miscounts and slips, outside the pages this pass read.
- [ ] p52 gives its dates in the order 1966, 1967, 1966 and does not name the author of the first 1966 solution; whether that solution is correctly dated and whose it is belongs with `lines/why-the-firing-squad.md` or `lines/what-the-victory-assumes.md`.

## Passes

### 2026-11-28 | claude-code | pass

This pass took the line's four leads and checked each against the two texts, `texts/automate-asocial/original.md` (French) and `translation.md` (English), reading p50–p55, p57, p59–p60 and every note in both. Quotations are from those files; where a line number in the file is given, it is to help the next reader find the place, the anchor is the citation.

**1. Three miscounts in the original, each reproduced in the English.** All three are of the same shape: a number is announced and one more item follows.

- p50–p51: «&nbsp;diffère d'une circulation hiérarchique à un double titre&nbsp;:» is followed by three bullets (the graph need not be a tree; each line is bilateral; the individuals are *all* interchangeable). The English: "differs from hierarchical circulation in two respects:", followed by the same three.
- p52–p53: «&nbsp;Remarquons deux choses au sujet du problème acentré du Firing Squad&nbsp;:» is followed by items I, II and III. The English: "Let us make two observations", followed by I, II, III.
- p53: «&nbsp;les automates observeront les deux règles suivantes&nbsp;:» is followed by *a*), *b*) and *c*). The English: "the following two rules", followed by *a*), *b*), *c*).

A reading, offered as no more than that: in the third case the slip may be one of classification rather than counting. Rules *a* and *b* say where emitters arise; *c* is the condition for firing, of another kind. The parallel rules for the circle on p55 are introduced as «&nbsp;les règles suivantes&nbsp;», with no number, and are also three (*a′*, *b′*, *c′*), *c′* again the firing condition. In the first case the sentence that follows the list, «&nbsp;la différence première … provient du fait que l'on autorise des graphes autres que les arbres&nbsp;» (p51), singles out the first bullet, so the authors may have counted the graph as one respect and the two properties of its use (bilateral lines, interchangeable individuals) as the other. Neither reading is supported by anything in the text beyond these juxtapositions; the second case, I, II, III, has no such explanation that I can see.

Observed: the translation keeps the miscounts. That is consistent with a translation that does not improve its original, but nothing in the translation says it is deliberate, and the notes show the translator does correct elsewhere (point 2). For the owner: either a bracketed "[sic: three follow]" at each, or a sentence in the translator's preface saying that such slips are kept.

**2. Corrections in the notes: two flagged, four silent.** The lead said the translator corrected fn-1 and fn-15 and said so. That holds, and there is more.

- fn-1, flagged: the original prints «&nbsp;J.-A. Welsh&nbsp;», the English "D. J. A. Welsh (ed.)" with "[Tr.: the original prints “J.-A. Welsh”.]". Silent in the same note: the English adds the year "1971", which the original does not give, splits the original's run-together «&nbsp;*the Friendship Theorem in Combinatorial Mathematics and its Applications*&nbsp;» into a chapter title and a book title, and adds "in".
- fn-15, flagged: the original's «&nbsp;1960&nbsp;» becomes "1966", with "[Tr.: the original prints “1960”; the main text gives 1966.]". Silent in the same note: the original's «&nbsp;Rosentiehl P.&nbsp;» becomes "P. Rosenstiehl".
- fn-3, silent: «&nbsp;Gauthiers-Villars&nbsp;» becomes "Gauthier-Villars".
- fn-9, silent: «&nbsp;*Stabilité struturelle*&nbsp;» becomes "*Stabilité structurelle*".
- fn-21, silent and an expansion rather than a correction: «&nbsp;dans ce volume&nbsp;» becomes "in the same issue of *Communications*".

The fn-15 correction rests on the main text (p52: «&nbsp;en 1966 l'un des auteurs&nbsp;»), not on the paper itself, which nobody here has yet located (`sources/rosenstiehl-1966.md`, status not located). That the main text is right and the note wrong is likely but not checked; it is a Lead above.

fn-19 has no author in either language. Whose report it is (the line `a-society-of-words` and `sources/fiksel-1973.md` may know) is not a translation question, but a reader of the English meets a bare title.

**3. A silent correction in the mathematics, p59.** The original reads «&nbsp;un triplet $`(x, q, y)`$ où $`x, y, \in \mathrm{X}`$&nbsp;», with a stray comma before the membership sign; the English reads "$`x, y \in \mathrm{X}`$". Harmless, but it is a change to a formula and is not flagged.

**4. The set of states, p59 and p60.** The lead holds exactly. On p59 the original writes «&nbsp;L'ensemble des états d'une patte est $`\mathrm{E}_o = \{w, \mathrm{I}, 1_1, \ldots\}`$&nbsp;» with a letter o; on p60, «&nbsp;l'ensemble d'états $`\mathrm{E}_0`$ ne dépend que de $`\alpha`$&nbsp;» with a zero. The English keeps both forms as they are. Since the same set is meant (p60 refers back to it), one of the two is a slip in the original or in its transcription into these files, and which one cannot be told from the files: the printed page would settle it. For the owner: keep both and flag, or unify on one; I would unify on $`\mathrm{E}_0`$ only after seeing the print.

**5. Terms that bear on the mathematics (thread 2, begun).** Counts are of word forms in the two files.

- *patte* (33) and "limb" (33); *valence* (4) and "degree" (4); *rétrocession* (1) and "backtracking" (1). One for one.
- *circuit* (3) and "cycle" (3), "circuit" (0). On p50, «&nbsp;interdire toute possibilité de circuit&nbsp;» becomes "to exclude any possibility of a cycle"; on p55, «&nbsp;circuit hamiltonien&nbsp;» becomes "Hamiltonian cycle". The second is standard English usage. The first may lose something: the passage is about authority flowing down a hierarchy, a directed relation, and in French graph theory *circuit* is commonly the directed notion (a Lead above, unchecked). "Directed cycle", or keeping "circuit", would preserve that.
- *chaîne* (15) becomes "path" (26 occurrences in all) or "walk" (7). On p53, «&nbsp;la longueur de la plus courte chaîne de $`x`$ à l'initiateur&nbsp;» becomes "the length of the shortest path": correct, since a shortest walk is a path. On p57, «&nbsp;chaîne circulaire&nbsp;» becomes "circular walk": also correct, since the tour of a tree in fig. 7 passes some vertices more than once, and the French says so («&nbsp;passant au moins une fois par tous les sommets&nbsp;»).
- An observation that the translation makes visible rather than causes: p57 says «&nbsp;le problème du Firing Squad a été résolu ci-dessus pour une chaîne circulaire à initiateur quelconque&nbsp;», but what was solved above (p55) was «&nbsp;un cercle de n automates&nbsp;», a cycle on which each automaton occupies one place. On a circular walk round a tree an automaton occupies several places at once. The step from one to the other is what the «&nbsp;empilement&nbsp;» of automata on p57 is presumably for, but the sentence itself treats the two as the same object. That is a question for `lines/from-the-line-to-any-graph.md`, which is held as I write, and is recorded here so its holder can find it.
- Typography only: p55's «&nbsp;*cercle de n automates*&nbsp;» sets n as plain italic text, the English as mathematics ($`n`$).

**6. Not a slip of number, but noted.** p52 gives three dates in the order 1966 («&nbsp;une solution très complexe mais finie&nbsp;», no author named), 1967 (Balzer, fn-14), 1966 (one of the authors, fn-15). The English keeps the order. Whether the first date and the unnamed solution are right is a historical question, left as a thread.

**What remains.** The acentric family of words occurrence by occurrence; the rest of the French read cold for further miscounts; the printed page for p59–p60; the two dated sources. All are under Threads.

