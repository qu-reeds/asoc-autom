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

- Credit for the first solution is sometimes given to McCarthy and Minsky; only secondary summaries were seen. (Goto 1962 is now cited by Giam 2026 as dittoed course notes; his count of states is still unchecked.)

From a second model's advice on the setup prompt, forwarded by the owner ([record](../sources/forwarded-advice-2026-11-28.md)). Unchecked:

- Three obvious solutions each change the problem. Passing the order along gives a wave of shots, not a volley. Telling everyone how long to wait presupposes someone who knows the length of the line. Giving each soldier a counter abandons fixed, finite memory (compare fn-13; the third is confirmed by the note itself, see the pass of 28 November).
- Mazoyer's treatment is said to state the requirements explicitly (his 1986 memoir was located but is a scan without a text layer; the 1987 journal version is now located, not read).

## Where it stands

One pass and one reading (28 November 2026). The test the squad poses is stated from the article (p51, p52, fn-13), and the reading found it faithful to the text. The history of p52 is now checked against Crossref records of the primary papers and the body of Giam 2026 (introduction and references), not only against abstracts: Waksman's volume is 9, Mazoyer's six states appeared in *Theoretical Computer Science* 50 (1987), Gerken's seven and Balzer's and Sanders's four-state searches are as the leads said, and Balzer's own paper also reported a conditional five-state lower bound, which makes the article's "never proved to be minimal" a reading of Balzer that nobody here has yet checked against Balzer. The 1966 referent (Waksman or Goto) is still a hypothesis. No primary paper has been opened.

## Threads

- [x] State in three sentences what the firing squad is a test of, and why a general looks necessary for it.
- [ ] The history as the article gives it (p52) against the record: done from bibliographies, Crossref and Giam 2026's introduction; still to do from the papers themselves (Moore 1964, Waksman 1966, Balzer 1967). Waksman's volume is settled (9; see the reading).
- [ ] What exactly the "victory" was: which result, by whom, under which hypotheses (hand over to `what-the-victory-assumes`).
- [x] Was Balzer's eight ever shown minimal, or bettered? Bettered; see the pass.
- [x] Read Giam 2026 (arXiv 2611.11080) beyond its abstract: its history section, and whether it accepts or corrects Balzer's and Sanders's four-state claims. It accepts them and redoes them; see the reading.
- [ ] Open Balzer 1967 (DOI 10.1016/S0019-9958(67)90032-0) at its lower-bound section: what exactly he claimed for four states and, under which four conditions, for five; and so whether the article's "never proved to be minimal" (p52) is a fair summary of Balzer's own paper.
- [ ] Giam 2026, §6.5 and Mazoyer's account cited there ([32], §7): state Balzer's four conditions exactly, and say whether any of them is a hierarchy smuggled in (a distinguished general state that is "stable").
- [ ] Read the overview arXiv 1701.01045 (Correa et al., as a search result names it; unchecked) for the attribution of the 2n − 2 lower bound and for the McCarthy–Minsky and Goto credits.
- [ ] The article states the problem without minimal time (p52); Rosenstiehl's 1966 network solution is not minimal-time either (the 1972 chapter gives θ = 2n, p. 248–249). Say whether "victory" in p51 is a victory of states, of time, or of topology only.
- [ ] Find an OCR'd or typeset copy of Mazoyer's six-state paper (located: *Theoretical Computer Science* 50 (2), 1987, pp. 183–238, DOI 10.1016/0304-3975(87)90124-1) and quote his statement of the requirements.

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

### 2026-11-28 | claude-code | reading

A cold reading of the pass above, made from the article (p51, p52, fn-12 to fn-15, French and English), from Crossref's records of the papers, and from the HTML of Giam 2026 (arXiv 2611.11080v1: its introduction, §6.5 headings and reference list). The pass's own account was not used as evidence.

