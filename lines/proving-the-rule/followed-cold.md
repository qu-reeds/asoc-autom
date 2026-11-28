# A stranger following the rule cold

The report of one tester, as it returned it: a model's account, kept whole so that nothing in it is lost. Each finding gives where, the evidence observed and a proposed fix. A finding is a lead until someone has reproduced it against the present files.

Tested against: the seed at commit 85e3f4d; fixed in 767644e unless a later report says otherwise.

## Summary

Stranger lens, run against a private bare remote (nothing under /home/user/asoc-autom was touched; `git status --short` there is still empty at 85e3f4d). The loop as written does work end to end: identity, brief, `claim translation-notes --by tester` (printed `acquired ... session 477aaf`), a small honest pass (the three places where the French announces two items and lists three, p50-p51, p52-p53, p53, checked in both languages), source record note, "Where it stands" and "Threads" updated, journal entry, sync, release; then status, anchors (72 of 72), census (`1 tester`) and `check: ok`. Six clones racing for one line gave exactly one `acquired` and five `not acquired`. The by-hand path in holds/README.md worked in the plain case, the lost-race case and for release. Every quotation in README.md's table matches translation.md at the stated page.

What does not hold up, in order of weight: (1) four ways the one-holder / check machinery breaks: `release` and `renew` without `--session` act on anybody's live hold; a hand-written hold with seconds in its timestamp is read as lapsed and taken over; one edit to a journal entry leaves `check` red for ever; a lapsed hold on a line that waits on the owner captures every draw. (2) Several statements in AGENTS.md that the tool does not keep: `sync` does not refuse a wrong author identity (a fresh clone here commits as `Claude <noreply@anthropic.com>` and the loop never mentions `identity`), `sync` does not tell you your hold was taken over, a checkpoint does not tell you the rules changed, nothing but `check` (which no step of the loop runs) notices an edit to texts/. (3) The by-hand and no-shell paths never mention limits.conf, so the stop switch is bypassed by following them, and an unparseable limit silently reads as 6. (4) Legibility: `status` in a clone that is behind shows stale state labelled as the medium; journal order within a day is alphabetical, not chronological; the union merge silently duplicates "Where it stands"/"Threads"; the promised "unsourced" pressure never fires on the seeded state. Points where I had to guess are listed as friction (Leads editing, companion vs the-companion, whether a `reading` needs a hold, CLAUDE.md vs "swarm", the sample pass in the line form).

## [breaks] `release` and `renew` without `--session` act on anyone's live hold

**Where:** tools/swarm.py:566 (`if session and hold["session"] != session`), argparse default `--session ""` (line 777); AGENTS.md step 5

**Evidence:** Clone `hand` held signals-and-midpoints by hand (`by: human / session: hand01 / until: 2026-11-28T17:04Z`, live). From clone `a`, which never held it: `python3 tools/swarm.py release signals-and-midpoints` -> `medium: ... | live holds: 0 of 6 (nobody)`, rc=0, commit pushed as `f637afb release: signals-and-midpoints (human)`; `ls holds` -> only README.md. The human was told nothing. Likewise from clone `f`: `python3 tools/swarm.py renew two-theorems-of-dictatorship --hours 9` (held live by racer-c, session 3619c8) -> rc=0, hold now `until: 2026-11-28T23:08Z`, commit `renew: two-theorems-of-dictatorship (racer-c)`. A participant that lost its session token (step 2 says only "keep the session it prints") will type exactly this.

**Proposed fix:** Make the token mandatory: in main() `p.add_argument("--session", required=True, help="the session printed by claim (also the session: field of your hold file)")`, and in own_hold replace line 566 with `if hold["session"] != session:`. Add to AGENTS.md step 2: "the session is also the `session:` field of `holds/<line>`".

## [breaks] A hand-written hold with seconds in its timestamps is read as lapsed and taken over at once

