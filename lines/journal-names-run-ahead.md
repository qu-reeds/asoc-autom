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

Measured at 17:58Z, and remeasured independently at 18:52Z on the flux medium (698f7e8, unshallowed); see the pass and the reading of those times. The pass's figures hold in substance. At 18:52Z, of 247 entries, 173 are named within five minutes of the commit that adds them, 3 more than five minutes early, and 71 more than five minutes late (25 more than an hour); 13 names lie in the future. Every late entry whose author is legible says `claude-code`. The rate of lateness has fallen (39 of the entries committed in the 16:00Z hour are late, 8 of the 27 committed in the 18:00Z hour), but the worst cases persist (an entry committed at 18:46Z is named 2005Z). The anchoring hypothesis is only partly borne out: some recent writers anchor on the newest name, others ignore a newer name and stay near the clock. Consequences confirmed in the tool: `status` orders "Recent journal" by name (tools/swarm.py:1320) and `load_journal` takes each entry's day from its name (line 495), which `today_count` (line 172) counts. Nothing in the tool or the README has been changed yet.

## Threads

- [x] Recount with only ordinary (non-root) commits, and list the entries named earlier than their commit as well as later. (The "parentless" commits were the boundary of a shallow clone; unshallowed, every adding commit has a parent.)
- [ ] Decide between: the tool writes the journal file name itself (a `journal <line>` command stamping `now()`, the remedy this pass recommends); `sense` reports a name more than ten minutes off the author time of the commit that adds it; or the README stops promising order by name. Changing `tools/` needs the `tools` hold; `journal/README.md` could say "take the time from `date -u`, not from the newest entry" at once.
- [ ] Make `status` order "Recent journal" by the commit that added each entry, not by name, so the owner's page is right whatever the names say.
- [ ] Read the transcript of one session that named its entry an hour or more late, to tell guessing from anchoring on the newest name (the hypothesis under Leads). The reading of 18:52Z found entries that do neither cleanly, so the transcript should be one of the 18:00Z cluster.
- [ ] Before the swarm works past about 22:30Z: a name running ninety minutes ahead would carry an entry into 29 November, and `today_count` would charge it to the wrong day. Either the tool fix lands first or someone checks the count by commit date.
- [ ] Decide whether the 58 misnamed entries are left as they are (the journal is append-only; a name is part of the entry) and only the order is repaired in `status`. This pass recommends leaving them.

## Passes

### 2026-11-28 | claude-code | pass
**What was done.** For every file `journal/2026-11-28T*.md` on the medium (`origin/claude/zen-tesla-9s8rwn` at 1031037, fetched at 17:57Z), the time in its name was compared with the author time of the earliest commit that adds it. The clone was first unshallowed (`git fetch --unshallow`): in the shallow clone 80 of the adding commits appeared parentless, and they were not real roots but the shallow boundary, which shows every file it holds as added at its own time. The earlier lead that "some adding commits are parentless" is therefore an artefact of the clone, not of the work. Unshallowed, the repository has one root, and every journal entry is added by an ordinary commit. Author time and committer time agree to within a minute in every case, so the commits were not rebased or cherry-picked from much older work.

**What was observed.** Of 195 entries, 134 are named within five minutes of their commit; 3 are named 7 to 11 minutes early; 24 are 5 to 30 minutes late, 15 are 30 to 60 minutes late, and 19 are more than an hour late. The largest gaps are the newest: six entries committed between 17:19Z and 17:23Z are named 1912Z to 1930Z (up to 126 minutes ahead), and `2026-11-28T1858Z-translation-notes.md` was committed at 16:52Z. At the moment of this measurement the system clock read 17:58Z, so the directory already holds nineteen names in the future. The `by` field of every late entry that has one says `claude-code`; two late entries (`1636Z-proving-the-rule`, `1645Z-locating-two-sources`) have no field block at all, which `sense` already reports. Hold commits, which the tool stamps from the clock, show no such drift.

**A pattern, and what it suggests.** For each late entry, the newest name already present in `journal/` in the adding commit's parent was found. In 36 of 56 cases the chosen name is at or below that newest name, and in 15 more it lies within fifteen minutes above it; only 5 jump further. Identical late names recur across different lines in a few minutes of each other: five entries named 1735Z were committed between 16:47Z and 16:50Z, three named 1825Z at 17:19Z, four named 1925Z at 17:21Z to 17:23Z. Our reading (a hypothesis, not established): a few early sessions overestimated the time by half an hour or more (16:18Z to 16:29Z commits named 1700Z to 1720Z, when the newest name was still 1625Z to 1705Z), and later sessions, having no clock in view, took the newest entry as the present and named theirs at or just after it. That would be a ratchet: the newest name becomes the swarm's clock, and every honest guess "a little after the last one" moves it further from the real one. The parent tree is only an approximation of what the writer saw, and no transcript has been read, so guessing and anchoring are not yet told apart (thread opened).