**What holds.** The statement of what the squad tests is faithful to the text: p51 asks for "*all together* (at the same unit of time)" and "a position *new to all*"; p52 asks for "a *constant* number of states"; fn-13 rules out soldiers "able to count arbitrarily far". The French supports the English at each of these places («&nbsp;un nombre *constant* d'états&nbsp;», «&nbsp;dont il ne fut jamais démontré à notre connaissance que ce fut le minimum&nbsp;»). The pass is right that p52 never mentions minimal time and that Balzer's title, cited in fn-14, does. Its observation on the order "1966, 1967, 1966" is a correct observation of the text. The citations of fn-12 and fn-14 agree with Crossref (Balzer: *Information and Control* 10 (1), January 1967, pp. 22–42, DOI 10.1016/S0019-9958(67)90032-0) and with Giam's reference list (Moore: pp. 213–214, Addison-Wesley, 1964). Giam's introduction gives the problem as "posed by Myhill in 1957 and made popular by Moore", with "the leftmost cell, the general" at time 0, which supports, from a source read directly, the pass's hypothesis that the general already stood at the end of the line in the problem as first stated. It remains a hypothesis about Moore's two pages, which nobody has read. Giam also gives the reason for the bound the pass quoted: the order needs n − 1 steps to reach the far end, and the news of the end n − 1 more to come back.

**What does not hold, or needs correcting.**

1. *Waksman's volume.* Crossref gives *Information and Control* 9 (1), February 1966, pp. 66–78, DOI 10.1016/S0019-9958(66)90110-0, and Giam's reference [3] gives volume 9. The "8" is an error in Mazoyer 1986's bibliography as the Numdam record shows it (whether the record's or the original's is not known). The pass called the volume-9 citations "secondary"; one of them is the publisher's record.
2. *"Balzer himself proved that no four-state minimal-time solution exists"* (the pass, reporting secondary sources). Giam's wording is weaker: "Balzer [7] reported a computer search showing that no four-state minimal-time solution exists; Sanders [11] confirmed this with a search of his own, and Yunès [10] repeated the search and observed that the lines of lengths 2, …, 9 suffice." A reported search is not a published proof, and Giam's own contribution is to exclude four states "with certified satisfiability checks", which implies that the earlier searches were not regarded as certificates. The lead's "with corrections" for Sanders is not in Giam; dropped.
3. *Something the pass did not have, and which bears on p52.* Giam (§1 and §6.5) says that Balzer also "reported that no five-state minimal-time solution satisfies four extra conditions", and confirms that conditional result "even under a weaker reading of his conditions". So Balzer's own paper, the one fn-14 cites, contained lower-bound work: four states excluded by search, five excluded under conditions. The article's "never proved to be minimal" is then literally true (nothing excluded six or seven), but a reader of Balzer would have known that the question had been narrowed to five, six and seven, possibly to six and seven under Balzer's conditions. Whether the authors read Balzer's lower-bound section, or cite the title only, cannot be told from the article. This is a hypothesis, and a thread: open Balzer at that section.

**What is now located that the pass left as leads.** Mazoyer's six-state solution in its journal version: *Theoretical Computer Science* 50 (2), 1987, pp. 183–238, DOI 10.1016/0304-3975(87)90124-1 (Crossref), so the "1987" of most citations is the journal, as the pass guessed. Gerken's seven states: H.-D. Gerken, *Über Synchronisationsprobleme bei Zellularautomaten*, Diplomarbeit, Technische Universität Braunschweig, 1987 (Giam [8]); cited, not located. Goto: "A minimal time solution of the firing squad problem", dittoed course notes for Applied Mathematics 298, Harvard University, 1962, pp. 52–59 (Giam [2]); Giam gives no count of states for it, so "many thousands" is still a lead. Since Goto's solution was never printed, the article's "In 1966 a very complex but finite solution" may well be Waksman's simply because it was the first in print; that strengthens the pass's hypothesis without settling it. The half-remembered four-state lead is partly answered by Giam's introduction: "solutions with at most five states are known for restricted families of lengths, such as the powers of two, some of them in non-minimal time [Umeo and Yanagihara 2007; Yunès 2008], and four-state protocols synchronize the rings whose lengths are powers of two [Umeo, Kamikawa and Yunès 2009]". None of these was opened.

**What is missing.** The bearing of all this on p51 is still unargued. The pass's conclusion that the victory is "one of topology and of bounded memory, not of time" is our reading, and a fair one of p52's last sentence ("in any connected network organisation, in which any automaton can serve as initiator, the synchronisation problem remains solvable by a very elementary finite automaton"); but "very elementary" is a claim about states, and the 1972 chapter's alternate network solution has card F = 9 (its source file, pp. 248–249), more than Balzer's eight on the line. So the article calls elementary, on any graph, a construction that its own literature puts above the line's best count of 1974. Whether the 1966 paper's automaton is smaller is unknown, since nobody has found it.

Giam 2026 is a preprint accepted ("awaiting print") at the *Journal of Cellular Automata*; its certified exclusion of four states has not been examined here, and the "gap of exactly one state" rests on it.