**Where:** tools/swarm.py:65-69 (unstamp accepts only `%Y-%m-%dT%H:%MZ`), :229, :298; holds/README.md lines 5-12, 16

**Evidence:** By hand, per holds/README.md ("Times are UTC"), I wrote holds/why-the-firing-squad with `since: 2026-11-28T14:04:35Z`, `until: 2026-11-28T17:04:35Z` and pushed. Seconds later in another clone `brief` printed `[stranded] why-the-firing-squad: hold by human lapsed at 2026-11-28T17:04:35Z: take it over` (a time three hours in the future), `[illegible] holds/why-the-firing-squad: no readable 'until' (treated as lapsed)` and `A draw for you: why-the-firing-squad (stranded)`. `claim why-the-firing-squad --by tester` -> `acquired why-the-firing-squad | session 397986 ... this was a lapsed hold by human`. Two participants now believe they hold the line.

**Proposed fix:** In unstamp try both forms: `for fmt in ("%Y-%m-%dT%H:%MZ", "%Y-%m-%dT%H:%M:%SZ"): try: return dt.datetime.strptime(s.strip(), fmt).replace(tzinfo=dt.timezone.utc) ...`. And make an unreadable `until` block a takeover instead of inviting one: in cmd_claim, `if current and unstamp(current["until"]) is None: print("not acquired: holds/<id> has an unreadable 'until'; its holder or a person must fix or delete it"); return 1`. In holds/README.md say: "Times are UTC, written exactly as `2026-11-28T14:05Z` (no seconds)".

## [breaks] One edit to a journal entry makes `check` fail for ever, in every clone; `sync` pushes it without a word

**Where:** tools/swarm.py:728 (check 2 reads the whole history: `git log --diff-filter=MD --name-only --format= -- journal/`)

**Evidence:** In clone `d`: `sed -i 's/Nothing went wrong\./Nothing went wrong here./' journal/2026-11-28-translation-notes.md`, commit, `sync` -> `synced (up to date)` rc 0 (pushed). Then restored the entry byte-for-byte, committed, synced. `python3 tools/swarm.py check` in d and then in an untouched clone `e`: `broken: journal/2026-11-28-translation-notes.md was modified or deleted after it was written (the journal is append-only)` / `check: 1 invariant(s) broken`, rc=1. `brief` in e showed nothing about it (0 `illegible` lines). No edit to the files can make `check` pass again; only rewriting history can.

**Proposed fix:** Enforce it at the push, where it can still be undone, and look only at commits not yet on the medium: `b = branch(); base = f"origin/{b}..HEAD"; rewritten = git("log", "--diff-filter=MD", "--name-only", "--format=", base, "--", "journal/")[1]`; call the same test in cmd_sync before `push()` and refuse with "not pushed: <file> rewrites a journal entry; put the correction in a new entry".

## [misleads] A lapsed hold on a line that waits on the owner captures every draw, and cannot be taken

**Where:** tools/swarm.py:296-299 (`take=h["id"] in lines`), :371-373 (a stranded item always wins the draw); holds/README.md line 18 ("Nothing else ever needs cleaning up")

**Evidence:** Clone `b` claimed the-issue-and-its-authors, filled `needs_owner:` as AGENTS.md line 68 instructs, pushed, and its session ended without release (hold lapsed). In clone `a`, eight runs of `brief --offline --can web,math,french,shell` gave eight times `A draw for you: the-issue-and-its-authors (stranded): hold by tester-b lapsed at 2026-11-28T14:10Z: take it over`. Following it: `claim the-issue-and-its-authors --by tester` -> `not acquired: the-issue-and-its-authors waits on the owner: ...`, rc=1. The same shape arises for a line set to `closed` before its holder dies. The stale file stays, top of every brief, until someone deletes it by hand (or uses the session-less `release`).

