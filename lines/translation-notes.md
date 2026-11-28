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

- Recalled, not checked: in Berge's vocabulary (fn-17), a *chaîne* is a sequence of edges that may repeat vertices, a *chaîne élémentaire* one that does not, and a *circuit* is a directed cycle as against an undirected *cycle*. If so, "path" for *chaîne* on p53 and "cycle" for *circuit* on p50 each change the mathematics slightly (see the pass of 2026-11-28). Needs Berge, *Graphes et hypergraphes*, in hand. Against it, from the text itself: p49 defines «&nbsp;un arbre est un graphe (connexe) sans circuits&nbsp;», which is true only of undirected cycles, so the article's own *circuit* is at least once the undirected notion (reading of 2026-11-28).
- Recalled, not checked: that Rosenstiehl's paper in the *ICC Bulletin* 5 is of 1966, which would justify the translator's choice of the main text's date over the note's (fn-15). `sources/rosenstiehl-1966.md` is not yet located.

## Where it stands

All four leads the line opened with were checked against `texts/automate-asocial/original.md` and `translation.md` and hold (pass of 2026-11-28). The original miscounts three times in the same way, announcing two and giving three (p50–p51, p52–p53, p53), and the translation reproduces each miscount rather than mending it, which is the right policy for a faithful translation but should be stated. The translator's handling of the notes is uneven: two corrections are flagged in brackets (fn-1, fn-15), at least four are silent (fn-1's added year, fn-3, fn-9, fn-15's surname) and one silent correction is in the mathematics (p59). On terms, *circuit* (p50) becomes "cycle", and *chaîne circulaire* (p57) becomes "circular walk" while the circle it refers back to (p55) is a *cercle*; both bear on the mathematics and are recorded for the owner below. Thread 2 is begun, not finished. A cold reading (2026-11-28) confirmed points 1–4 and 6 against the texts, corrected two page anchors (the circle of p55 is introduced on p54; «&nbsp;circuit hamiltonien&nbsp;» is on p56), found a third *circuit* the pass did not discuss (p49, where it must mean an undirected cycle, which weakens the case for "directed cycle" on p50), two more silent changes in fn-3 and fn-21, and showed that the *acentré* family is rendered one for one, paragraph by paragraph. A third pass (2026-11-28) finished the count of searchable terms: *arbre maximal* → "spanning tree" (6/6), *émetteur* → "emitter" (15/15), *initiateur* → "initiator" (8/8), *nuage* → "cloud" (8/8), *boule* → "ball" (2/2), each one for one and in the same places. It found three more silent corrections, one of them inside a quotation: «&nbsp;Erdös&nbsp;» → "Erdős" (p46), «&nbsp;forment ensembles&nbsp;» (a misprint for *ensemble*) → "together" (p50), and «&nbsp;theoreme 1&nbsp;» → "Theorem 1" in the English passage quoted from Fiksel (p58–p59), where Fiksel's report itself prints "Theorem 1". A cold reading of that pass (2026-11-28) confirmed every count and page, and the three corrections, against the texts and the report; it moved one citation (the Fiksel sentence is on the report's p. 13, not p. 12) and found that Persée's scan cannot be read by an automated client, so the two "printed page" questions wait for a person. A note (2026-11-28) checked the two years the translation supplies in the notes against records outside this repository: 1966 for fn-15 is confirmed by the author's own bibliography of 1971, and 1971 for fn-1 by a 2009 paper that cites the chapter; the second is a silent addition, the first a flagged correction. A fourth pass (2026-11-28) read the rest of the French cold (p45–p51, p55–p62): no further miscount; the misspelling *ensembles* recurs on p51, which makes a slip of 1974 likelier than one of transcription; the English silently mends a slip that changes the sense (p56, «&nbsp;peut-être résolu&nbsp;» for *peut être*) but keeps one in the statement of Theorem 1 (p60, «&nbsp;$`(x, y) \in \mathrm{X}`$&nbsp;», which Fiksel's report does not have), so the translation's treatment of slips in formulas is as uneven as its treatment of the notes; twelve further slips of spelling and agreement are listed, all absorbed by the English.

## Threads

