# The owner's prompt as the specification

The report of one tester, as it returned it: a model's account, kept whole so that nothing in it is lost. Each finding gives where, the evidence observed and a proposed fix. A finding is a lead until someone has reproduced it against the present files.

Tested against: NOT yet acted on.

## Summary

PARTIAL REVIEW, time-boxed on purpose. Read this first.

State found differs from the task text. The task described "one local commit not yet pushed". Observed at /home/user/asoc-autom: 27 commits, HEAD decd5ae, equal to origin/claude/asoc-autom-swarm-setup-05lf22 in the checkout; PR #1 open against master since 14:29:56Z, and GitHub reports its head as 667ed06, which is not in the local checkout (the medium has moved on again). I tested decd5ae, in a private bare remote and one clone; nothing under /home/user/asoc-autom was written and nothing was pushed.

The repository told me not to begin, and I only half obeyed. limits.conf (commit 29d6995, 14:41Z) sets max_live_holds: 0 and quiet_at: 2026-11-28T15:05Z; AGENTS.md line 5 (commit decd5ae, 14:43Z) says a tester who arrives while the swarm drains must not begin. I was started at about 14:52Z. I could not tell whether the drain is the owner's instruction, so I did not treat it as void: I kept to read-only checks, stopped before 15:05Z, and report what remains instead of finishing. Findings 1 and 2 are about this.

Prompt, paragraph by paragraph (numbering from `swarm.py anchors`):
- #1 companion, concise, proof-like, why the firing squad, cache contention: honoured as lines (the-companion has a tested eleven-step chain; why-the-firing-squad and contention-and-the-shared-file are open with no pass). No companion prose exists; the forwarded advice's 700 to 1,000 word draft is recorded as not done.
- #2, #8, #9, #20, #32 Deleuze and Guattari: honoured and honestly marked unchecked (sources/deleuze-guattari-1980.md, status named).
- #3 acentric writing, new repo, swarm: honoured.
- #4 source from GitLab: honoured, with commit and blob ids (texts/README.md). Unverified by me: it names the project `qu-reed/qu-reed.gitlab.io` where the prompt says "qu-reeds".
- #6 identities by harness, generated status, a person can step in, no subrepo, not overwrought: mostly honoured (holds carry `by`; holds/README.md has a by-hand form; no submodule). "Not overwrought" is half-honoured: findings 5 and 6.
- #11 and #12 "start small, don't go too far ahead": contradicted (finding 5). No file outside prompts/ quotes it.
- #13 to #15 pressures and three orders of edit: honoured (AGENTS.md).
- #16 no shorthand: largely honoured in README, AGENTS.md and the journal.
- #17 friend's remark: recorded accurately as a seed (lines/tired-of-trees.md).
- #18 and #30 images: both transcriptions match the pictures word for word; I compared them.
- #19 to #28 Paradigm 3, overcoding, rupture: recorded as lines, nothing read yet, and said so.
- #34 to #36 hybrid systems, Alon, Jain, queueing, agent societies: recorded, unevenly (finding 8).
- #37 verbatim prompt: present, and prompts/README.md discloses that a harness-appended command was left out. Stop at any point: half-honoured (finding 2). Agent files: AGENTS.md, CLAUDE.md, GEMINI.md present. Porosity with mibz2: a seed only. His harness preferences for mathematics: recorded nowhere outside the prompt.

Checked and clean: 90 relative links resolve except two site-relative ones inside the byte-exact texts; no American spelling outside quoted titles and quotations; `master` is the PR's base; `check: ok`; `claim` refuses under the drain; the README's seven quotations are in the translation at the pages given.

NOT done (hand-off): no two-clone contention test; the four long passes (about 30 KB each) were not read for prose or accuracy; tools/swarm.py was not read beyond three lines; sources/README.md, the forwarded reply and about twenty lines were not read. A script flagged quoted strings in five lines that do not match the translation verbatim (for example lines/the-closing-caution.md:50, "Whose size…" where the text has "whose"); I did not triage them, so they are leads, not findings.

## [breaks] The arrival rule cannot be followed: it names a line that does not exist and asks for a mark that needs a hold nobody can take

**Where:** AGENTS.md line 5 (added by commit decd5ae), against AGENTS.md line 10 and tools/swarm.py claim