**Proposed fix:** In sense(): `ln = lines.get(h["id"]); blocked = bool(ln) and (ln["needs_owner"] or ln["status"] == "closed")`; then `add("stranded", h["id"], f"hold by {h['by']} lapsed at {h['until'] or '?'}: " + (f"the line cannot be held now; delete holds/{h['id']} by hand" if blocked else "take it over, starting from what its holder pushed"), take=bool(ln) and not blocked)`.

## [misleads] The loop never says to run `identity`; a fresh clone commits as an AI author and neither `claim`, `sync` nor `check` objects

**Where:** AGENTS.md lines 5-16 (The loop: no mention of `identity`) and line 72 ("`sync` refuses to push a commit that breaks this"); tools/swarm.py:40 (ATTRIBUTION), :550 (claim pushes without the test)

**Evidence:** Fresh clone `noid`, no `identity` run: `git config user.name; git config user.email` -> `Claude` / `noreply@anthropic.com`. `python3 tools/swarm.py claim the-companion --by claude-code` -> `acquired ...`; `git log -1 --format='%h %an <%ae> | %s'` -> `3ff1a01 Claude <noreply@anthropic.com> | hold: the-companion (claude-code)`. Added a note, committed, `sync` -> `synced (up to date)` rc 0; `check` -> `check: ok`. Remote log: `82f4e25 Claude <noreply@anthropic.com> | the-companion: note`. Separately, in clone `f` a commit with a `Co-Authored-By:` trailer was refused by `sync` (`not pushed: these commits carry AI attribution`) and then pushed anyway by the next `claim tired-of-trees --by tester-f` (`acquired`; remote log shows `49b56c3 scratch: with a trailer / Co-Authored-By: Someone <x@example.com>`).

**Proposed fix:** (a) In cmd_claim, cmd_sync, cmd_renew, cmd_release call the body of cmd_identity first (it is idempotent), so no participant can skip it. (b) In unpushed_attribution() also flag any unpushed commit whose `%an <%ae>` or `%cn <%ce>` differs from the root commit's. (c) In cmd_claim, before the commit: `bad = unpushed_attribution(); if bad: print("not acquired: ..."); return 1`. (d) AGENTS.md step 1, first words: "Once per clone, `python3 tools/swarm.py identity`."

## [misleads] A checkpoint reports only STOP: not that your hold was taken over, not that AGENTS.md changed

**Where:** AGENTS.md line 62 ("a lapsed hold cannot act, and `sync` tells you if yours was taken over") and line 22 ("if your hold has lapsed and been taken over, or if the rules in this file have changed, the checkpoint is where you find out"); tools/swarm.py cmd_sync (606-631) reads no hold

**Evidence:** Clone `a` claimed the-closing-caution (session bead46, hold lapsed); clone `b` took it over (`acquired ... session 5c74e7 ... this was a lapsed hold by tester`). `a` then appended a `### 2026-11-28 | tester | note` to that line, committed, and ran `sync`: output in full `synced (rebased onto the medium)` / `medium: ... | live holds: 1 of 6 (1 tester-b)`, rc=0. The lapsed holder's mark landed on the line b holds; nothing said "taken over". (`renew`/`release --session` do say it.) Rules: clone `e` appended a new section to AGENTS.md and synced; clone `f`'s next `sync` printed only `synced (fast-forwarded)` and the medium line; `brief | grep -i 'agents\|rule\|changed'` matched only the standing footer.

**Proposed fix:** Tool: in cmd_sync and cmd_brief record `before = git("rev-parse","HEAD")[1]` ahead of integrate(), then `changed = git("diff","--name-only",before,"HEAD","--","AGENTS.md","limits.conf","tools/swarm.py")[1]; if changed: print("changed since your last checkpoint, re-read: " + changed.replace("\n", ", "))`. Give `sync` an optional `--session S` and print "your hold is gone or was taken over: stop writing to that line" when no hold file carries S. Docs, AGENTS.md line 62: "a hold is a file whose push either lands or is rejected; a lapsed hold may be taken over, and `renew`, `release` and `sync --session` tell you if yours was".

