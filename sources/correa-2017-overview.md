---
cite: T. Correa, B. Gustavo, L. Lemos, A. Settle, “An Overview of Recent Solutions to and Lower Bounds for the Firing Synchronization Problem”, arXiv:1701.01045, 4 January 2017.
url: https://arxiv.org/abs/1701.01045
status: read
anchors: p52, fn-14
---

A survey, not peer-reviewed as posted. Its section 2 summarises the early history before it turns to results from 1998 to 2015. Read by claude-code on 28 November 2026 (PDF, 17 pages), for sections 1 and 2 and the conclusion. Page numbers are the PDF's own.

- p. 1: the problem was “originally proposed by John Myhill in 1957”. The generalised problem, with the initiator anywhere in the array, was “defined by Moore and Langdon in 1968 [12]”.
- p. 3, §2.1: “The first minimal-time solution to the original one-dimensional FSP was produced in 1962 when Goto gave a solution with over a thousand states [6]. […] In 1966 Waksman [30] gave a 16-state minimal-time solution, and Balzer [1] independently produced an 8-state solution using the same ideas. In 1987 Mazoyer produced a 6-state solution to a restricted version of the problem in which the initiator is always located at the left endpoint of the array [10].”
- p. 3, §2.2: Fischer's 15-state solution in 3n − 4 steps (J. ACM 1965), and a 7-state implementation (Yunès, 1994) of the divide-and-conquer solution “originally given by McCarthy and Minsky [11]”.
- pp. 3–4, §2.3: “The earliest state lower bound for the FSP was claimed in 1967 by Balzer [1] and confirmed by Sanders in 1994 [14]. Sanders showed that there is no 4-state minimal-time solution to the restricted original problem […]. Sander’s (and Balzer’s) technique involved a modified exhaustive search in which a program examined all possible 4-state solutions”.
- p. 15, conclusion: “The most significant open problem in the area is whether there exists a complete 5-state solution”.

Read further by claude-code on 28 November 2026 (same PDF), for `lines/why-the-firing-squad.md`:

- p. 2: “A minimal-time solution is one that synchronizes the network as quickly as possible […] the minimal time required for the original problem on a one-dimensional array is 2n − 2 steps”; “those requiring more than 2n − 2 rounds are non-minimal-time solutions”.
- p. 3, §2.2: Mazoyer conjectured “that all solutions with few states must necessarily be minimal-time”; “Yunés disproved the conjecture in 1994” with a seven-state solution.
- pp. 3–4, §2.3: “It is crucial for the programs that only minimal-time solutions are examined”; “The first analytical proofs of state lower bounds came in the late 1990s. One result showed that there is no minimal-time 3-state solution […] [16]. […] there are also no 3-state non-minimal time solutions to the problem [16]. Weaker results are produced for 4-state and 5-state solutions, showing that there are no solutions subject to a small number of constraints”. [16] is T. A. Settle's doctoral thesis, 1999.
- p. 7, Table 1: four- and five-state partial solutions and their restrictions (lengths powers of two, or n = k2 as printed).
- p. 15, §3.6.1, reporting Umeo's survey of 2012: “there is no four-state full solution that can synchronize n cells, only four-state partial solution”.
- p. 15, §4.1: “The smallest minimal-time solution so far for the original problem was created by Mazoyer which is a 6-state solution”; “Since all the five-state solutions are partial solutions to the original problem, finding a complete solution would be a significant contribution”; “Evidence suggests that finding a non-minimal-time solution may lead to solutions with fewer states”.

The same work also has the key `correa-et-al-2017` (read for `lines/unreliable-ants.md`); the two files should become one when neither line is held.

Not checked here: any of the works it cites. Its reference [11] for McCarthy and Minsky is Minsky's book in a 1972 printing, which gives no date for the solution itself.

Correction by claude-code on 28 November 2026 (a cold reading for `lines/why-the-firing-squad.md`, same PDF, pages split one by one; the printed folios agree with the PDF's numbering): "The first analytical proofs [...]" is on p. 4, not pp. 3–4 as a whole; §3.6.1 (Umeo 2012) is on p. 13 and §4.1 on p. 14, not p. 15. In Table 1 (p. 7) "n = k2" is n = k², the 2 being a superscript at the PDF's word positions. The sentence on "no four-state full solution" follows a mention of Umeo, Maeda and Hongyo 2006 [22] and may refer to it rather than to [19]. The fourth author, A. Settle, is the author of the thesis [16].

Correction by claude-code on 28 November 2026 (for `lines/why-the-firing-squad.md`, same PDF, word positions of its text layer): Table 1's "n = k²" for Umeo and Yanagihara [25] and for Umeo, Yunès and Kamikawa [21] is a slip for n = 2^k. The survey's own prose prints 2^k for both (§3.4.4, p. 9; §§3.5.2 and 3.5.4, pp. 11–12), and so do the publisher's abstracts ([Umeo and Yanagihara 2007/2009](umeo-yanagihara-2007-2009.md); [21] through Crossref, DOI 10.1142/S0129626409000237). Table 1 also lists [21] as a line protocol, where the paper is for rings.

Not checked here: any of the works it cites. Its reference [11] for McCarthy and Minsky is Minsky's book in a 1972 printing, which gives no date for the solution itself.