**Evidence:** AGENTS.md:5: "Do not begin. If you were sent to do something, add one line saying what to the threads of the line it concerns (or of `lines/proving-the-rule.md`), and leave". (1) `lines/proving-the-rule.md` is not in the tree: my link check over every Markdown file printed ('AGENTS.md', 5, '`lines/proving-the-rule.md`') as unresolved, and `ls lines/` has no such file. (2) AGENTS.md:10 says "Adding any mark to an existing line does [need a hold], a `reading` included", and under the drain a hold is refused: `python3 tools/swarm.py claim tired-of-trees --by human` printed "not acquired: STOP (limits.conf sets max_live_holds to 0)". So the one thing an arrival is told to do is forbidden by step 2 and impossible through the tool.

**Proposed fix:** Replace the sentence with: "Do not begin. If you were sent to do something, record it as a new file `lines/<short-name>.md` at `status: seed` (opening a line needs no hold) with one sentence saying what you were sent for, sync, and leave; it will be there when the swarm reopens." Or create lines/proving-the-rule.md and add "this one line needs no hold" to both AGENTS.md:5 and AGENTS.md:10.

## [breaks] The stop did not reach an agent the setup session itself started: this tester arrived 11 minutes into the drain with a brief that never mentions limits.conf

**Where:** CLAUDE.md "No private missions"; journal/2026-11-28T1429Z-protocol.md; limits.conf; the workflow's task text for testers