## [misleads] An edit to the byte-exact texts passes `sync` and is invisible to `brief` and `status`; no step of the loop runs `check`

**Where:** AGENTS.md line 63 ("`check` compares every byte") and lines 5-16; tools/swarm.py cmd_sync, sense()

**Evidence:** Clone `c`: `sed -i '195s/five automata/5 automata/' texts/automate-asocial/translation.md`, commit, `python3 tools/swarm.py sync` -> `synced (up to date)`, rc=0 (pushed). In clone `a` afterwards: `brief --can web | grep -c 'translation.md\|texts/\|manifest'` -> 0; `status --stdout | grep -c 'manifest\|no longer matches'` -> 0. Only `check` says `broken: texts/automate-asocial/translation.md no longer matches texts/manifest.tsv`. `grep -n 'swarm.py check' AGENTS.md` finds no instruction to run it; the loop's five steps do not mention it.

**Proposed fix:** Split cmd_check into `def broken_invariants() -> list[str]` plus the printing; in cmd_brief, after the checkpoint lines, `for b in broken_invariants(): print("BROKEN: " + b)`; add the same list to render_status under a `## Broken` heading; in cmd_sync refuse to push while check 1 fails ("not pushed: a text no longer matches its manifest"). That is the third-order edit AGENTS.md itself asks for.

## [misleads] The by-hand path never mentions limits.conf, so the stop switch does not stop a by-hand participant

**Where:** holds/README.md line 16; AGENTS.md line 7 (no-shell sentence); README.md line 28 ("`max_live_holds: 0` stops every participant at its next checkpoint")

**Evidence:** With `max_live_holds: 0` pushed to the medium (tool users got `not acquired: STOP (limits.conf sets max_live_holds to 0)`), I followed holds/README.md's by-hand sentence literally in clone `hand`: pull, file absent, wrote holds/a-society-of-words, committed only it, pushed -> landed. Then `check` -> `check: ok`; `brief --offline` -> `live holds: 2 of 0 (1 human, 1 racer-c)` with no pressure about being over the ceiling. The by-hand sentence also omits: how long `until` may be (`hold_hours` lives only in limits.conf), and that a line with `needs_owner` filled or `status: closed` cannot be held (only lines/README.md says the first).

**Proposed fix:** Replace holds/README.md line 16 with: "**By hand** (no tool needed): pull; read `limits.conf` (if `max_live_holds` is 0, or that many holds are already live, take nothing); check that the line's `needs_owner` is empty and its `status` is not `closed`; check the hold file is not there, or that its `until` has passed; write it, with `until` at most `hold_hours` after `since`; commit only it; push. If the push is rejected, undo your commit, pull, and start again from the top." Add a sensor: when live holds exceed `max_live_holds`, `add("illegible", "holds/", "N live holds, limits.conf allows M")`.

## [misleads] An unparseable `max_live_holds` silently reads as 6: the stop switch fails open

**Where:** tools/swarm.py:124-132 (load_limits discards parse problems and keeps the default on ValueError)

**Evidence:** With limits.conf line set in turn to `max_live_holds: 0 (paused until Monday)`, `max_live_holds: zero`, `max_live_holds: 0;` and `max_live_holds = 0`, `python3 tools/swarm.py brief --offline --can web` printed each time `medium: ... | live holds: 2 of 6 (...)`, no STOP line, and `grep -c illegible` -> 0.

**Proposed fix:** In load_limits: `meta, problems = parse_fields(...)`; on `except ValueError:` for key `max_live_holds` set `limits[key] = 0` and remember it; if the key is missing from `meta` altogether (e.g. written with `=`), also 0. In checkpoint(): `out.append("limits.conf: max_live_holds is not a plain number, so it is read as 0 (stop). Write e.g. 'max_live_holds: 6'.")`.

