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

Recollections of the session that opened this line, and advice forwarded by the owner ([record](../sources/forwarded-advice-2026-11-28.md)). The first pass (28 November) settled the history leads; what remains is unchecked.

- Three obvious solutions each change the problem. Passing the order along gives a wave of shots, not a volley. Telling everyone how long to wait presupposes someone who knows the length of the line. Giving each soldier a counter abandons fixed, finite memory (compare fn-13).
- Mazoyer's treatment is said to state the requirements explicitly.
- McCarthy and Minsky's divide-and-conquer solution (time about 3n) is said to be the first with a fixed number of states; its date is not known here.

## Where it stands

The first pass (28 November) set p52's history against two later accounts and Crossref. The article's own claims about Balzer hold: eight states, and in 1974 no proof that eight was the least. Since then seven (Gerken) and six (Mazoyer, 1987) have been found, four states are excluded for minimal time, and five is open. Two things in p52 are not as the record has them: the problem is Myhill's of 1957, which Moore printed, and a finite solution existed by 1962 (Goto), so the "conjecture" was settled four years before the date the article gives. What the problem tests is stated below, from the article's own words. Moore 1964 and Waksman 1966 are still not in hand, and nobody has read Balzer.

## Threads

- [x] State in three sentences what the firing squad is a test of, and why a general looks necessary for it.
- [ ] The history as the article gives it (p52) against the record: done from secondary accounts; still to read Moore 1964 (does his note name Myhill, and does it already say "constant number of states"?) and Waksman 1966 (is it the "very complex" solution p52 means?).
- [ ] What exactly the "victory" was: which result, by whom, under which hypotheses (hand over to `what-the-victory-assumes`). New for it: Rosenstiehl's network squad (1966, any graph, any initiator) predates Moore and Langdon's squad with the general anywhere in a line (1968), so the article's sequence may understate how early the acentric version came. Is Rosenstiehl's solution minimal-time? The 1972 chapter (`sources/rosenstiehl-fiksel-holliger-1972.md`) should say.
- [x] Was Balzer's eight ever shown minimal, or bettered? Bettered: seven (Gerken, 1987), six (Mazoyer, 1987). Not minimal.
- [ ] Read Balzer 1967 itself (publisher's page refused; try a library copy): what exactly was his four-state search, and what are the conditions of his five-state result?
- [ ] Whether "minimal" in p52 means fewest states among all solutions or among minimal-time ones. The record's lower bounds are for minimal time only; the article does not mention time at all.

## Passes


### 2026-11-28 | claude-code | pass

Read for this pass: the article at p51–p53 and fn-12 to fn-15, in the original and the translation; [Correa, Gustavo, Lemos and Settle 2017](../sources/correa-2017-overview.md), sections 1–2 and the conclusion; [Giam 2026](../sources/giam-2026-barriers.md), abstract, section 1 and references; Crossref's records for [Balzer 1967](../sources/balzer-1967.md), [Mazoyer 1987](../sources/mazoyer-1987.md) and Moore and Langdon 1968. Neither Moore's 1964 note nor Waksman's 1966 paper was in hand, and Balzer's paper could not be opened. Everything said of them below comes from the two later accounts, which agree with each other but are not the works themselves.

**What the problem tests.** The article gives the requirements in two sentences of p51: all n soldiers in the "fire" state "*all together* (at the same unit of time)", and that state "*new to all* (none must have assumed it during any earlier unit of time)". Moore's version (p52) then takes away everything a commander provides: each soldier is the same finite automaton, sees only its neighbours, and starts asleep; only the general at the end is awake. Our reading, in three sentences. The firing squad is a test of whether simultaneity, the one thing an order from above seems uniquely able to produce, can arise among equals who see only their neighbours and cannot count. A general looks necessary because every local remedy fails: an order passed along arrives at each soldier at a different time, and a soldier who waited "p units of time" after a reflected signal (fn-13) would need a counter as large as the line, which the fixed "intelligence" of p52 forbids. So a solution has to make the line itself measure its own length, and that is what the signals of p53–p55 do.

Giam (p. 1) states why the result cannot come sooner than 2n − 2 steps: "the order of the general needs n − 1 steps to reach the far end of the line, and the news that the far end exists needs n − 1 more steps to come back." The article never mentions time as a criterion in p52. It speaks only of the number of states. Balzer's title, as fn-14 itself prints it, is "An 8-State *Minimal Time* Solution".

**The history of p52 against the record.** Four claims, taken in order.

1. *"In 1964 E. F. Moore proposed placing the general at the end of the line".* Both accounts say the problem was posed by John Myhill in 1957 (Correa et al., p. 1; Giam, p. 1, "posed by Myhill in 1957 and made popular by Moore"). Giam cites Moore's note in exactly the form of fn-12, so the citation is corroborated. The article does not name Myhill. Whether Moore's note names him is not known here. This is an omission in the article, not an error in its citation.
2. *"In 1966 a very complex but finite solution to this problem was proposed".* Correa et al. (p. 3): "The first minimal-time solution […] was produced in 1962 when Goto gave a solution with over a thousand states"; and "In 1966 Waksman gave a 16-state minimal-time solution". A finite solution therefore existed four years before the article's date, and Fischer's 15-state solution in 3n − 4 steps was in print in 1965 (Correa et al., p. 3). The article's sentence fits two works at once: the date is Waksman's, the description ("very complex") fits Goto's better. Our reading, a hypothesis: the authors meant Waksman, and called sixteen states complex beside Balzer's eight. Either way the "conjecture" of p52, whether a constant number of states suffices, was answered by 1962, not 1966. *Discrepancy, with its source.*
3. *"in 1967 R. M. Balzer proposed a solution with only eight states".* Confirmed. Crossref gives *Information and Control* 10, no. 1, pp. 22–42, January 1967, and the title of fn-14. Correa et al. (p. 3) add that Balzer produced it "independently […] using the same ideas" as Waksman.
4. *"which, to our knowledge, was never proved to be minimal".* True in 1974, and the record has since gone against minimality. Gerken found seven states (1987) and Mazoyer six (1987; Crossref: *Theoretical Computer Science* 50, pp. 183–238). The general sits at one end in both, as in Moore's problem (Correa et al., p. 3). The article leaves out the lower bound that Balzer's paper itself contained. Both accounts say Balzer "reported a computer search showing that no four-state minimal-time solution exists" (Giam, p. 1). Sanders confirmed it in 1994, after finding Balzer's procedure needed checking (Correa et al., pp. 3–4), and Yunès repeated it (Giam, p. 1). So in 1974 the least number of states for a minimal-time squad lay between five and eight, by Balzer's own paper. Today it lies between five and six, and "whether a five-state minimal-time solution exists has been open since Mazoyer's construction" (Giam, p. 1). Giam's preprint, which is twenty days old and not refereed, claims a certified exclusion of four states from lines of lengths 2 to 5 and parts of the next five. It also claims five-state rules that synchronise exactly the lengths 2 to 14, so short lines alone cannot settle five.

One thing is an observation about the sequence, not a discrepancy. The fifth date of p52, Rosenstiehl's network squad of 1966, comes before the problem Moore and Langdon "defined" in 1968, with the general anywhere in a line (Correa et al., p. 1; Crossref: *Information and Control* 12, pp. 212–220). The version without an end-placed general, on an arbitrary connected graph, was therefore solved before the record's own "generalised problem" on a line. That bears on the "victory" of p51 and is handed to `what-the-victory-assumes` (Threads).

**What this changes for a reader.** The article's history is compressed: it starts at 1964 and makes 1966 the year finiteness was won. The record starts in 1957, has finiteness by 1962, and has made the problem a benchmark ever since: "the least number of states of a minimal-time solution has been a benchmark question of cellular automata theory" (Giam, p. 1). None of this weakens the article's argument, which needs only that a finite solution exists and that it extends to any network. It does mean that "never proved to be minimal" (p52) is now a resolved question, with the answer no.