**Evidence:** limits.conf was set to `max_live_holds: 0` and `quiet_at: 2026-11-28T15:05Z` in commit 29d6995 at 14:41:28Z; the arrivals rule naming "a tester" landed at 14:43:44Z. My scratch directory was created at 14:52Z and my first `date -u` printed 14:52:15. My task text described "one local commit not yet pushed" (the state at 14:00) and did not tell me to read limits.conf; I met the stop only because my lens included AGENTS.md. My brief also forbids writing to the repository, so I could not leave the mark the rule asks for. CLAUDE.md says: "Do not start subagents or workflow agents on briefs of their own: they have no checkpoint, so they cannot be slowed or brought to rest through the files, only killed." The journal says "Before anything was pushed, six independent testers were set on the seed" and "The other five had not reported when this was written"; one of the six had not started, and started after the push (PR #1 created 14:29:56Z). This is the failure in the prompt's first image, and it bears on setup#37: "it should also be possible at every point to simply exit the swarm, turn off individual agents or all of them".

**Proposed fix:** Begin every tester or reviewer brief with: "First read limits.conf in the repository. If max_live_holds is 0 or quiet_at has passed, return at once with one line saying what you were sent to do." Add one journal entry (line: protocol) saying that the six testers were workflow agents on private briefs, started before the CLAUDE.md rule existed, that one arrived after the drain, and that the rule now forbids repeating it.

## [misleads] "No hold outlasts" the quiet time is false in the present state, and the hold example contradicts the hold rule

**Where:** limits.conf (comment above quiet_at); holds/protocol; holds/tools; holds/README.md example; tools/swarm.py lines 696-698

**Evidence:** limits.conf: "Before it, every checkpoint shows the minutes left, and no hold outlasts it" with `quiet_at: 2026-11-28T15:05Z` and `hold_hours: 1`. holds/protocol and holds/tools both read `since: 2026-11-28T14:36Z` / `until: 2026-11-28T17:36Z`: three hours, ending two and a half hours after the quiet time. `brief` printed "Held now: protocol by claude-code until 2026-11-28T17:36Z / tools by claude-code until 2026-11-28T17:36Z". The clamp at swarm.py:697 (`if quiet_at and t < quiet_at < until: until = quiet_at`) applies only when a hold is taken or renewed; these were taken at 14:36Z, five minutes before 29d6995 cut hold_hours from 3 to 1 and added quiet_at. Separately, holds/README.md's example is `since: 2026-11-28T14:05Z` / `until: 2026-11-28T17:05Z` (three hours) while the by-hand rule below it says "with `until` no more than `hold_hours` after `since`".

**Proposed fix:** limits.conf comment: "no hold taken or renewed after this line is set outlasts it; a hold taken earlier keeps its own `until` and is shown as past the quiet time". In status and brief, print "(past the quiet time)" beside any hold whose until exceeds quiet_at. holds/README.md example: `until: 2026-11-28T15:05Z`.

## [misleads] "0 unmined" and "72 of 72" count a paragraph as covered when any line lists its number

**Where:** tools/swarm.py anchors and status output; journal/2026-11-28T1429Z-protocol.md

**Evidence:** `python3 tools/swarm.py anchors` ends "72 of 72 places have a line; 0 unmined." and status prints "Places in the texts with a line: 72 of 72." Of the 35 line files, 4 have a pass (status column "last mark"), and 15 still carry the sentence "Not yet shaped. Whoever opens this line writes why it matters and what would settle it." (grep count). setup#11, which holds "start small, don't go too far ahead - you might fall" and "Do not write floridly", is counted as covered by one line, medium-and-authority, which is about branches and quotes only "am only requesting you to commit work to the new one … You can take this freely". The owner asked for a campaign "to mine it until there is nothing left to mine" (setup#37); a page that says "0 unmined" on the first day reads as that being done. The journal itself says "That is a floor, not coverage", but the tool does not.

**Proposed fix:** Change the two strings to: "72 of 72 places have a line anchored to them; 4 of 35 lines have a pass; <n> places are anchored only by lines with no pass." Drop the word "unmined" unless it means "no pass touches this place".

## [friction] "Start small" was set aside: 35 lines, a ceiling drawn at exactly what was already open, and a rule that has only grown

**Where:** lines/ (35 files); limits.conf max_open; AGENTS.md "Keeping this light"; README.md table row for AGENTS.md; sources/forwarded-advice-2026-11-28.md

**Evidence:** Prompt: "start small, don't go too far ahead - you might fall" (setup#11) and "start small. grow." (setup#12). Observed: 35 line files (33 in the seed commit, per the journal); 18 at `status: open`; `max_open: 18` was added in a113c29 at 14:25, after the seed at 14:00 had already opened them, so the ceiling binds nothing. 17 seeds, 15 with identical placeholder text. 27 source records, 12 of them "only named" (status output). tools/swarm.py is 1,037 lines. AGENTS.md is 1,937 words (`wc -w`), while README.md describes it as "how any participant works here, in one page". AGENTS.md ends "When you add a rule here, delete one", yet `git log --numstat -- AGENTS.md` gives 76 lines at the seed, then +7/-4, +5/-5, +6/-4 and +2/-0 (decd5ae added the arrivals rule and deleted nothing). grep for "start small" in README.md, AGENTS.md, lines/ and journal/ returns nothing; the only acknowledgement is "What it recommends that has not been done: a far smaller first set of questions than the thirty-three opened here" and the journal's "Neither has been acted on."

**Proposed fix:** Set `max_open: 8`. Keep open the four lines with a pass, the two decisions for the owner, and the two questions he asked by name in setup#1 (why-the-firing-squad, contention-and-the-shared-file); set the other ten open lines to `status: seed`, which loses nothing. In README.md change "in one page" to "the whole rule". Add one thread to lines/medium-and-authority.md or a note for the owner quoting setup#11 and asking whether 35 files is what he meant by small.

## [misleads] The README's first justification stands uncorrected although the repository's own first pass found it does not hold, and the participant believed no hold covered the README

**Where:** README.md lines 33, 37 and 45; lines/the-closing-caution.md lines 165 and 167; journal/2026-11-28T1438Z-the-closing-caution.md; AGENTS.md line 10; holds/README.md line 3

**Evidence:** README.md:33: "Each choice answers to a sentence of the article". Row 1 justifies "No task list and no index kept by hand" by the 'file on persons' sentence (p62). lines/the-closing-caution.md:165: "the first row of the README's table rests on an **analogy** that breaks at the article's own dividing line"; line 167, of the README's closing claim: "As far as the files show it is not established." The journal entry explains why nothing was changed: "The README is held by no line and by none of `tools`, `protocol`, `texts`, so a finding that one of its rows should be reworded has no hold to take." But holds/README.md:3 says `protocol` is "for work on ... the rule (`AGENTS.md` and the READMEs)". AGENTS.md:10 says only "To change `tools/`, this file or `texts/`, hold `tools`, `protocol` or `texts`", so a participant following AGENTS.md could not know. For the owner, a table that pairs each layout choice with a quotation is the part of the repository closest to what he called "performative", and its first row has already failed the repository's own test.

**Proposed fix:** AGENTS.md:10: "To change `tools/`, this file or any README, or `texts/`, hold `tools`, `protocol` or `texts`". README.md:33: "Each choice was suggested by a sentence of the article. Most are analogies, and the first has already been found to break (lines/the-closing-caution.md)." Or delete row 1.

## [friction] The status page is not something the owner can follow a day's work from on a phone

**Where:** tools/swarm.py status; .gitignore; README.md "Watching it"; lines/status-without-a-shell.md

**Evidence:** (a) STATUS.md is in .gitignore and exists only after running Python; README.md's fallback is "Without a shell: `holds/` shows who is working where and `journal/` shows what was done". The line that addresses this, status-without-a-shell, is `status: seed`, `priority: 4`, the lowest priority in the repository. (b) The Lines table prints the 17 seeds first: the four lines that have any work are rows 19, 22, 23 and 26 of 35, in a six-column table. (c) The header says "live holds: 2 of 0 (2 claude-code)" but the "held by" column is empty in all 35 rows, because the holds are on `protocol` and `tools`, which the status page never names (`status --stdout | grep -i 'protocol\|tools'` matched only journal lines; `brief` does print "Held now"). (d) "Recent journal" shows seven entries all as "2026-11-28" with no time and no link, raw markup, cut mid-word: "- 2026-11-28 · claude-code · two-theorems-of-dictatorship · **Did:** First pass on section 1 of the article (p45..p48, fn-1..fn-5): read the works behind both theorems, a". (e) The column header "P" is unexplained.

**Proposed fix:** In status: print open lines first, ordered by priority, and the seeds as one comma-separated paragraph; add the "Held now" block that brief has; take HHMMZ from each journal file name, link the file, strip "**Did:**" and cut at a sentence end; rename "P" to "priority". Raise lines/status-without-a-shell.md to priority 1 with `needs_owner: May the status page be mirrored where you can read it on a phone (the body of PR #1, an issue, or a committed STATUS.md written only at release)? Recommended: the PR body, since it needs no new infrastructure.`

## [nit] Two of the interests the owner asked to have recorded have no record of their own, and his harness preferences are recorded nowhere

**Where:** sources/ (no file for Alon or for queueing theory); lines/motifs-of-regulation.md; lines/scaling-laws-for-swarms.md

**Evidence:** setup#35: "feel free to mine these directions too, or at least record them as elements of my interest". Goebel, Sanfelice and Teel and Jain each have a source record (sources/goebel-sanfelice-teel-2012.md, sources/jain-1991.md). `grep -i 'alon\|queue' sources/*.md` returns nothing: Uri Alon appears only as an unchecked lead in the seed motifs-of-regulation ("Alon, An Introduction to Systems Biology; Milo et al. on network motifs (2002)"), and queueing theory only as one lead in the seed scaling-laws-for-swarms. setup#37 says he is "a big fan of the antigravity neon one for mathematical work"; grep for neon and astra outside prompts/ finds only the tool's attribution pattern, although lines such as the-swarm-as-a-hybrid-system and scaling-laws-for-swarms carry `needs: math`.

**Proposed fix:** Add sources/alon-network-motifs.md with `status: named`, `anchors: setup#34`, and the body "Named by the owner in the setup prompt as the model for the approach he wants. Nobody here has yet read it." Add to lines/scaling-laws-for-swarms.md, under Question: "The owner says he does mathematical work with a different harness (setup#37); a line that needs `math` may wait for it."

## [nit] The byte-exact texts carry two cross-links that do not resolve in the repository, and texts/README.md does not say so

**Where:** texts/automate-asocial/original.md line 8; texts/automate-asocial/translation.md line 8; texts/README.md

**Evidence:** Link check: ('texts/automate-asocial/original.md', 8, 'automate-asocial-translation') and ('texts/automate-asocial/translation.md', 8, 'automate-asocial-original') point at no file. They are site addresses. texts/README.md explains that figure paths and `%series_toc%` behave differently here but does not mention these two links. Every other relative link in README.md, AGENTS.md, CLAUDE.md, GEMINI.md, the directory READMEs, lines/, prompts/, journal/ and sources/ resolves (90 checked).

**Proposed fix:** Add to texts/README.md, after the sentence about `%series_toc%`: "The link at the head of each text to the other one is a site address and does not resolve here; use the table above."