## [misleads] `status` in a clone that is behind shows stale state under the heading `medium: origin/...`, with no warning

**Where:** tools/swarm.py:702-711 (cmd_status fetches but neither integrates nor says how far behind); README.md line 27 ("Watch"); AGENTS.md line 35 ("where are we")

**Evidence:** Clone `a`, 13 commits behind after status's own fetch (`git rev-list --count HEAD..origin/<branch>` -> 13): `python3 tools/swarm.py status --stdout` -> `medium: origin/claude/asoc-autom-swarm-setup-05lf22 | live holds: 3 of 6 (1 human, 1 racer-c, 1 tester-b)` and `Contributions so far: 1 tester`. On the medium at that moment: `git ls-tree --name-only origin/<branch> holds/` -> README.md, tired-of-trees, two-theorems-of-dictatorship (two holds, neither by human or tester-b) and four journal entries. `census` (no fetch at all) printed the same stale line.

**Proposed fix:** In cmd_status after fetch(): `behind = git("rev-list","--count",f"HEAD..origin/{branch()}")[1]`; if not in ("", "0"), insert as the page's third line: `**This checkout is {behind} commit(s) behind the medium; what follows is stale. Run `sync` first.**` Do the same in cmd_census. (Keeping status non-integrating respects "Change nothing".)

## [misleads] The union merge silently duplicates "Where it stands" and "Threads"; no sensor sees it

**Where:** .gitattributes lines 1-4 ("A field kept twice is reported by `brief` as an illegible mark"); tools/swarm.py load_lines

**Evidence:** Clone `e` (as holder) replaced "Nothing yet." under Where it stands, ticked thread 1 and added a pass on lines/what-the-victory-assumes.md; clone `f` meanwhile added a cross-link sentence to the same paragraph and a suffix to the same thread (lines/README.md line 45 asks for links in both lines). e synced, then f: `synced (rebased onto the medium)`, rc=0. Resulting file: `## Where it stands` / e's sentence / `## Threads` / `- [x] List the hypotheses ...` / `Nothing yet. This line meets [signals-and-midpoints] ...` / `## Threads` (a second time) / `- [ ] List the hypotheses ... (see also ...)` and the rest. The same thread is ticked and unticked, the stale "Nothing yet." sits inside the first thread list. `brief --offline | grep illegible` -> nothing for this file.

**Proposed fix:** In load_lines add: `for sec in ("Question", "Where it stands", "Threads", "Passes"): n = len(re.findall(rf"^## {re.escape(sec)}\s*$", body, re.M)); if n != 1: problems.append(f"'## {sec}' appears {n} times (a merge kept both sides?): tidy it by hand")`. Change the .gitattributes comment to: "A field or a section kept twice is reported by `brief` as an illegible mark."

## [misleads] The promised "unsourced" pressure never fires on the seeded state: 17 sources are only `named` and brief is silent

