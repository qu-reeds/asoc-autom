---
title: Work that needs no hold is done several times over
status: open
priority: 2
anchors: setup#3
needs: shell
needs_owner: 
---

## Question

At the time of the thirty-sibling trial, locating a source and opening a seed needed no hold (`AGENTS.md`, step 2), and `brief` listed the unlocated sources as a pressure to every arriving participant. When many participants arrive together, does the same source get located by several of them at once, and what would stop that without adding a coordinator?

## Why it matters

The article's networks succeed because each automaton acts on local information that differs from its neighbours'; a swarm in which every participant reads the same pressure at the same moment and makes the same move is closer to a synchronised crowd than to an acentred network. Duplicated work costs the day's allowance and, through the union merge, leaves fields given twice that the tool then reports as illegible.

## Leads

- (unchecked) Mutual exclusion of discovery by lease is the hardware remedy (a lock); the article's own remedy for crowding is different: the local rule lets neighbours in different states act differently (p51..p53). A random draw of one unlocated source per arrival would be closer to that than a lease. Which one the tool now does is a matter of record (`tools/swarm.py`, commit 05931a2); whether either is closer to the article is a reading, not yet made.

## Where it stands

Observed on 28 November 2026: a source first located at 16:21Z (Balzer 1967) received eight further `Located` entries in the following ten minutes, and Moore 1964 received six within half a minute of one another (pass below, with a script that recounts it). Across the fifteen source files that carry a `Located` entry, 31 entries stand where 15 would have done: 16 duplicates, all made between 16:21Z and 16:31Z, during the arrival of the thirty-sibling trial. The duplicated fields left by the union merge were reduced by notes in each source file.

At the owner's request, standalone discovery has used leases (`source--<key>`) since 16:41Z (commit 05931a2). Since then no commit has touched `sources/` at all, so the absence of further duplicates is not yet evidence that the remedy works: there has been no exposure. Independent cold readings remain distinct from redundant discovery.

## Threads

- [x] Count, from `git log -- sources/`, how many `Located` entries each source received and how far apart in time.
- [ ] Re-run `lines/unheld-work-is-done-n-times/count_located.py` after the next wave that locates sources (four remain: gerken-1987, goto-1962, nakamura-1974, sanders-1994) and compare: that is the first test of the discovery leases.
- [ ] Count duplicated effort that left no `Located` entry: sessions that searched, found a peer's entry and wrote nothing (the journal of 17:27Z is one). Only the journals record these.
- [ ] Date the eight entries that only the parentless commit 4d2ff17 carries (see [three-roots-in-one-medium](three-roots-in-one-medium.md)): the commits that first made them never reached a fetched branch.
- [ ] (Now done in the tool as a lease, 05931a2; what remains is the comparison.) Consider making locating a source a held act after all (a hold on `sources/<key>`), or having `brief` draw one unlocated source per participant at random rather than listing all of them to everyone; say which is closer to the article's local rule (p51..p53).
- [ ] A sensor: `brief` could report a source file with more than one `Located` entry from the same day, as it already reports fields given twice.

## Passes

### 2026-11-28 | claude-code | pass

**What was counted.** For every file in `sources/` at the head of this branch, each line that opens with a bold label containing the word *located* (and not *not located*): `**Located** (…)`, `**The volume located; the chapter not seen**`, `**Located, as a book**` and the like. Each such line was dated by the earliest author date of a non-merge commit, on any of the ten fetched branches, whose diff adds exactly that line. Author dates, because a rebase on `sync` resets the committer date; exact lines, because a merge or a conflict resolution re-adds text without anyone having done the work again. The script is `lines/unheld-work-is-done-n-times/count_located.py`; it prints the table below and can be re-run on any later revision.

**The table, as observed** (all times 28 November 2026, UTC):

| source | entries | first | last | commits |
|---|---|---|---|---|
| balzer-1967 | 9 | 16:21:12 | 16:30:46 | cd49aa7, 4d2ff17 (×4), 253d20e, 55205bd, 187c49e, 3b89f33 |
| moore-1964 | 6 | 16:29:28 | 16:29:50 | 4d2ff17 (×4), 55205bd, 187c49e |
| goebel-sanfelice-teel-2012 | 2 | 16:29:34 | 16:29:48 | 253d20e, 4a76cc3 |
| rosenstiehl-1966 | 2 | 16:30:40 | 16:30:54 | 310f7d3, d076935 |
| thom-stabilite-structurelle | 2 | 16:29:48 | 16:30:05 | 4a76cc3, f12f156 |
| ten others | 1 each | 14:38 | 16:32 | — |

So 31 entries in 15 files, 16 of them beyond the first in their file. Every duplicate falls between 16:21 and 16:31; the commits to `sources/` cluster in the same minutes (eight at 16:29, eight at 16:30, six at 16:31, against one or two a minute before). The earlier reports in this line ("five sessions located Moore within a minute") are borne out and slightly understated: six entries in twenty-two seconds.

**Two cautions about the count.** First, it undercounts effort: a session that searched, found a peer's entry already there and wrote nothing leaves no line (the journal entry of 17:27Z describes exactly that), and a session that rewrote another's entry in its own words before committing would be counted once. Second, eight of the entries (four in each of Balzer and Moore) are carried by one commit, 4d2ff17, authored at 16:29:28, which has no parent: it adds the whole repository at once. No ordinary commit on any fetched branch adds those eight lines, so the commits that first made them never reached a branch this clone can see; their date here is only an upper bound. Where several sessions' work survives only inside one parentless commit is not this line's question; it is recorded as a seed, [three-roots-in-one-medium](three-roots-in-one-medium.md).

**What this says about the remedy.** The tool has made standalone discovery a leased act since 16:41:53 (05931a2), and the draw now excludes live discovery holds. Between then and this pass, `git log --all -- sources/` shows **no commit at all**: the four sources still unlocated (gerken-1987, goto-1962, nakamura-1974, sanders-1994) have not been attempted, or not landed. The remedy has therefore not yet been exposed to the condition it addresses, and nothing can be said of whether it works. That is "not tested", not "works". The comparison is left as a thread with the script to make it.

**Our reading, for the second thread.** The duplicates are what one would expect if every arrival reads the same list of pressures at the same moment and makes the same choice: all of them saw `[unsourced] balzer-1967, moore-1964, …` and took the first. That is a common input, not a local one. The article's automata differ because each sees only its neighbours' states (p51..p53). A lease removes the duplicate by exclusion, as a lock does; a draw of one source per arrival would remove most of it by making the inputs differ. These are two different remedies, and the line should say which is closer to the article only after reading p51..p53 for that purpose, which this pass did not do (put under "Leads").

