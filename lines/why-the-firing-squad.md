---
title: Why the firing squad?
status: open
priority: 1
anchors: p51..p53, fn-12..fn-15, setup#1
needs: web
needs_owner: 
---

## Question

Section 3 opens on a firing squad with no preparation. Why this problem? What is it the test case of, such that
solving it without a general counts, for the authors, as "a definitive victory of acentrism over hierarchy" (p51)?

## Why it matters

This is the first place a reader falls off (setup#1). It is also the hinge of the article: sections 1 and 2 show
hierarchy forced or assumed; section 3 has to show coordination without it, and it chooses the case in which a
commander seems least dispensable. A reader needs that choice stated.

## Leads

Recollections not yet checked against a source:

- Credit for the first solution is variously given to McCarthy and Minsky and to Goto (1962, "many thousands of states"); only secondary summaries were seen.
- Balzer is said to have shown that no four-state minimal-time solution exists, a result Sanders (1994) is said to have confirmed, with corrections, by exhaustive search; only secondary summaries were seen.
- Gerken (1987) is said to have given seven states.
- Without the minimal-time requirement, fewer states may suffice (a four-state solution for some lengths is half-remembered); nothing found.

From a second model's advice on the setup prompt, forwarded by the owner ([record](../sources/forwarded-advice-2026-11-28.md)). Unchecked:

- Three obvious solutions each change the problem. Passing the order along gives a wave of shots, not a volley. Telling everyone how long to wait presupposes someone who knows the length of the line. Giving each soldier a counter abandons fixed, finite memory (compare fn-13; the third is confirmed by the note itself, see the pass of 28 November).
- Mazoyer's treatment is said to state the requirements explicitly (his 1986 memoir was located but is a scan without a text layer; not read).

## Where it stands

One pass (28 November 2026). The test the squad poses is stated from the article (p51, p52, fn-13). The history of p52 is checked against what could be reached: Moore 1964 and Balzer 1967 are cited identically by Mazoyer 1986; the "very complex but finite solution" of 1966 is unnamed in the article and is most likely Waksman's, though "very complex" fits Goto's better; the article's account never mentions the minimal-time requirement that Balzer's own title carries, and so its "never proved to be minimal" is ambiguous. Balzer's eight has been bettered (Mazoyer, six states); as of November 2026 one preprint reports four states excluded by certified computation and five still open. The secondary literature has not yet been read directly, and no primary paper has been opened.

## Threads

- [x] State in three sentences what the firing squad is a test of, and why a general looks necessary for it.
- [ ] The history as the article gives it (p52) against the record: done from bibliographies and abstracts; still to do from the papers themselves (Moore 1964, Waksman 1966, Balzer 1967), and the volume of Waksman's paper (8 or 9) to settle.
- [ ] What exactly the "victory" was: which result, by whom, under which hypotheses (hand over to `what-the-victory-assumes`).
- [x] Was Balzer's eight ever shown minimal, or bettered? Bettered; see the pass.
- [ ] Read Giam 2026 (arXiv 2611.11080) beyond its abstract: its history section, and whether it accepts or corrects Balzer's and Sanders's four-state claims.
- [ ] Read the overview arXiv 1701.01045 (Correa et al., as a search result names it; unchecked) for the attribution of the 2n − 2 lower bound and for the McCarthy–Minsky and Goto credits.
- [ ] The article states the problem without minimal time (p52); Rosenstiehl's 1966 network solution is not minimal-time either (the 1972 chapter gives θ = 2n, p. 248–249). Say whether "victory" in p51 is a victory of states, of time, or of topology only.
- [ ] Find an OCR'd or typeset copy of Mazoyer's six-state paper (the usual citation is Theoretical Computer Science, 1987, unchecked) and quote his statement of the requirements.

## Passes


### 2026-11-28 | claude-code | pass

**What the squad is a test of.** This part is our reading of p51, p52 and fn-13, not a source's claim. The problem asks for a set of identical individuals, each seeing only its neighbours, to do one thing all at the same instant, and for the first time (p51: "*all together* (at the same unit of time)", "a position *new to all* (none must have assumed it during any earlier unit of time)"), with a memory that does not grow with their number (p52: "a *constant* number of states, that is, with an individual of fixed intelligence (independent of $`n`$)"). Simultaneity is the work a commander normally does: a single order heard by everyone at once (fig. 3, the "decision-making centre external to the line", p51), and every other way of getting it seems to need someone who knows the whole, whether the length of the line, the time to wait, or a count. Note 13 names the counting way and rules it out because it requires soldiers "able to count arbitrarily far"; so the squad tests whether a whole can act as one when nobody in it can hold a picture of the whole. That is why the authors chose it: it is the case in which a centre looks least dispensable, and section 3 has to win there or not at all.

The second of the forwarded leads (all fire at the same step, for the first time) is simply what p51 says, and is now carried by this pass. The third (a counter abandons finite memory) is what fn-13 says. The first two "obvious solutions" of that lead are not in the article; they remain leads.

**The history of p52 against the record.** Each claim of the article, then what was found, and from what. "Secondary" means a search summary of the Wikipedia article, of a Stanford course page or of an arXiv survey: these were not read directly, so their content stays unchecked.

1. *"In 1964 E. F. Moore proposed placing the general at the end of the line"* (p52, fn-12). Mazoyer's 1986 memoir cites "Moore E.F., *Sequantial machines, Selected papers*, pp. 213-214, Addison Wesley, (1964)" (its bibliography, as shown on the Numdam record; the misspelling is the record's), which agrees with fn-12 in pages and year. Secondary sources say the problem was posed by John Myhill in 1957 and that Moore's 1964 note was its first appearance in print. If so, the article dates the problem by its printing and gives it to its printer; and the general already stands at the end of the line in the problem as first stated, so "proposed placing the general at the end of the line" describes the original problem, not a modification of fig. 3. Hypothesis, until Moore's two pages are read.
2. *"In 1966 a very complex but finite solution to this problem was proposed"* (p52, no note, no name). The candidates in the record: A. Waksman, "An optimum solution to the firing squad synchronization problem", *Information and Control*, 1966, sixteen states, minimal time (cited in Mazoyer's bibliography as volume 8, pp. 66–78, and in secondary citations as volume 9, pp. 66–78: a discrepancy, not resolved here); and E. Goto, 1962, minimal time with "several thousands of states" (secondary only). The date points to Waksman; "very complex" fits Goto better. Our reading is that the authors meant Waksman and that "very complex" describes its construction rather than its count of states; that is a hypothesis.
3. *"In 1967 R. M. Balzer proposed a solution with only eight states, which, to our knowledge, was never proved to be minimal"* (p52, fn-14). Mazoyer's bibliography gives "Balzer R., 'An 8-states minimal time solution to the firing squad synchronization problem', Information and Control, 10, pp.22-42, (1967)", agreeing with fn-14. Two things follow. First, the article's own account of the problem (p52) asks only for a constant number of states; Balzer's title, which the article cites, asks also for *minimal time* (in the literature, firing at step 2n − 2 for n soldiers: stated so in the abstract of Giam 2026). The article never mentions the time requirement, so "never proved to be minimal" leaves open whether eight is meant to be minimal among all solutions or among minimal-time ones; the literature's question is the second. Second, secondary sources say Balzer himself proved that no four-state minimal-time solution exists. If that holds, the question in 1974 was whether five, six or seven would do, and the authors' "to our knowledge" was accurate for the range above four.
4. *"In 1966 one of the authors proved that the problem could dispense with a general at the end of the line, and even with the arrangement in a line"* (p52, fn-15). Not relitigated here: [the source file](../sources/rosenstiehl-1966.md) already records, from the 1972 chapter (p. 248), that the 1966 paper "formulated and solved" the network version and that the chapter's own construction is "an alternate solution". A search summary also credits the 1966 paper as the origin of the graph version and names an unauthorised English translation by Alvy Ray Smith (New York University, November 1971); unchecked.
5. *The order of the sentences.* Observed in the text: the article gives 1966, 1967, then 1966 again, putting Rosenstiehl's 1966 result after Balzer's 1967. This is an order of argument (the line, the smaller line, then no line at all), not of time, and a reader should be told so; the two 1966 results were contemporaneous.

**Was eight ever shown minimal, or bettered?** Bettered; and the minimum is still not known. J. Mazoyer, "A Six States Minimal Time Solution to the Firing Squad Synchronization Problem", *Publications du Département de mathématiques (Lyon)*, no. 1A, 1986, pp. 1–92 (Numdam record; zbMATH 0612.68047): six states, minimal time, the general at the end of the line. Most citations date it 1987 (secondary). A seven-state solution by Gerken, 1987, is reported (secondary; now a lead). The newest result found is K. K. Giam, "Two barriers for minimal time firing squads, with applications to four and five states", arXiv 2611.11080, submitted 8 November 2026, accepted at the *Journal of Cellular Automata* according to its comments. Its abstract says: "Six states suffice; whether five do has been open since 1987." It reports excluding four states by certified satisfiability checks, a lower bound of fifteen non-quiescent neighbourhoods for any five-state solution on the first 78 anti-diagonals, and five-state rules that synchronise exactly the lengths 2 to 14. Only the abstract was read; the paper's history section, and what it says of Balzer's and Sanders's four-state arguments, were not.

So, of the article's remark: what it says was true in 1974 and is still half true in 2026. Eight was never proved minimal, because it is not; six is not proved minimal either, and the gap is now exactly one state.

**Bearing on the victory.** Minimal time does not enter the article's "victory of acentrism over hierarchy" (p51) at all, and Rosenstiehl's network solution is not minimal-time (the 1972 chapter's alternate solution gives θ = 2n, pp. 248–249, as recorded in its source file). The victory as the article states it is one of topology and of bounded memory: no line, no designated general, finitely many states. That is a narrower claim than "the firing squad without a general", and it is the one `what-the-victory-assumes` should examine; added as a thread.

**Not reached.** No primary paper was opened: Moore, Waksman, Balzer and Mazoyer are known here from one bibliography and search summaries. Mazoyer's memoir was fetched but is a scan with no text layer, so his statement of the requirements (one of the forwarded leads) could not be read. A request to read the arXiv overview 1701.01045 did not go through in this session; it is a thread.