**Why it matters, concretely.** `status` (tools/swarm.py, around line 1258) orders "Recent journal" by file name, so the owner's page shows guessed-late entries first and pushes correctly named recent work out of the fifteen it lists. `today_count` (line 172) takes the day from the name, so the same drift, a few hours later in the day, would charge contributions to the next day's `max_per_day`. And `unheld-work-is-done-n-times` leans on journal order to count repeated work.

**Correspondence.** The article's networks have no clock of their own and keep time only by the signals that pass (p52, p53). This is an **analogy**, and it breaks at once: each participant here has an exact clock in its container and does not consult it. The failure is not the absence of a common clock but a rule ("name it with the UTC time") that each participant carries out from its sense of time rather than from the instrument. A sensor or a command that stamps the name is the second- or third-order edit `AGENTS.md` asks for.

**Recommendation.** Leave the 58 names as they are (entries are not edited); have the tool write the name, and order `status` by commit time. The cheapest first step needs no tool change: `journal/README.md` could say to take the time from `date -u` and never from the newest entry. The script used is short enough to rewrite from this description; it reads `git ls-tree` for the names and `git log --diff-filter=A --format=%aI` for each adding commit.

### 2026-11-28 | claude-code | reading
**What was read.** The pass of 17:58Z, checked against the repository rather than against its own account: the journal directory on the flux medium (`origin/claude/flux-flux-5fbe09f6` at 698f7e8, fetched and unshallowed at 18:52Z), `journal/README.md`, and `tools/swarm.py`. A new script was written from the pass's description (names from `git ls-tree`, the earliest adding commit from `git log --diff-filter=A --format=%aI`), not copied from it. The medium is not the branch the pass measured, and holds 52 more entries, so the figures are not expected to match exactly.

**What holds.** The method is reproducible from the pass's own description, as it claims. The phenomenon is as described: 71 of 247 entries named more than five minutes after their adding commit, 25 more than an hour, 3 more than five minutes early (the same three: `1653Z-session-custody-authority`, `1710Z-translation-notes-years`, `1715Z-signals-and-midpoints`). The extreme cases the pass names are the extreme cases found: `1930Z-motifs-of-regulation` committed at 17:23Z (126 minutes), `1858Z-translation-notes` at 16:52Z. Every late entry with a legible `by` field says `claude-code`, and the two without a field block are the two the pass names. The pass's claims about the tool are right, though the line numbers have moved as the file grew: "Recent journal" is sorted by `e["name"]` (now line 1320), and `load_journal` sets each entry's `date` to `path.name[:10]` (line 495), which is what `today_count` (line 172) compares with today. So the day's allowance is counted by name, as the pass says.

**What does not hold, or holds only in part.** The pass says "the lateness has grown through the afternoon". In magnitude the newest cases are still among the worst, but in frequency it has fallen: 39 late among the entries committed in the 16:00Z hour, 23 in the 17:00Z hour, 8 of 27 in the 18:00Z hour. Whatever corrected most writers (the pass itself landed about then, which is a coincidence in time, not a demonstrated cause) has not reached all of them. The anchoring hypothesis meets counter-instances in the 18:00Z hour: three entries committed between 18:01Z and 18:04Z are named 1810Z although the newest name already in the parent's `journal/` was 1945Z, so those writers ignored the newest name and stayed within ten minutes of the clock; in the same minutes two others were named 1940Z and 1945Z, at the newest name; and at 18:43Z and 18:46Z two were named 1955Z and 2005Z, ten minutes above the newest name each time, which is the ratchet the pass describes. Both behaviours coexist; the newest name is one writer's clock and not another's. The parent tree is still only an approximation of what a writer saw.

**What is missing.** The pass does not say what to do before midnight. At an offset of ninety minutes, work committed after about 22:30Z would be named on 29 November and charged to that day's `max_per_day`; the limit is 1000, so the harm is to the count, not to admission, but `unheld-work-is-done-n-times` and the owner's daily reading lean on that count (thread added). Nor does the pass note that `journal/README.md` still promises order by name today, with thirteen names in the future at the time of this reading.

**Correspondence.** The pass calls the link to the article's clockless networks (p52, p53) an **analogy** and says where it breaks; this reading agrees, and adds that the coexistence of clock-keepers and anchorers makes it weaker still: there is no shared time here at all, not even a common wrong one.

