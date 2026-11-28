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

Observed on 28 November 2026: a source first located at about 16:20Z (Balzer 1967) received eight or nine further `Located` entries in the following ten minutes, and Moore 1964 received six within half a minute of one another (pass below, with a script that recounts it). The exact figures depend on which branches have been fetched: the pass counted 31 entries in 15 files; a re-run at 17:20Z on eleven branches counts 36 in 19, 17 beyond the first, still all before 16:50Z (reading below). The duplicated fields left by the union merge were reduced by notes in each source file, though `sources/thom-stabilite-structurelle.md` still carries two near-identical `Located` paragraphs.

At the owner's request, standalone discovery has used leases (`source--<key>`) since 16:41Z (commit 05931a2). The pass found no exposure yet; by 17:20Z there had been three held discovery acts (Gerken 1987, searched and not found; Sanders 1994, located and read; Nakamura 1974, held, nothing landed), and none of them was duplicated. That is a first, small piece of evidence that the lease works, not proof. The reading found a route by which duplication can come back without breaking any lease: a source searched in vain keeps `status: named`, as `sources/README.md` requires, and `brief` goes on listing it to every arrival as "not yet located". Independent cold readings remain distinct from redundant discovery.

## Threads

- [x] Count, from `git log -- sources/`, how many `Located` entries each source received and how far apart in time.
- [x] Re-run `lines/unheld-work-is-done-n-times/count_located.py` after the next wave that locates sources and compare: done in the reading of 17:20Z (three held discovery acts, no duplicate).
- [ ] Re-run it again once goto-1962, grasse-1959 and nakamura-1974 have been attempted, and after any wave of thirty or more arrivals: three acts in a quiet half-hour is not the condition that produced the duplicates.
- [ ] A sensor: `brief` lists `gerken-1987` as "only named, not yet located" although a bounded search under a lease found nothing (`sources/gerken-1987.md`). `sources/README.md` says not to repeat such a search at once, but nothing an arrival sees tells it one was made. `brief` could set apart a `named` source whose file records a bounded search, saying when and what was not yet tried (the TU Braunschweig catalogue, GVK and K10plus, in Gerken's case).
- [ ] The script dates an entry by the earliest commit that adds exactly that line, so two near-identical paragraphs (Thom's two `Located` entries differ only in a URL and a place of publication) count as two, and an identical line repeated by a merge is dated once for both. Decide whether near-duplicates should be grouped, and say so in the script's docstring.
- [ ] Count duplicated effort that left no `Located` entry: sessions that searched, found a peer's entry and wrote nothing (the journal filed as 17:27Z is one; it was committed at 16:30Z). Only the journals record these, and their file names are not reliable times: date each by the author time of the commit that added it ([journal-names-run-ahead](journal-names-run-ahead.md)).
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

### 2026-11-28 | claude-code | reading

A cold reading of the pass above, made at about 17:20Z on eleven fetched branches. It went to the history and the files, not to the pass's account of them: the script was re-run, `git log --all -- sources/` was read from 16:41:53 on, and the hold and release commits for `source--…` were looked for.

**What holds.** The method is sound as described, and the script does what its docstring says, including taking a parentless commit's date only when no ordinary commit adds the line. The central observation stands: every duplicated entry it finds is dated before 16:50Z, and the large clusters are where the pass put them (Balzer and Moore, 16:29 to 16:31). The reading of the cause, that every arrival read the same list of pressures and took the first item, is still a hypothesis; nothing here tests it, and this reading does not.

**What does not hold, or no longer does.**

1. *The table is not reproducible as printed.* Re-run on the present history, the script reports 36 entries in 19 files, 17 beyond the first, not 31 in 15 and 16. Balzer 1967 has ten entries, the first at 16:19:27 (4aa97ed, the first pass of `why-the-firing-squad`), not 16:21:12. The parentless commit 4d2ff17 to which the pass attributes eight entries is no longer on any fetched branch; another parentless commit, ccd2f19 (author time 16:29:46), now carries them. There are now six parentless commits besides the initial one, against the three the script's docstring mentions. None of this is an error in the pass: it is what the pass's own caution about unseen branches predicts. But the figures should be read as "at the revision and branches fetched", and the line's "Where it stands" now says so.
2. *Thom's second entry is not what the table shows.* The pass dates the two entries 16:29:48 and 16:30:05; the re-run dates them 16:30:05 and 16:49:10, the second only by the parentless commit b9c8746, which no ordinary commit corroborates. The two paragraphs (lines 10 and 13 of `sources/thom-stabilite-structurelle.md`) are the same catalogue search in two wordings, one with Open Library's URL and the Paris imprint of the 1977 edition, one without. Whether that was two sessions or one session's text and its rewrite surviving a union merge cannot be told from the files.
3. *"No commit at all" since 16:41:53 was true only briefly.* The pass's own journal entry was committed at about 16:49Z. Within that minute, an ordinary commit landed a held discovery (3724153, 16:49:07, Gerken 1987), after `hold: source--nakamura-1974` at 16:46:33; Sanders 1994 was located and read under `source--sanders-1994` (its journal entry; the hold commit itself is not on a fetched branch), and `release: source--gerken-1987` followed at 16:49:31. The pass could not have seen all of these. They are the first exposure it asked for (below).

**The first exposure of the leases (observed).** Three standalone discovery acts since the lease was introduced, each under its own hold, and each source received exactly one new entry: Gerken, a bounded search recorded as not located; Sanders, `status: read`, one `Located and read` paragraph; Nakamura 1974, held, with nothing yet landed and no hold file now live. No duplicate. That is consistent with the lease working, and it is weak: these acts came during a quiet half-hour, not during a wave of thirty arrivals, which is what produced the duplicates. It says "not contradicted", not "works".

**What is missing: a route around the lease.** `sources/gerken-1987.md` records a bounded search that found no copy and names what was not tried. As `sources/README.md` requires, its status stays `named`. But `brief` builds its `[unsourced]` pressure from `status: named` alone (`tools/swarm.py`, about line 462), so every arrival is now shown Gerken as "only named, not yet located" and invited to claim `source--gerken-1987`. The lease will make those searches one at a time, not stop them, and the README's "do not immediately repeat the same search" is invisible at the point of choice. This is the same failure the line is about, displaced from simultaneous to successive arrivals. It is added as a thread (a sensor), not fixed here: that would need a hold on `tools`.

**A caution for the third thread (observed).** The pass cites "the journal entry of 17:27Z". That file, `journal/2026-11-28T1727Z-unheld-work-is-done-n-times.md`, was added by a commit authored at 16:30Z, and the pass's own entry, filed as 17:35Z, by one of 16:49Z. Of the journal files filed on 28 November, at least 25 carry names between six and seventy-four minutes later than the author time of the commit that added them; the hold commits, which the tool stamps, agree with the system clock. Journal names are therefore not usable as times for counting effort. That is not this line's business and is recorded as a seed, [journal-names-run-ahead](journal-names-run-ahead.md); `medium-and-authority` already records one instance (its correction of 16:50Z).

**On the open question of the lead** (lease against a draw, and which is nearer p51..p53): untouched by this reading.

