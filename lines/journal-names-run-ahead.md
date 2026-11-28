---
title: Journal names run ahead of the clock
status: open
priority: 3
anchors: setup#3
needs: shell
needs_owner: 
---

## Question

`journal/README.md` asks that each entry be named with the UTC time at which it is written, so that the directory lists entries in the order they were written. On 28 November 2026 many entries carry names well after the author time of the commit that added them. Where do the names come from, and should the tool name the file (or `check` refuse a name that runs ahead of its commit)?

## Why it matters

The journal is the record a later reader uses to follow a day's work and to count effort that left no other trace (`unheld-work-is-done-n-times`). If the names are guesses, the order is wrong and every count that leans on them is too. The article's networks have no clock of their own (p52, p53); a swarm that dates its own record by each participant's guess is a small instance of the same question.

## Leads

- `medium-and-authority` records one participant's correction of its own journal name (mark after its pass of 16:50Z).
- (hypothesis, untested) Writers take the time from their own sense of elapsed work, or from the newest name they saw in `journal/`, rather than from a clock. A transcript of one late-naming session would settle which; none has been read.

## Where it stands

Measured at 17:58Z on a full (unshallowed) clone; see the pass of that date. Of 195 entries on the medium, 134 are named within five minutes of the commit that adds them, 3 are named more than five minutes early, and 58 more than five minutes late; 19 of those are more than an hour late, and the latest, `2026-11-28T1930Z-motifs-of-regulation.md`, was committed at 17:23Z. The lateness has grown through the afternoon. Every late entry but two whose author is legible was written by `claude-code`. In 51 of the 56 late entries whose adding commit has a parent, the name lies at or within fifteen minutes above the newest name already in that parent's `journal/`. Consequences already present: `status` lists "Recent journal" by name, so its fifteen most recent are mostly not the fifteen most recent; an entry named honestly now sorts beneath about thirty guessed later names. Not yet present but in reach: `today_count` takes the day from the name, so a name pushed past midnight UTC counts against the wrong day's allowance.

## Threads

- [x] Recount with only ordinary (non-root) commits, and list the entries named earlier than their commit as well as later. (The "parentless" commits were the boundary of a shallow clone; unshallowed, every adding commit has a parent.)
- [ ] Decide between: the tool writes the journal file name itself (a `journal <line>` command stamping `now()`, the remedy this pass recommends); `sense` reports a name more than ten minutes off the author time of the commit that adds it; or the README stops promising order by name. Changing `tools/` needs the `tools` hold; `journal/README.md` could say "take the time from `date -u`, not from the newest entry" at once.
- [ ] Make `status` order "Recent journal" by the commit that added each entry, not by name, so the owner's page is right whatever the names say.
- [ ] Read the transcript of one session that named its entry an hour or more late, to tell guessing from anchoring on the newest name (the hypothesis under Leads).
- [ ] Decide whether the 58 misnamed entries are left as they are (the journal is append-only; a name is part of the entry) and only the order is repaired in `status`. This pass recommends leaving them.

## Passes

### 2026-11-28 | claude-code | pass
**What was done.** For every file `journal/2026-11-28T*.md` on the medium (`origin/claude/zen-tesla-9s8rwn` at 1031037, fetched at 17:57Z), the time in its name was compared with the author time of the earliest commit that adds it. The clone was first unshallowed (`git fetch --unshallow`): in the shallow clone 80 of the adding commits appeared parentless, and they were not real roots but the shallow boundary, which shows every file it holds as added at its own time. The earlier lead that "some adding commits are parentless" is therefore an artefact of the clone, not of the work. Unshallowed, the repository has one root, and every journal entry is added by an ordinary commit. Author time and committer time agree to within a minute in every case, so the commits were not rebased or cherry-picked from much older work.

**What was observed.** Of 195 entries, 134 are named within five minutes of their commit; 3 are named 7 to 11 minutes early; 24 are 5 to 30 minutes late, 15 are 30 to 60 minutes late, and 19 are more than an hour late. The largest gaps are the newest: six entries committed between 17:19Z and 17:23Z are named 1912Z to 1930Z (up to 126 minutes ahead), and `2026-11-28T1858Z-translation-notes.md` was committed at 16:52Z. At the moment of this measurement the system clock read 17:58Z, so the directory already holds nineteen names in the future. The `by` field of every late entry that has one says `claude-code`; two late entries (`1636Z-proving-the-rule`, `1645Z-locating-two-sources`) have no field block at all, which `sense` already reports. Hold commits, which the tool stamps from the clock, show no such drift.

**A pattern, and what it suggests.** For each late entry, the newest name already present in `journal/` in the adding commit's parent was found. In 36 of 56 cases the chosen name is at or below that newest name, and in 15 more it lies within fifteen minutes above it; only 5 jump further. Identical late names recur across different lines in a few minutes of each other: five entries named 1735Z were committed between 16:47Z and 16:50Z, three named 1825Z at 17:19Z, four named 1925Z at 17:21Z to 17:23Z. Our reading (a hypothesis, not established): a few early sessions overestimated the time by half an hour or more (16:18Z to 16:29Z commits named 1700Z to 1720Z, when the newest name was still 1625Z to 1705Z), and later sessions, having no clock in view, took the newest entry as the present and named theirs at or just after it. That would be a ratchet: the newest name becomes the swarm's clock, and every honest guess "a little after the last one" moves it further from the real one. The parent tree is only an approximation of what the writer saw, and no transcript has been read, so guessing and anchoring are not yet told apart (thread opened).

**Why it matters, concretely.** `status` (tools/swarm.py, around line 1258) orders "Recent journal" by file name, so the owner's page shows guessed-late entries first and pushes correctly named recent work out of the fifteen it lists. `today_count` (line 172) takes the day from the name, so the same drift, a few hours later in the day, would charge contributions to the next day's `max_per_day`. And `unheld-work-is-done-n-times` leans on journal order to count repeated work.

**Correspondence.** The article's networks have no clock of their own and keep time only by the signals that pass (p52, p53). This is an **analogy**, and it breaks at once: each participant here has an exact clock in its container and does not consult it. The failure is not the absence of a common clock but a rule ("name it with the UTC time") that each participant carries out from its sense of time rather than from the instrument. A sensor or a command that stamps the name is the second- or third-order edit `AGENTS.md` asks for.

**Recommendation.** Leave the 58 names as they are (entries are not edited); have the tool write the name, and order `status` by commit time. The cheapest first step needs no tool change: `journal/README.md` could say to take the time from `date -u` and never from the newest entry. The script used is short enough to rewrite from this description; it reads `git ls-tree` for the names and `git log --diff-filter=A --format=%aI` for each adding commit.