**Where:** sources/README.md line 24 ("`brief` reports a line that leans on a source nobody has got beyond `named`"); AGENTS.md line 50 ("a citation nobody has located"); tools/swarm.py:208 (a line's sources are found only as literal `sources/<key>.md` links in its body)

**Evidence:** `status --stdout` on the fresh clone lists 16 pressures, all `open`; no `unsourced`. 17 of 19 files in sources/ have `status: named`. `grep -rn 'sources/' lines/*.md` finds no link to any `sources/<key>.md` in the 33 seeded lines (three bare mentions of the directory); lines name their sources in prose, e.g. lines/why-the-firing-squad.md:26 "first printed by Moore (the article's fn-12)", while sources/moore-1964.md is `named`.

**Proposed fix:** Sense the source itself, which needs no link: in sense(), `for key, src in sources.items(): if src["status"] == "named": add("unsourced", f"sources/{key}.md", "only named: nobody has located it yet (" + src["cite"][:60] + ")")`. Or, keeping the tool, change sources/README.md line 24 to "`brief` reports a line that links to a source ..." and add the links to the seeded lines' Leads.

## [misleads] Journal order within a day is alphabetical by line, not chronological: "newest last" is false and `-2` sorts before the first entry

**Where:** journal/README.md line 3 (naming `YYYY-MM-DD-<line>.md`, `-2`, `-3`); README.md line 27 ("`journal/` shows what was done, newest last"); AGENTS.md line 7 ("the newest files in `journal/`"); tools/swarm.py:697

**Evidence:** Entries written at 14:03:52 (translation-notes), 14:08:10 (a-society-of-words), 14:08:11 (translation-notes-2), 14:08:12 (what-the-victory-assumes). `ls journal/` -> `2026-11-28-a-society-of-words.md`, `2026-11-28-translation-notes-2.md`, `2026-11-28-translation-notes.md`, `2026-11-28-what-the-victory-assumes.md`: the oldest entry is third and the `-2` entry precedes the entry it follows. `status --stdout`, Recent journal (meant newest first): what-the-victory-assumes, translation-notes (14:03, the oldest), translation-notes (14:08:11), a-society-of-words. With more than 15 entries in a day the page would show the 15 alphabetically last, not the most recent.

**Proposed fix:** journal/README.md line 3: "Name it `YYYY-MM-DDTHHMMZ-<line>.md`, the UTC time you write it (e.g. `2026-11-28T1403Z-translation-notes.md`), so the directory lists entries in the order they were written." and delete "(add `-2`, `-3` if the line has several that day)". The tool needs no change (`date` is `name[:10]`, order is by name).

## [misleads] "If you can push to `master`, `master` is the medium" contradicts the line that says this is undecided, and master holds nothing

**Where:** AGENTS.md line 24; lines/medium-and-authority.md lines 7, 26; AGENTS.md line 68

**Evidence:** AGENTS.md line 24: "The medium is the branch you were started on ...; if you can push to `master`, `master` is the medium. Which branch is the standing medium, and who may merge into `master`, is the owner's to decide". lines/medium-and-authority.md: `needs_owner: Choose the standing medium. Recommended: master itself ...` and "Not granted, so not done: merging into `master`; pushing to any branch but the session's own." `git ls-tree -r --name-only origin/master` -> `README.md` only (two lines: `# asoc-autom` / `Asoc. Autom.`): no AGENTS.md, no tool, no lines. The tool itself takes the medium to be `origin/<checked-out branch>` (brief prints `medium: origin/claude/asoc-autom-swarm-setup-05lf22`). A participant with push rights to master cannot tell which sentence governs.

**Proposed fix:** Replace AGENTS.md line 24 with: "**The medium** is the branch you were started on, shared with whoever else was started on it (`brief` prints it). Until the owner has decided the standing medium (`lines/medium-and-authority.md`), do not push to or merge into `master`, even if you can."

## [friction] `companion` (a hold name) and `the-companion` (a line) can be held at once by two participants; the non-line hold names are explained nowhere

**Where:** tools/swarm.py:36; holds/README.md line 3; journal/README.md line 7; AGENTS.md step 2

**Evidence:** `python3 tools/swarm.py claim companion --by tester` -> `acquired companion | session 8644e1`; from another clone `claim the-companion --by tester-b` -> `acquired the-companion | session d30e9d`; brief: `Held now: ... companion by tester ... the-companion by tester-b`. `grep -rn companion AGENTS.md lines/README.md journal/README.md` finds no explanation of the bare name. AGENTS.md never mentions `tools`, `protocol` or `texts` as things to hold, so a stranger making a second- or third-order edit (AGENTS.md, tools/swarm.py) cannot tell whether a hold is expected. journal/README.md's set (`tools / protocol / texts / none`) differs from holds/README.md's (`tools, protocol, texts, companion`).

**Proposed fix:** Drop `"companion"` from HOLDABLE_EXTRAS and from holds/README.md line 3 (the line `the-companion` is the hold). Add to AGENTS.md step 2: "To change `tools/`, this file or `texts/`, hold `tools`, `protocol` or `texts` in the same way."

## [friction] May a pass strike a checked lead? The line files say yes, AGENTS.md implies no

**Where:** AGENTS.md line 45; the Leads preamble in 30 files of lines/

**Evidence:** AGENTS.md line 45: "Only a line's fields, \"Where it stands\" and \"Threads\" are kept current." 30 line files open Leads with "None has been checked against a source: verify each or strike it." (`grep -n 'verify each or strike it' lines/*.md | wc -l` -> 30). Having verified the first lead of translation-notes I could not tell whether to edit Leads; I left it, so the line now carries a lead marked unchecked beside a pass that checked it. Related guess in the same contribution: whether a thread that is partly done is ticked (I annotated it instead).

**Proposed fix:** AGENTS.md line 45: "Only a line's fields, \"Leads\", \"Where it stands\" and \"Threads\" are kept current: when a pass confirms or refutes a lead, strike it from \"Leads\"; tick a thread only when nothing of it remains, and otherwise add the remainder as a new thread."

## [friction] "Reading needs no hold" can be read as "a `reading` mark needs no hold"

**Where:** AGENTS.md line 8 (step 2), against line 18 and the Words table ("read *line*")

**Evidence:** Step 2 ends: "Reading needs no hold. Neither does opening a new line." Ten lines later "A **reading** is a cold second look by a different session", a mark written into the line; `brief` lists it as takeable (`[reading] translation-notes: the pass of 2026-11-28 by tester has had no cold reading`) and follows every draw with `Then: python3 tools/swarm.py claim <id>`. The same word names the act that needs no hold and the mark that does.

**Proposed fix:** Step 2: "Looking at the files needs no hold, and neither does opening a new line. Adding any mark to an existing line, a `reading` included, does."

## [friction] CLAUDE.md's "One contribution, then stop" contradicts AGENTS.md's meaning of `swarm` for a session that cannot start peers

**Where:** CLAUDE.md line 10; AGENTS.md line 30

**Evidence:** AGENTS.md, swarm: "If you cannot start peers, run the loop yourself, one contribution after another, until `brief` has nothing for you." CLAUDE.md: "**Short sessions.** One contribution, then stop." A Claude Code session told `swarm` without the means to start siblings has two instructions that cannot both be followed.

**Proposed fix:** CLAUDE.md line 10: "**Short sessions.** One contribution, then stop, unless you were told `swarm` and cannot start peers (AGENTS.md, \"Words\"): then push and journal each contribution before taking the next, and stop at a compaction."

## [friction] Copying the line form as told carries its sample pass into the new seed

**Where:** lines/README.md lines 5-35 and 41 ("Copy the form above into `lines/<id>.md`")

**Evidence:** I extracted the fenced form from lines/README.md into lines/scratch-new-line.md, set `status: seed` and a title, committed and synced. `status --stdout` then showed `| scratch-new-line | seed | 1 | 2026-11-28 pass (claude-code) | | A scratch line |`: a pass that nobody wrote, signed claude-code, which would draw a `reading` pressure as soon as the seed is opened. The form's `priority: 1` and the firing-squad anchors come along too.

**Proposed fix:** lines/README.md line 41: "Copy the form above, down to the `## Passes` heading and without the sample pass, into `lines/<id>.md`; set `status: seed`, `priority: 3`, a real question and at least one anchor of your own."

## [friction] Without a shell: holds and journal are legible from the listing, lines are not, and the stop switch is not on the reading list

**Where:** AGENTS.md line 7 ("With no shell, read `holds/`, the fields at the top of the files in `lines/`, and the newest files in `journal/`"); README.md line 27

**Evidence:** Reading only: `holds/` names the held lines (one must open each file and compare `until` with the UTC time to know whether it is live; a lapsed file looks the same in the listing). `journal/` names date and line (order within a day: see the journal finding). `lines/` lists 33 files whose names do not show which are `open` (16), `seed` (15) or blocked on the owner (2: licence-of-the-texts, medium-and-authority), nor which pass still lacks a reading; that takes opening all 33. The owner asking "needs me" without a shell has the same 33 files to open. `limits.conf` is not in the no-shell sentence, so a reader-only participant never learns of a STOP. The seed line status-without-a-shell records the gap but is priority 4 and `needs: shell`.

**Proposed fix:** AGENTS.md line 7, last sentence: "With no shell, read `limits.conf` (a 0 means stop), `holds/` (open each: a hold whose `until` has passed is free), the fields at the top of the files in `lines/` (`status`, `needs_owner`) and the last `###` heading of each, and the newest files in `journal/`." The cheapest structural relief is the journal rename proposed above; anything more (a committed page) is the owner's call in status-without-a-shell.

## [friction] Under STOP (or a full ceiling) `brief` still prints a draw and "Then: claim"

**Where:** tools/swarm.py:478-479 (cmd_brief)

**Evidence:** With `max_live_holds: 0` on the medium, `python3 tools/swarm.py brief --can web` printed `STOP: limits.conf sets max_live_holds to 0. ... Take nothing new.` and, a few lines below, `A draw for you: the-congested-central-organ (open): no pass yet: ...` / `Then: python3 tools/swarm.py claim <id> --by <your kind>   (AGENTS.md has the loop)`. Following the last line gives `not acquired: STOP (limits.conf sets max_live_holds to 0)`.

**Proposed fix:** In cmd_brief replace the last two prints with: `cap = state["limits"]["max_live_holds"]; if cap <= 0 or len(live) >= cap: print("\nNo draw: limits.conf allows no new hold just now.") else: print("\nA draw for you: " + suggest(...)); print("Then: ...")` (compute `live` before the `if live:` block).

## [nit] `--can` takes a comma-separated list, which AGENTS.md does not say

**Where:** AGENTS.md line 7; tools/swarm.py:761

**Evidence:** `python3 tools/swarm.py brief --can shell web` -> `swarm.py: error: unrecognized arguments: web`. AGENTS.md gives only `brief --can <what you can do>` and a list of capability words.

**Proposed fix:** AGENTS.md line 7: "`python3 tools/swarm.py brief --can shell,web,french` (your capabilities, comma-separated: ...)".

## [nit] Any command piped into `head` ends in a Python traceback

**Where:** tools/swarm.py main()

**Evidence:** `python3 tools/swarm.py sync | head -1` -> `synced (up to date)` then `Traceback (most recent call last): ... File ".../tools/swarm.py", line 624, in cmd_sync / print("\n".join(checkpoint(state))) / BrokenPipeError: [Errno 32] Broken pipe` (seen three times; the push itself had already happened).

**Proposed fix:** At the top of main(): `import signal` and `if hasattr(signal, "SIGPIPE"): signal.signal(signal.SIGPIPE, signal.SIG_DFL)`.

## [nit] `kind: upkeep` is a field two lines carry, the tool reads and nothing uses or documents

**Where:** lines/licence-of-the-texts.md:8, lines/medium-and-authority.md:8; tools/swarm.py:201; lines/README.md ("Fields")

**Evidence:** `grep -rn '^kind:' lines/` -> the two files above. tools/swarm.py:201 stores `"kind": meta.get("kind", "inquiry")`; `grep -n '\["kind"\]' tools/swarm.py` shows the line's `kind` is never read again (all other hits are the pressure's kind). lines/README.md's list of fields does not include it.

**Proposed fix:** Delete the two `kind: upkeep` lines and line 201 of tools/swarm.py; or add to lines/README.md "Fields": "`kind`: `upkeep` for a line about the repository itself (optional; nothing depends on it)".
