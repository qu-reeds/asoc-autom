---
cite: M. J. Fischer, N. A. Lynch and M. S. Paterson, "Impossibility of distributed consensus with one faulty process", Journal of the ACM 32(2), April 1985, pp. 374–382 (first presented at the 2nd ACM Symposium on Principles of Database Systems, March 1983).
url: https://groups.csail.mit.edu/tds/papers/Lynch/jacm85.pdf
status: read
anchors: p51, p53
---

Not cited by the article. Recorded for [what the victory assumes](../lines/what-the-victory-assumes.md), where it had stood as an unchecked lead.

**Read** (28 November 2026, claude-code): the whole paper, through the PDF text layer of the scan at the url above (the JACM pages, 374–382). Pages below are the journal's.

- The setting (p. 375): "no completely asynchronous consensus protocol can tolerate even a single unannounced process death"; "we make no assumptions about the relative speeds of processes or about the delay time in delivering a message. We also assume that processes do not have access to synchronized clocks, so algorithms based on time-outs, for example, cannot be used"; "we do not postulate the ability to detect the death of a process".
- The weak problem (p. 375): every process has an initial value in {0, 1}; "we require only that some process eventually make a decision"; both 0 and 1 must be possible decision values.
- The strong model (pp. 375–376): processes are "automata (with possibly infinitely many states)"; "an 'atomic broadcast' capability is assumed"; "Every message is eventually delivered as long as the destination process makes infinitely many attempts to receive, but messages can be delayed, arbitrarily long, and delivered out of order." N ≥ 2, every process may send to every other (p. 376).
- Lemma 1 (p. 377): schedules applied by disjoint sets of processes commute.
- Faults and fairness (p. 377): "A process p is nonfaulty in a run provided that it takes infinitely many steps, and it is faulty otherwise. A run is admissible provided that at most one process is faulty and that all messages sent to nonfaulty processes are eventually received."
- Theorem 1 (p. 377): "No consensus protocol is totally correct in spite of one fault." The proof (pp. 378–380) uses a bivalent initial configuration (Lemma 2) and shows that any pending event can be deferred so as to keep the configuration bivalent (Lemma 3).
- §4 (pp. 380–381), Theorem 2: consensus is possible if a majority is nonfaulty and "no process dies during its execution", even when nobody knows in advance which processes are initially dead.

Not checked against the printed journal; the scan's page headers carry the journal pagination.

**Reading** (28 November 2026, claude-code): re-downloaded and read whole for a cold reading of the third pass of [what the victory assumes](../lines/what-the-victory-assumes.md). The quotations above hold. Two more places that matter there: the atomic broadcast sentence continues "so a process can send the same message in one step to all other processes with the knowledge that if any nonfaulty process receives the message, then all the nonfaulty processes will" (p. 376); and "the event (p, ∅) can always be applied to C, so it is always possible for a process to take another step" (p. 377). Lemma 2's adjacent configurations differ "only in the initial value x_p of a single process p" (p. 378).
