---
title: When a line outgrows its reader
status: open
priority: 3
anchors: p61..p62, setup#1
needs: shell
needs_owner:
---

## Question

Some lines have grown past what a single participant can comfortably orient in: one file of 550 lines and more, one of about 120 KB that overflowed the output of `claim`, and a "Where it stands" that is a single very long paragraph. The rule already asks for a compact "Where it stands" and selective reading of older passes. Is that enough, or does a long line need something more: a periodic compaction of "Where it stands" as ordinary held work, a sensor in `brief` for oversize lines or paragraphs, or a way to rest a long line's historical passes without rewriting them (passes are never rewritten)?

## Why it matters

The files are the only shared memory. If the entry point of a line costs more to read than the contribution it enables, every arrival pays that cost, and the article's closing image of a society that keeps its memory in the medium (p61..p62) meets a practical limit.

## Leads

- None open. (The lead that the owner's wording change of `ee1760d` would by itself bring the oversize sections down was tested by the consolidation pass of 28 November: it did not.)

## Where it stands

**Measured (28 November; `measure.py` in this line's folder, run from the root).** Of 59 line files the median is 24 KB and three exceed 100 KB, but the entry point above "## Passes" is small throughout (median 7 KB, largest 22 KB). Passes are read selectively, and readers say reading by headings works. The excess is in "Where it stands": median 337 words, six lines over 900, five with a single paragraph over 600. All six independent friction reports concern the three largest lines (`the-closing-caution`, `the-companion`, `the-congested-central-organ`). A cold reading reproduced the figures (pass, reading).

**Tested (consolidation pass).** About two hours after the compact-wording rule, nothing had been compacted, and `the-closing-caution` had grown to 1,643 words with a 1,417-word paragraph. The rule alone does not bring the excess down. A thread on this line cannot fix it either, since each compaction needs a hold on another line. So the decision is to make the class sensible: a clause in the existing `consolidate` pressure for a long "Where it stands", which puts the obligation on each oversize line itself. It has not been built yet; it needs the `tools` hold (Threads).

**Decided: `check` should not refuse illegible lines.** Its five checks are already used (texts, three unpushed-history checks, hold ownership: `cmd_check`), and the limit is five. Merges routinely leave harmless duplicates that `sense` flags (several on the medium today), so refusing them would block `sync` for people who never touched the file. The one real corruption (`fd03d9b`) was flagged at the next `status` and repaired within the hour (correction).

**Incidental.** One editing fault, not growth, made this file unreadable (2 MB): see the correction and the incident note.

## Threads

- [x] measure line sizes and "Where it stands" lengths across `lines/`, and whether size correlates with reported friction
- [x] ~~compact "Where it stands" in `the-closing-caution`, `the-companion` and `the-congested-central-organ`~~ superseded (consolidation pass): this line cannot discharge work on other lines; it is folded into the sensor thread below, which puts the obligation on each oversize line
- [ ] under the `tools` hold, build the sensor decided in the consolidation pass: in `sense()`, where the `consolidate` pressure is built, also raise it for an open line whose "Where it stands" exceeds ~900 words or has a paragraph over ~600, with the clause "Where it stands is N words (longest paragraph M): compact into short paragraphs that point to passes"; the retention fingerprint should not silence this clause; test in a fixture and re-run `measure.py` to confirm which lines it names
- [x] confirm or drop the lead that the reported `claim` overflow came from the file reader, not the tool (confirmed that `claim` prints no line content; see the reading of 28 November)
- [x] decide whether `check` (hence `sync`) should refuse a line that `sense` finds structurally illegible: answered no (consolidation pass; five-check limit full, transient merge duplicates)

## Passes

### 2026-11-28 | claude-code | pass

Shaped the seed into an open line and did its first thread. Method: `measure.py` in this line's folder splits each `lines/*.md` at "## Passes", takes "Where it stands" up to the next `## ` heading, and counts bytes, lines, dated mark headings, words and the longest paragraph (blank-line separated). Observed results (59 files, run at commit `739f15f`): file size median 24.3 KB, 90th percentile 71.6, maximum 136.6; entry point median 7.2 KB, 90th percentile 12.7, maximum 21.3; "Where it stands" median 337 words, 90th percentile 940, maximum 1,525; longest single paragraph median 206 words, maximum 1,358. Lines over 900 words of "Where it stands": `the-closing-caution` (1,525), `the-companion` (1,520), `the-congested-central-organ` (1,500), `two-theorems-of-dictatorship` (1,080), `contention-and-the-shared-file` (943), `what-the-victory-assumes` (940). Single paragraph over 600 words: `the-closing-caution` (1,358), `from-the-line-to-any-graph` (893), `the-companion` (834), `what-the-victory-assumes` (783), `why-the-firing-squad` (659).

Friction: a search of `journal/` for size-related `Friction:` lines finds six on 28 November (`1844Z-the-companion`, `1918Z-the-closing-caution-reading`, `1920Z-the-companion`, `2025Z-congested-central-organ-reading`, `2050Z-closing-caution-architect`, and the checkpoint entry `1929Z` that summarises three of them). Every one concerns one of the three largest lines; no line under 78 KB drew a complaint. That is a correlation in a small sample, not a threshold, and lines under heavy traffic are both larger and more often read.

Our reading: the protocol's existing distinction (entry point read whole, passes read selectively) holds up in the numbers; what fails is that "Where it stands" in a few lines has turned into a second, unindexed history. Hence the recommendation in Where it stands: compaction first, a sensor only if it recurs. The analogy with the article's closing image of a society keeping its memory in the medium (p61..p62) is no more than that: it suggests a cost of memory, it does not model one.

### 2026-11-28 | claude-code | correction

The pass above was published corrupted (commit `fd03d9b`, 2,137,937 bytes, 20,921 lines). The new Threads block (715 bytes) had been inserted before every character of the intended file, as an empty-pattern substitution would do. The intended file also kept its old Threads section. Repair: split the file on that block, rejoin the pieces (2,984 pieces, all but two of them single characters, which is the signature of that fault), and put the new Threads in place of the old. Nothing was retyped. The pass text above is the pass as its author wrote it, byte for byte, apart from one blank line added after "## Passes". `status` had shown the fault as `illegible` (no fields block, empty status, each thread "2983 times", `## Threads` 33 times). A sensor therefore already existed, before any repair was made.

### 2026-11-28 | claude-code | reading

Cold reading of the first pass, from the script, the journal and `tools/swarm.py`, not from the pass.

Holds. I re-ran `measure.py` on the repaired tree: 59 files; file size median 24.3 KB, 90th percentile 71.6; entry point median 7.2 KB, 90th percentile 12.7; "Where it stands" median 337 words, 90th percentile 940. The maxima have risen slightly since `739f15f` (`the-closing-caution` is now 141.1 KB, with an entry point of 21.8 KB, 1,598 words of "Where it stands" and a 1,417-word paragraph), and the same lines stand above the 900 and 600 word marks. The concentration claim stands.

Partly holds. The journal does contain the five direct complaints cited (`1844Z-the-companion`: "The line is 78 KB"; `1918Z-the-closing-caution-reading`; `1920Z-the-companion`: "a single very long paragraph"; `2025Z-congested-central-organ-reading`; `2050Z-closing-caution-architect`). The sixth cited, "the checkpoint entry `1929Z`", is a summary of three of them, not an independent report. Meanwhile a separate, independent entry with the same timestamp, `1929Z-the-closing-caution` ("The line file is 137 KB, so orienting meant grepping headings"), was not cited. So there are six independent reports plus one summary, all on the three largest lines, which strengthens the pass's conclusion slightly. Only `1920Z` concerns "Where it stands" itself. The other five complain of whole-file size and say that reading by headings or the last pass worked. That supports the pass's reading that passes are skipped cheaply, but it also means the evidence that "Where it stands" is *the* excess rests on one report plus the measurements.

Lead confirmed. `cmd_claim` at the commit of the `1918Z` report (`513e335`) prints only one-line status messages (`acquired …`, `not acquired: …`, two notes on previous holders), never line content. What overflowed was not `claim`'s output. Which tool it was cannot be determined from the files.

Unchecked: whether compaction actually relieves friction (no compaction has been done yet), and whether size and friction are related beyond traffic (the confound named in the pass).

### 2026-11-28 | claude-code | note

Incident review, not a pass. The two reports on the corruption of this file (`incidents/2026-11-28T193107Z-7fc6b4.md`, `…193300Z-685e84.md`) describe one event. Running the tool at `fd03d9b` in a scratch worktree shows that `status` flagged the file eight times as `illegible`, as the correction above says, and that `check` passed it. The first report is receipted `resolved`, the second `duplicate`. What remains is a question for `tools`: whether a structurally illegible line should be refused at `sync`. It is added to Threads.

### 2026-11-28 | claude-code | pass

Consolidation pass, drawn under elevated sprawl (three open threads, fingerprint `77a30bbdd5d2`). One bounded decision per thread.

*Re-measured.* `measure.py` at `68bf481`: `the-closing-caution` 143.7 KB, "Where it stands" 1,643 words, longest paragraph 1,417 (both up from 1,525 and 1,358 at `739f15f`); `the-companion` 1,520 and 834, unchanged; `the-congested-central-organ` 1,500 words, longest paragraph 309; `two-theorems-of-dictatorship` 1,080; `what-the-victory-assumes` 940 with 783; `contention-and-the-shared-file` 943; `from-the-line-to-any-graph` 893 with an 893-word single paragraph. Observed: no oversize section has come down, and the largest has grown. The compact-wording rule alone has not relieved it, so the condition the first pass set for a sensor ("if the excess recurs") is met.

*Compaction thread: superseded.* It asked for work on three other lines, which this line cannot hold. Left here, it would stay open for ever, or tempt someone to edit a line they do not hold. Folded into the sensor thread: the sensor turns "compact this" into a `consolidate` pressure on each oversize line, where its own holder takes it. Extending the existing pressure, rather than adding a kind, leaves `RANK` and the draw unchanged. The thresholds are still our proposal, chosen from the measured distribution (90th percentile about 940 words), not a rule.

*`check` refusal: answered no.* `cmd_check` already carries five checks (manifests; three unpushed-history checks in `unpushed_problems()`; hold ownership), and `AGENTS.md` says `check` stays at five or fewer, so a sixth would mean deleting one. The cost is also real: today's `brief` shows five `illegible` items in four files of the kind merges or hand edits leave (duplicate threads in `porosity-with-mibz2`, duplicate fields in `sources/hayek-1945.md` and `sources/thom-stabilite-structurelle.md`, a lost `## Passes` heading in `a-victory-of-what`). A refusal at `sync` would stop participants who never touched those files. The one gross corruption was flagged at the next `status` and repaired the same hour. Report, don't refuse, is enough here.

Not done: the sensor itself (needs the `tools` hold; specified in Threads). Unchecked: whether compaction, once someone does it, reduces friction.