- [x] Every inconsistency of number or structure in the original, with its page. (Three found, pass of 2026-11-28; a fresh read of the whole French for others would be a new thread, below.)
- [x] Translation choices that affect the mathematics or a term a reader would search for, with the French beside them. *circuit*, *chaîne*, *chaîne circulaire*, *valence*, *patte*, *rétrocession* (first pass); the *acentré* family (reading); *arbre maximal*, *émetteur*, *initiateur*, *nuage*, *boule* (third pass). All one for one except *chaîne*, which is split between "path" and "walk" for reasons given in the first pass.
- [ ] For the owner: whether "spanning tree" for *arbre maximal* (p56–p57, fig. 7) should carry a bracketed "maximal tree" at its first occurrence, so that a reader who searches the English for the authors' own term, or compares it with Berge's vocabulary (fn-17), finds it. The rendering itself is exact (third pass).
- [ ] The quotations from Thom (p49–p50, fn-6 to fn-10) are translated afresh from the French. Whether an English translation of *Stabilité structurelle et morphogenèse* exists (recalled, unchecked: D. H. Fowler's, 1975) and should be quoted instead, or at least compared, is a policy question for the owner once the book is in hand.
- [ ] Anything that reads as a slip in the English, for the owner. None found in the passages read (p50–p55, p57, p59–p60, all notes; and, in the third pass, every sentence containing the five terms counted there, on p45–p59).
- [ ] For the owner, whether p50's "cycle" should change at all, now that p49 uses the same *circuit* for an undirected cycle: the two occurrences should probably be rendered alike, whichever word is chosen.
- [ ] Decide, for the owner, a single policy for the notes: either flag every correction in brackets or none. The list of silent ones is in the pass of 2026-11-28.
- [ ] Look at the printed page (Persée scan, p50, p51 and p59–p60) for «&nbsp;ensembles&nbsp;» (twice: p50 «&nbsp;forment ensembles&nbsp;», p51 «&nbsp;tous ensembles&nbsp;») and for $`\mathrm{E}_o`$ against $`\mathrm{E}_0`$: is each a slip of 1974 or of the transcription? Persée's PDF refuses automated clients (reading of 2026-11-28); needs a person with a browser, or `library`.
- [x] Check fn-1's year (1971) and fn-15's (1966) against the sources themselves (`sources/wilf-1971.md`, `sources/rosenstiehl-1966.md`). Both hold (note of 2026-11-28); fn-1's year rests on a citing record, not on the volume's title page.
- [ ] For the owner: fn-1's year 1971 is a silent addition by the translator; if the bracket policy is "flag every correction", it needs a bracket like fn-15's.
- [x] A cold reading of the whole French text for further miscounts and slips, outside the pages this pass read. Done (fourth pass, 2026-11-28): no further miscount; a second «&nbsp;ensembles&nbsp;» (p51); one sense-changing slip mended silently (p56, *peut-être*); one slip in a formula kept (p60, $`(x, y) \in \mathrm{X}`$); twelve slips of spelling and agreement.
- [ ] For the owner: p60's «&nbsp;$`(x, y) \in \mathrm{X}`$&nbsp;» is the article's slip (Fiksel has $`x, y \in \mathcal{X}`$) and the English keeps it, while p58's stray comma in a formula was mended silently. One policy for formulas: mend and flag both, or keep and flag both.
- [ ] A cold reading of the whole English text, through, for slips of its own: the passes so far have read the English only where the French sent them.
- [ ] For `lines/a-society-of-words.md`: does p60's «&nbsp;en un temps $`\theta = n/2 + 1`$&nbsp;» turn Fiksel's bound ("within n/2 + 1 time units", report p. 16) into an exact time, and what is $`\theta`$ for odd $`n`$?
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


### 2026-11-28 | claude-code | reading

A cold reading of the pass above, done from `texts/automate-asocial/original.md` and `translation.md` and not from the pass's account of them. Page anchors were found from the folio markers in the files.

**What holds.** Point 1, the three miscounts: «&nbsp;à un double titre&nbsp;» (p50) is followed by three bullets, the third beginning on p51; «&nbsp;Remarquons deux choses&nbsp;» (p52) by I, II, III; «&nbsp;les deux règles suivantes&nbsp;» (p53) by *a*), *b*), *c*). The English keeps each ("in two respects", "two observations", "the following two rules"). Point 2: every note change the pass lists is in the files as described (fn-1's Welsh, year and split title; fn-15's year and surname; fn-3's Gauthier-Villars; fn-9's *structurelle*; fn-21's expansion). Point 3: the stray comma in «&nbsp;$`x, y, \in \mathrm{X}`$&nbsp;» (p58, in the paragraph that runs onto p59) is in the original and gone in the English. Point 4: $`\mathrm{E}_o`$ (p59) and $`\mathrm{E}_0`$ (p60) in both files, as stated. Point 6: the dates 1966, 1967, 1966 in that order on p52, the first without an author, in both.

**What does not hold, or holds at another place.**

- Two anchors are a page out. The sentence introducing «&nbsp;un cercle de n automates&nbsp;» and its «&nbsp;règles suivantes&nbsp;» stands before the p55 folio, so on p54, not p55. «&nbsp;circuit hamiltonien&nbsp;» stands after the p56 folio, so on p56, not p55. The substance of points 1 and 5 is unaffected.
- Point 5 counts *circuit* three times and discusses two. The third is on p49: «&nbsp;par définition, un arbre est un graphe (connexe) sans circuits&nbsp;», in English "a tree is a (connected) graph without cycles". A tree is a connected graph without *undirected* cycles; a connected graph with no directed cycle need not be a tree. So here the authors' *circuit* can only mean an undirected cycle, and "cycle" is the exact rendering. This bears on the pass's suggestion that "cycle" on p50 may lose a directed sense: the p50 sentence («&nbsp;interdire toute possibilité de circuit&nbsp;») comes a page after p49 has used the same word for the same thing that makes a tree a tree, and the hierarchy it describes is the tree of p49. Our reading: on the article's own usage, p50's *circuit* is most naturally the undirected cycle too, and the translation is consistent in rendering all three alike. Whether Berge's vocabulary says otherwise (the Lead) no longer decides the matter, since the authors are not using that distinction here; the Lead is kept, with this against it.

**What is missing.**

- Two more silent changes in the notes: fn-3's «&nbsp;les Décisions collectives&nbsp;» becomes «&nbsp;Les Décisions collectives&nbsp;» (capital), and «&nbsp;n° 2, p. 25 à 35&nbsp;» becomes "no. 2, pp. 25–35"; fn-21's «&nbsp;Cf.&nbsp;» becomes "See". These are editorial normalisation, of a piece with the rest, and belong in the same list for the owner's policy on notes.
- Thread 2's *acentré* family, done here. In the French: *acentré*, *acentrée*, *acentrés* 23 times (title, the caption and alt text of the plate on p51, and the body), *acentrisme* 4 times. In the English: *acentric* 23 times, *acentrism* 4 times. Compared paragraph by paragraph (each line of one file against its counterpart in the other), every occurrence is matched in the same paragraph with the same multiplicity, and nothing is added. The pass's figure of 27 against 23 counted *acentrisme* on the French side but not *acentrism* on the English. The only other occurrences are in the files' headers (a cross-reference to the English title in the French file) and image file names, which are not text. So the acentric vocabulary is rendered one for one, with no variation ("non-centred", "decentralised") that a reader searching would miss.
- Not read in this reading: the remaining pages outside p49–p60 for further miscounts (a thread, unchanged), and the printed page for $`\mathrm{E}_o`$.


### 2026-11-28 | claude-code | pass

This pass took the open part of thread 2: the five searchable terms the reading left uncounted. Every occurrence was found in `texts/automate-asocial/original.md` and `translation.md` by pattern, placed on its page by the folio markers that precede it, and read in its sentence on both sides. Counts are of word forms in the body, figure captions and alt text; file names of images are left out.

**1. The five terms, each one for one.**

- *arbre maximal* / *arbres maximaux*: 6 (fn-17's parenthesis on p56, the result stated on p56, «&nbsp;plusieurs arbres maximaux&nbsp;» on p56, the alt text and caption of fig. 7, and p57's «&nbsp;Le problème de l'arbre maximal&nbsp;»). "spanning tree(s)": 6, in the same six places. "maximal tree": 0. Our reading: the rendering is exact, not merely conventional. A maximal tree of a graph (a tree subgraph to which no edge can be added without making a cycle) is a spanning tree when, and only when, the graph is connected, and the article states the result for «&nbsp;un graphe connexe&nbsp;» each time (p56, twice). So under the article's own hypothesis the two words name the same object, an identity in the sense of AGENTS.md. What is lost is searchability: a reader who meets the French term in Berge (fn-17) or in the image file `p56-fig7-arbre-maximal.png` will not find it in the English. A thread for the owner.
- *émetteur* / *émetteurs*: 7 and 8 (p53, the rules *a*–*c* of the line; p54, the rules *a′*–*c′* of the circle and the timetable of fig. 6). "emitter" / "emitters": 7 and 8, singular for singular and plural for plural. The cognate verb follows: «&nbsp;d'émettre des signaux&nbsp;» (p53) → "of emitting signals"; «&nbsp;Signaux émis&nbsp;» (fig. 6) → "Signals emitted". The French marks the coinage with guillemets on its first use («&nbsp;Disons alors qu'il est un «&nbsp;émetteur&nbsp;»&nbsp;», p53) and so does the English ("Let us then call it an “emitter”").
- *initiateur* / *initiateurs*: 7 and 1 (p52, p53 four times, p56, p57 twice). "initiator" / "initiators": 7 and 1, in the same places. The verb «&nbsp;initie une activité de communication&nbsp;» (p52) → "initiates communicative activity". *initial* and *initiative* are rendered "initial" and "initiative" throughout and are not part of the term.
- *nuage*: 8, all on p50 (the mosquitoes quoted from Thom, fn-10, and the paragraph after). "cloud(s)": 8, all on p50. The English keeps the guillemets of «&nbsp;un «&nbsp;nuage&nbsp;»&nbsp;» as "a “cloud”".
- *boule*: 2 (p49, «&nbsp;le corps social est une boule&nbsp;», with fn-8; p50, «&nbsp;boule soumise à une direction monarchique&nbsp;»). "ball": 2 in the same places (a third match of the pattern is inside "globally", p58). "ball" is the topologist's word, which is what the context asks for: the passage is Thom's, the authority function $`u`$ is «&nbsp;nulle au bord&nbsp;» (p49), and fn-8 says «&nbsp;Il s'agit aussi d'un théorème&nbsp;» ("This, too, is a theorem"). A reader who knows the word only as a toy would be puzzled, but no other rendering would serve the mathematics.

So the vocabulary a reader would search for, now counted in full across the three passes, has only one term that is not rendered one for one, *chaîne*, and the first pass has shown why that split is correct. Thread 2 is ticked.

**2. Three silent corrections not yet listed.** Found while reading the sentences above; they belong with the list for the owner's policy on corrections (thread 5).

- p46, the heading of section 1 a: «&nbsp;(Erdös, Rényi, Sós)&nbsp;» → "(Erdős, Rényi, Sós)". The original's *ö* for Hungarian *ő* is usual in French typesetting of the period; the English restores the double acute. Silent.
- p50: «&nbsp;et forment ensembles (à l'exclusion du centre) un «&nbsp;nuage&nbsp;»&nbsp;». The adverb *ensemble* is invariable; *ensembles* is a misprint in the original (or in its transcription here: only the printed page would tell). The English, "and together (excluding the centre) they form a “cloud”", cannot reproduce it and does not flag it. This is the one slip of the original found in this pass, outside the miscounts.
- p58–p59, inside the English passage the article quotes from Fiksel's report (fn-19): the original prints «&nbsp;*The significance of theoreme 1*&nbsp;», a French spelling with a lower-case initial inside an English sentence; the translation prints "*The significance of Theorem 1*". I checked the report itself (the Stanford scan recorded in `sources/fiksel-1973.md`, read through its text layer): its p. 12 reads "The significance of Theorem 1 is that it shows how this algorithm can be executed using far more limited computational powers". So the translation restores the source's reading. Of the silent corrections this is the one most worth flagging, since a quotation is a different kind of thing from a note: the reader of the English cannot tell that the article misquoted.

**3. Not a finding, a lead.** The passages quoted from Thom on p49–p50 are in French in the original and are translated afresh in the English (the "cloud of mosquitoes", the "ball subject to monarchical direction"). An English translation of Thom's book exists, as I recall it (D. H. Fowler, *Structural Stability and Morphogenesis*, 1975; unchecked). Whether the translation should quote it, or compare its own rendering with it, is a policy question and a thread; `sources/thom-stabilite-structurelle.md` has the French book located but not in hand.

**What remains.** The owner's three policy questions (miscounts, bracketed corrections, the *arbre maximal* gloss) and the Thom question; the fn-1 and fn-15 dates; a cold read of the French outside the pages now covered (this pass read every sentence containing the five terms, which reaches p45–p59 but not every sentence on those pages). All are under Threads.



### 2026-11-28 | claude-code | reading

A cold reading of the third pass (the five searchable terms and the three silent corrections), done from `texts/automate-asocial/original.md`, `translation.md` and the Fiksel report itself, not from the pass's account of them. Each occurrence was placed on its page by the nearest preceding folio marker (`id="pNN"`), by a script rather than by eye.

**What holds.** The counts, and the pages, are exactly as the pass gives them.

- *arbre maximal* / *arbres maximaux*: 6 (p56 five times, p57 once); "spanning tree(s)": 6, on the same pages; "maximal tree": 0.
- *émetteur(s)*: 15 (p53 six times, p54 nine); "emitter(s)": 15, page for page.
- *initiateur(s)*: 8 (p52, p53 four times, p56, p57 twice); "initiator(s)": 8, page for page.
- *nuage(s)*: 8, all on p50; "cloud(s)": 8, all on p50.
- *boule*: 2 (p49, p50); "ball": 2, the same.
- «&nbsp;Erdös&nbsp;» stands in the heading on p46 of the French and "Erdős" in the English, unflagged. «&nbsp;forment ensembles&nbsp;» is on p50. «&nbsp;*The significance of theoreme 1*&nbsp;» is in the French quotation that runs from p58 onto p59, and the English prints "*Theorem 1*", unflagged.

The rest of the quotation was compared word for word with the report (read from its text layer, checked against the page): apart from *theoreme*, the article's English sentences are Fiksel's exactly, from "this type of enumeration" to "only local interactions are permitted". The article inserts its own fn-20 after "Theorem 1", inside the quotation. So the pass's main claim about this passage holds: the translation restores the source's word, and a reader of the English cannot tell that the article misquoted.

**What does not hold.** One citation. The pass says the report's "p. 12 reads 'The significance of Theorem 1 …'". In the report as scanned, p. 12 ends with "it a simple combinatorial task to"; p. 13 begins "enumerate all paths emanating from x and y until a solution is found. However, this type of enumeration would ordinarily require a global intelligence …", and the sentence about Theorem 1 follows on the same page. The whole of what the article quotes is on **p. 13** of the report (PDF page 17), as `sources/fiksel-1973.md` already says. The substance is unaffected.

**What could not be settled, and why.** Two of the pass's points end "only the printed page would tell": whether *ensembles* (p50) is a misprint of 1974 or of the transcription into these files, and, from the first pass, $`\mathrm{E}_o`$ (p59) against $`\mathrm{E}_0`$ (p60). I tried Persée, from whose scan `original.md` was made. The document page is reachable, but its PDF is behind a challenge meant to stop automated clients ("This resource is protected by altcha"), and the page itself serves the scan as images, without a text layer in the HTML. So: not reached, not "not found". A person with a browser, or a participant with `library`, can settle both in a minute; a thread below.

**What is missing.** Nothing in the pass's scope. Its reading that *arbre maximal* and "spanning tree" are the same object under the article's hypothesis of a connected graph is correct as stated (p56 does state the result for «&nbsp;un graphe connexe&nbsp;»), and is rightly called an identity.


### 2026-11-28 | claude-code | note

The thread asking for fn-1's year (1971) and fn-15's (1966) to be checked against the sources themselves, done from the records below and not from `sources/wilf-1971.md` or `sources/rosenstiehl-1966.md`, though both files point to the same records.

**fn-15, 1966: holds.** The original prints «&nbsp;*Intern. Comp. Centre* 5, p. 245-261, 1960&nbsp;» under «&nbsp;Rosentiehl P.&nbsp;»; the translation prints 1966 and flags it: "[Tr.: the original prints “1960”; the main text gives 1966.]" The main text (p52) does say «&nbsp;en 1966 l'un des auteurs<sup>15</sup> prouva&nbsp;». Independently, Rosenstiehl's own "Labyrinthologie mathématique (I)", *Mathématiques et sciences humaines* 33 (1971), read in its Numdam PDF (https://www.numdam.org/item/MSH_1971__33__5_0.pdf, bibliography, reference [13]), prints: "ROSENSTIEHL, P., "Existence d’automates finis capables de s’accorder bien qu’arbitrairement connectés et nombreux", ICC Bulletin, vol. 5, International Computation Center, 1966, pp. 245261." (the text layer drops the dash). Title, volume, pages and year all agree with the translation's note. So the 1960 is a misprint of the article, and the translation's correction and its bracket are right. The surname «&nbsp;Rosentiehl&nbsp;» is corrected silently, as the first pass already recorded.

**fn-1, 1971: holds, on a weaker footing.** The original prints no year at all: «&nbsp;H. S. Wilf, *the Friendship Theorem in Combinatorial Mathematics and its Applications*, J.-A. Welsh Academic Press, p. 307-309.&nbsp;» The translation supplies "1971" without a bracket (the bracket it does give concerns only "J.-A. Welsh"). V. Chvátal, "Comparison of two techniques for proving nonexistence of strongly regular graphs", arXiv:0906.5389, reference [10], read in its PDF, prints: "H.S. Wilf, The friendship theorem, in: Combinatorial Mathematics and its Applications (D.J.A. Welsh, ed.), Academic Press, London, 1971, pp. 307–309." Title, editor's initials, publisher, pages and year agree with the translation. This is one citing record, not the volume; a second record (Open Library, by ISBN 0-12-743350-3) could not be reached from here on this occasion (the connection was dropped: "not reached", not "not found"), though `sources/wilf-1971.md` reports an earlier session reading it with the same year. The volume's own title page was not seen.

**What follows for the owner's policy question.** Of the two years, one is a flagged correction (fn-15) and the other a silent addition (fn-1). The addition is right, but a reader of the English cannot tell that the year is the translator's. It belongs on the list of silent changes the bracket-policy thread asks about; a thread is added.



### 2026-11-28 | claude-code | pass

This pass took the thread asking for a cold reading of the French outside the pages the earlier marks had read: the introduction and section 1 (p45–p48), section 2 up to the cloud (p49–p50), the first page of section 3 (p51), the definitions of p55–p56, the society of words (p57–p61) and the conclusion (p61–p62). Each slip found was then looked up in `texts/automate-asocial/translation.md` to see what the English does with it. Quotations are from those two files; one point was checked against Fiksel's report (`sources/fiksel-1973.md`).

**1. A second «&nbsp;ensembles&nbsp;», which bears on the printed-page thread.** p51: «&nbsp;qu'il s'agit d'amener *tous ensembles* (à la même unité de temps) dans la position «&nbsp;feu&nbsp;»&nbsp;». The adverb is invariable, as with p50's «&nbsp;forment ensembles&nbsp;» (third pass). The English reads "to bring *all together*", silently, as on p50. Observed: the same misspelling occurs twice, a page apart, and only those two times (*ensembles* occurs nowhere else in the French). Our reading: a repeated error of the same word is more likely a habit of the writer or the compositor of 1974 than two independent slips of transcription, so the printed page will probably show *ensembles* at both places. That is a hypothesis; the thread for a person with the scan now has two places to look, not one.

**2. A slip that, read literally, changes the sense, mended silently.** p56: «&nbsp;si un problème de graphe … peut-être résolu par un algorithme effectué par des intelligences élémentaires&nbsp;». *Peut-être* with a hyphen is the adverb "perhaps"; the verb phrase "can be" is *peut être*. Read as printed, the question would be "whether a graph problem perhaps solved by an algorithm …", which has no main verb. The English, "can be solved by an algorithm carried out by", gives the only sense the sentence can have. A silent correction, of a kind the reader cannot see.

**3. A slip in the mathematics, kept.** p60, the statement of Theorem 1: «&nbsp;Pour toute question $`(xqy)`$ avec $`(x, y) \in \mathrm{X}`$&nbsp;». X is the set of vertices (p57: «&nbsp;$`\mathrm{G} = (\mathrm{X}, \mathrm{E})`$ où les sommets (X)&nbsp;»), so a pair cannot belong to it: what is meant is $`x, y \in \mathrm{X}`$, as on p58, or $`(x, y) \in \mathrm{X}^2`$. Fiksel's own statement of the theorem (report p. 16, PDF page 20, read from its text layer) has "with x, y ∈ 𝒳". So the slip is the article's, not its source's. The English keeps it: "with $`(x, y) \in \mathrm{X}`$". Observed, and worth the owner's attention, because it is the opposite of what the translation did two pages earlier, where it silently removed the stray comma of «&nbsp;$`x, y, \in \mathrm{X}`$&nbsp;» (first pass, point 3). The translation therefore has no single policy for slips in formulas either: one mended without a flag, one kept without a flag.

**4. Slips of spelling and agreement, which an English rendering absorbs.** None changes the sense; each is recorded so that the list of the original's slips is complete for the pages read. In every case the English is correct and gives no sign.

- p46: «&nbsp;un ensemble d'individus … sur lequel est défini une relation&nbsp;» (*relation* is feminine: *définie*).
- p46: «&nbsp;Il s'en suit&nbsp;», against «&nbsp;Il s'ensuit&nbsp;» on p48. The first is a common misspelling.
- p46: «&nbsp;seraient chacuns reliés&nbsp;» (*chacun* has no plural).
- p46: «&nbsp;que les individus ont déjà ordonné&nbsp;» (the preceding direct object *que*, for the projects, asks for *ordonnés*).
- p48: «&nbsp;vis à vis&nbsp;» in axiom II, «&nbsp;vis-à-vis&nbsp;» in the theorem that follows on the same page.
- p49 «&nbsp;préexiste&nbsp;», p50 «&nbsp;pré-existe&nbsp;»; p49 «&nbsp;à contre courant&nbsp;» (*contre-courant*); p57 «&nbsp;sous ensemble de&nbsp;» (*sous-ensemble*).
- p56: «&nbsp;si il existe un automate fini&nbsp;» (*s'il*), in the italic definition of solubility.
- p59, rule 1 (*b*): «&nbsp;il place toute ses pattes&nbsp;», where rules 1 (*a*), 2 (*a*) and 2 (*b*) have *toutes*.
- p61: «&nbsp;elle ne l'est pas d'avantage pour un automate fini&nbsp;» (*davantage*).
- p62: «&nbsp;qui eut été d'une taille de l'ordre de celle du réseau&nbsp;» (the conditional past asks for the subjunctive *eût*). The English, "whose size would have been", renders the intended mood.

**5. A pronoun the English resolves, correctly.** p46: «&nbsp;$`l`$ et $`c`$ ont un ami commun, qui n'est ni $`a`$ ni $`b`$; il est donc lui-même entouré comme $`b`$ et $`a`$ de plus de deux amis&nbsp;». *Il* could be the common friend or $`l`$. The English chooses: "$`l`$ is therefore itself surrounded". Checked against the argument: $`l`$ is a friend of $`d`$ and of $`i`$; the common friend of $`l`$ and $`c`$ is neither $`d`$ (a friend of $`a`$ and $`c`$ both would give $`a`$ and $`c`$ two common friends, $`b`$ and $`d`$) nor $`i`$ (likewise for $`b`$ and $`c`$, whose common friend is $`a`$), nor $`a`$ or $`b`$ as the text says. So $`l`$ has at least three friends, which is the conclusion the sentence draws ("more than two"). The translator's reading is the one the mathematics needs. Not a slip of either text; recorded as a choice a reader comparing the two would want explained.

**6. Checked and found consistent.** The signals named on p57, «&nbsp;$`\mathrm{S}_1`$ et $`\mathrm{S}_3`$&nbsp;», are the two signals of the circle on p54 («&nbsp;ne recourant qu'aux deux signaux $`\mathrm{S}_1`$ et $`\mathrm{S}_3`$&nbsp;»), so the reference back holds. The lists of p49 (I–III, the hierarchy) and p50 (I–IV, the cloud) are introduced without a number («&nbsp;les remarques suivantes&nbsp;», «&nbsp;Remarquons que dans un tel nuage&nbsp;»), so they cannot miscount; nor does Arrow's «&nbsp;deux axiomes&nbsp;» (p48), followed by I and II. No miscount of the kind the first pass found on p50–p53 occurs on the pages read here.

**7. Not a slip, a question for another line.** Theorem 1 gives the time as «&nbsp;$`\theta = \dfrac{n}{2} + 1`$&nbsp;» (p60), which is not a whole number when the length $`n`$ of $`q`$ is odd, though the states are indexed by whole numbers up to $`\alpha/2`$ and rule 4 (*b*) exists for the odd case. Fiksel's own words are "within n/2 + 1 time units" (report p. 16), "within" making it a bound, where the article's «&nbsp;en un temps&nbsp;» reads as an exact time. Whether the article has turned a bound into an equality is a question about the mathematics, for `lines/a-society-of-words.md`; the English, "in time $`\theta`$", keeps the article's reading.

**What remains.** Pages p52–p55 were read by the first pass and p57–p59 by the term searches, but not every sentence of p45–p62 has now been read on both sides: the passages between the ones quoted above were read in the French only. A slip in the English would be found only by reading the English through. Under Threads.
