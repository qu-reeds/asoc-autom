# A careless person editing by hand

The report of one tester, as it returned it: a model's account, kept whole so that nothing in it is lost. Each finding gives where, the evidence observed and a proposed fix. A finding is a lead until someone has reproduced it against the present files.

Tested against: commit 767644e; its tested patch was merged into tools/swarm.py on 28 November.

## Summary

Lens: the careless human. The repository moved twice while I tested (85e3f4d -> a113c29 -> 767644e, then three hold commits to 388d457), so I re-ran the whole battery against a private bare clone of 767644e; tools/swarm.py at 388d457 is byte-identical to the one tested (cmp). Every finding below was observed on 767644e. Nothing under /home/user/asoc-autom was modified and nothing was pushed.

Of about 120 single damages, 17 findings stand: 4 breaks, 11 misleads, 2 friction. The two worst for an owner who edits by hand: (1) `claim` crashes with a traceback when holds/<line> is a folder, or when holds/ has vanished because its README was deleted; (2) a stop typed above the existing line in limits.conf is ignored ("0 of 6", `acquired`), and a mistyped max_per_day silently reads as 40.

Each fix was applied to a scratch copy of the tool and re-run against the same damage; the combined diff (346 lines) is in the artifacts. It is one tested patch, not a merge request: three choices in it are judgement calls the repository may want to make differently (an unreadable hold lapsing after one lease instead of standing for ever; both ceilings failing closed; the journal-edit sensor reading git history).

Already fixed in 767644e, so not reported: a free-text or seconds-format hold being taken over at once, release/renew without a session acting on anyone's hold, sync not telling a displaced holder, rule changes not announced, a draw offered at the ceiling, `| head` tracebacks, one journal edit leaving check red for ever.

Tested and sound: a line with no '---' block, an unclosed block, duplicate keys, a status typo, a non-numeric priority, non-existent anchors, a missing mark kind, a renamed or deleted line while held, an empty lines/, a 200-line or field-less journal entry, an edited text with its manifest intact, CRLF files, running from a subdirectory or by absolute path, and every command under Python 3.8.20.

## [breaks] A folder at holds/<line> is invisible to brief, status and check, and `claim` on that line crashes

**Where:** tools/swarm.py load_holds (l.264 `or not path.is_file(): continue`), write_hold (l.665), cmd_claim

**Evidence:** Clone a: `mkdir holds/why-the-firing-squad; printf 'by: human\nsession: abc123\nsince: 2026-11-28T14:05Z\nuntil: <now+2h>\n' > holds/why-the-firing-squad/hold; git add -A; git commit; git push`. Clone b: `brief` first line `live holds: 0 of 6 (nobody)`, no mention of the hold anywhere (grep count 0); `check` -> `check: ok`; `python3 tools/swarm.py claim why-the-firing-squad --by codex` -> `IsADirectoryError: [Errno 21] Is a directory: '.../holds/why-the-firing-squad'`, exit 1. Nobody can claim that line with the tool until the folder is removed by hand, and nothing says so.

**Proposed fix:** In load_holds, stop skipping non-files:
```
        if path.name == "README.md" or path.name.startswith("."):
            continue
        if path.is_file():
            meta, problems = parse_fields(read(path))
        else:
            meta, problems = {}, ["is a folder; a hold is one plain file named after the line (holds/README.md)"]
```
and in cmd_claim, after the live check:
```
        if (ROOT / "holds" / hold_id).is_dir():
            print(f"not acquired: holds/{hold_id} is a folder. Remove it (git rm -r holds/{hold_id}), sync, claim again")
            return 1
```
Re-run with this: brief lists it as illegible and held; claim prints `not acquired: the-companion is held by unknown until ...`, no traceback.

## [breaks] Deleting holds/README.md while no hold is live removes holds/ from every checkout, and every `claim` then crashes

**Where:** tools/swarm.py write_hold (l.662-668)

**Evidence:** Clone a: `git rm holds/README.md; git commit -m 'Delete holds/README.md'; git push`. Clone b after `brief` (fast-forward): `ls -d holds` -> `No such file or directory`; `python3 tools/swarm.py claim why-the-firing-squad --by human` -> `FileNotFoundError: [Errno 2] No such file or directory: '.../holds/why-the-firing-squad'`, exit 1; `check` -> `check: ok`. Same in a fresh clone. The same thing happens whenever the last hold is released after the README has gone.

**Proposed fix:** One line in write_hold, before the write:
```
    path = ROOT / "holds" / hold_id
    path.parent.mkdir(exist_ok=True)  # git keeps no empty folder: holds/ goes when its last file does
```
Re-run: `acquired why-the-firing-squad | session 6d4851 | ...`.

## [breaks] limits.conf: a stop added above the existing line is ignored, and a mistyped max_per_day silently reads as 40

**Where:** tools/swarm.py load_limits (l.163-176): the last occurrence wins; only max_live_holds fails closed

**Evidence:** (a) Owner prepends `# Louis: stop for tonight` / `max_live_holds: 0` to limits.conf, leaving the original `max_live_holds: 6` further down (grep shows `2:max_live_holds: 0`, `9:max_live_holds: 6`), commits, pushes. Peer: `brief` -> `CHANGED on the medium since your last checkpoint: limits.conf...` then `live holds: 0 of 6 (nobody)`; `claim why-the-firing-squad --by codex` -> `acquired why-the-firing-squad | session 6640a8`. Conflict markers left around `max_live_holds: 0` / `max_live_holds: 6` give the same 6, unreported.
(b) `sed -i 's/^max_per_day: 40$/max_per_day: none today/' limits.conf`, pushed: peer's brief still says `contributions today: 1 of 40`, claim -> `acquired`. `max-per-day: 0`, `max_per_day: ten`, `max_open: none` likewise read as the defaults with no report. limits.conf itself says of max_per_day: "A ceiling on concurrency is not a ceiling on spending; this one is."

**Proposed fix:** In load_limits:
```
        if m:
            key, value = m.group(1).lower(), int(m.group(2))
            limits[key] = min(value, limits[key]) if key in seen else value  # given twice: the lower holds
            seen.add(key)
    limits["missing"] = [k for k in DEFAULT_LIMITS if k not in seen]
    limits["unreadable"] = "max_live_holds" in limits["missing"] or "max_per_day" in limits["missing"]
```
and in checkpoint replace the `unreadable` message with:
```
    if limits.get("missing"):
        out.append("limits.conf does not give " + ", ".join(limits["missing"]) + " as a plain number (e.g. 'max_live_holds: 6'): "
                   + ("read as a stop until it does." if limits["unreadable"] else "the default is used."))
```
Re-run: the prepended stop gives `live holds: 0 of 0` and STOP; the mistyped max_per_day gives `limits.conf does not give min_open, max_per_day as a plain number ...: read as a stop until it does.`

## [breaks] With a manifest deleted, emptied, re-tabbed or missing a row, an edited text passes `check: ok`; files added to texts/ or prompts/ are never checked

**Where:** tools/swarm.py manifest_mismatches (l.521-533); AGENTS.md table 'The texts as received ... `check` compares every byte'

**Evidence:** Scratch clone of 767644e: `sed -i '0,/ the /s// teh /' texts/automate-asocial/translation.md; git rm -q texts/manifest.tsv; python3 tools/swarm.py check` -> `check: ok`, exit 0; `brief --offline` has 0 lines with BROKEN or texts/. Same `check: ok` with the edit plus `sed -i '/translation.md/d' texts/manifest.tsv` (row removed), plus `sed -i 's/\t/  /g' texts/manifest.tsv` (tabs to spaces), and with `: > texts/manifest.tsv`. Adding `texts/automate-asocial/notes.md` and `prompts/2026-11-29-new.md` (which becomes an anchored 'verbatim prompt') -> `check: ok`. With the manifest intact the same edit is caught (`BROKEN: texts/automate-asocial/translation.md no longer matches ...`).

**Proposed fix:** Replace the body of manifest_mismatches so that an absent, unreadable or incomplete manifest is itself a mismatch:
```
    for folder in ("texts", "prompts", "sources"):
        manifest, listed = ROOT / folder / "manifest.tsv", set()
        for row in read(manifest).splitlines():
            cells = [c.strip() for c in row.split("\t")]
            if not row.strip() or row.startswith("#") or cells[0] == "path":
                continue
            if len(cells) < 2 or not re.match(r"^[0-9a-f]{40}$", cells[1]):
                out.append((f"{folder}/manifest.tsv", f"has a row that cannot be read (path, TAB, blob id): {row[:50]!r}"))
                continue
            listed.add(cells[0])
            rel = f"{folder}/{cells[0]}"
            if git("hash-object", "--", rel)[1] != cells[1]:
                out.append((rel, f"no longer matches {folder}/manifest.tsv (...)"))
        if not listed:
            out.append((f"{folder}/manifest.tsv", f"is missing or lists nothing, so {folder}/ is unchecked: restore it from git"))
        if folder != "sources":
            for path in sorted((ROOT / folder).rglob("*")):
                rel = path.relative_to(ROOT / folder).as_posix()
                if path.is_file() and rel not in listed and path.name not in ("README.md", "manifest.tsv", "images.md"):
                    out.append((f"{folder}/{rel}", f"is not listed in {folder}/manifest.tsv: add its row, or remove the file"))
```
Re-run: all four damages give BROKEN lines in brief and exit 1 from check; the undamaged clone still gives `check: ok`.

## [misleads] A pass written under a heading the tool does not recognise disappears without a word: the line still says 'no pass yet'

**Where:** tools/swarm.py HEADING (l.39) and the loop at l.220-227, which reports only headings matching `^###\s+\d{4}-`

**Evidence:** Appending each of these plus a paragraph to lines/why-the-firing-squad.md leaves brief and status unchanged (status row still `| open | 1 | — |`, pressure still `no pass yet: Why the firing squad?`, no illegible line): `### 28/11/2026 | human | pass`, `## 2026-11-28 | human | pass`, `#### 2026-11-28 | human | pass`, `###2026-11-28 | human | pass`, `### Pass, 28 Nov, human`, ` ### 2026-11-28 | human | pass` (leading space), `**2026-11-28 | human | pass**`. Only `| Pass` (capital) and a missing kind are reported. The next participant is told the line has no pass and no reading is ever asked for.

**Proposed fix:** `HEADING = re.compile(r"^\s{0,3}#{2,4}\s*(\d{4}-\d{2}-\d{2})\s*[|·]\s*([\w.+-]+)\s*[|·]\s*([a-z]+)\b", re.I)` and replace the loop:
```
        passes = []
        under_passes = bare = False
        for raw in body.splitlines():
            h = HEADING.match(raw)
            if h and h.group(3).lower() in PASS_KINDS:
                passes.append((h.group(1), h.group(2), h.group(3).lower()))
                bare = False
            elif re.match(r"^##\s+Passes\b", raw):
                under_passes = bare = True
            elif re.match(r"^\s{0,3}#{1,3}(\s|\d)", raw) and (under_passes or re.match(r"^\s{0,3}#+\s*\d", raw)):
                problems.append(f"heading not in the form '### date | who | kind', so what is under it is not seen: {raw[:60]!r}")
                bare = False
            elif bare and raw.strip():
                problems.append(f"writing under '## Passes' with no '### date | who | kind' heading above it: {raw[:40]!r}")
                bare = False
```
Re-run: the `##`, `####`, no-space, leading-space and capitalised forms count as passes (a `[reading]` pressure appears); the dd/mm/yyyy, 'Pass, 28 Nov' and bold forms are reported as illegible. No new report on the undamaged repository.

## [misleads] Any note or correction added after a pass cancels the request for a cold reading

**Where:** tools/swarm.py sense (l.360-364: only the last mark is looked at); AGENTS.md: "`brief` asks for one after every pass"

**Evidence:** Append to lines/why-the-firing-squad.md: `### 2026-11-28 | codex | pass` + text, then `### 2026-11-28 | human | note` + 'Thanks, will look later.' `status --stdout --offline`: `- \`open\` **why-the-firing-squad**: 4 open thread(s): Why the firing squad?` and the row `| open | 1 | 2026-11-28 note (human) |`. There is no `reading` pressure. With the pass alone there is one. lines/README.md says a note is for "anything short, including the owner's own remarks", so the owner thanking a participant un-asks the reading.

**Proposed fix:** ```
        kinds = [k for _, _, k in ln["passes"]]
        at = len(kinds) - 1 - kinds[::-1].index("pass") if "pass" in kinds else -1
        last = ln["passes"][at] if at >= 0 and "reading" not in kinds[at:] else None
        if last:
            add("reading", ...)
```
Re-run: `[reading] why-the-firing-squad: the pass of 2026-11-28 by codex has had no cold reading`.

## [misleads] Files put where marks go, which no loader reads, are passed over in silence; one of them is offered by the draw and cannot be claimed

**Where:** tools/swarm.py load_lines (glob `*.md` only), load_journal, prompt_paragraphs (l.192-197), cmd_status (l.922); no sensor

**Evidence:** `cp lines/why-the-firing-squad.md lines/my-question.txt`, `lines/other-question.MD`, `lines/orphan/README.md`, `echo y > journal/2026-11-28T1500Z-x.txt`: status and brief mention none of them (grep count 0 in both).
`lines/My Question.md` pushed: brief shows `[open] My Question: no pass yet`, and `claim "My Question" --by codex` -> `not acquired: an id is lower-case letters, digits and hyphens`.
`journal/notes.md` is listed in Recent journal as `- notes.md · unknown · — · x` and, sorted by name, stays at the top as the 'newest'.
`prompts/2026-12-01-setup.md` (a second prompt with the same name after its date): `anchors` now prints `setup#1 contention-and-the-shared-file, the-companion, ... Please also look at the firing squad on a ring.` The lines anchored at the original paragraphs are silently re-pointed.
`git add -f STATUS.md; git commit`: 0 mentions in brief and check, and `status` still prints `wrote STATUS.md (generated; git ignores it)`.

**Proposed fix:** One sensor, called from load_state as `"strays": strays()` and emitted in sense as `add("illegible", where, problem)`:
```
def strays() -> list[tuple[str, str]]:
    out = []
    for path in sorted((ROOT / "lines").glob("*")):
        if path.name.startswith("."):
            continue
        if path.is_file() and path.suffix != ".md":
            out.append((f"lines/{path.name}", "is not read as a line: a line is lines/<id>.md"))
        elif path.is_dir() and not (ROOT / "lines" / f"{path.name}.md").is_file():
            out.append((f"lines/{path.name}/", f"is a folder with no line beside it (lines/{path.name}.md)"))
    for path in sorted((ROOT / "journal").glob("*")):
        if path.name != "README.md" and not re.match(r"^\d{4}-\d{2}-\d{2}.*\.md$", path.name):
            out.append((f"journal/{path.name}", "is not named YYYY-MM-DDTHHMMZ-<line>.md: it is unread, or sorts out of order"))
    names = [re.sub(r"^\d{4}-\d{2}-\d{2}-", "", q.stem) for q in (ROOT / "prompts").glob("*.md") if q.name != "README.md"]
    for name in sorted({n for n in names if names.count(n) > 1}):
        out.append((f"prompts/*-{name}.md", f"{names.count(name)} prompts share the name '{name}', so their anchors {name}#N collide: give the later one another name"))
    if git("ls-files", "--", "STATUS.md")[1]:
        out.append(("STATUS.md", "is committed, and it is generated: git rm --cached STATUS.md, commit, sync"))
    return out
```
and in load_lines: `if not re.match(r"^[a-z0-9][a-z0-9-]*$", path.stem): problems.append("its file name cannot be held: rename it to lower-case letters, digits and hyphens")`. Re-run: each of the above is reported.

## [misleads] Every ordinary `release` ends by telling the participant that someone removed its hold

**Where:** tools/swarm.py cmd_release (l.806-808: memory is cleared after cmd_sync has already printed the checkpoint), checkpoint (l.601-602)

**Evidence:** `python3 tools/swarm.py claim why-the-firing-squad --by human` -> acquired; `python3 tools/swarm.py release why-the-firing-squad` prints `medium: ... | live holds: 0 of 6 (nobody) | contributions today: 1 of 40` then `YOUR HOLD on why-the-firing-squad is gone: someone removed it. Read the line again before adding to it.`, exit 0. Also: a holder who releases by hand (`git rm holds/<line>`, which holds/README.md allows) gets the same line at every later sync and brief in that clone.

**Proposed fix:** In cmd_release:
```
    remember(args.id, None)
    rc = cmd_sync(argparse.Namespace(quiet=True))
    if rc != 0:
        remember(args.id, hold["session"])
    return rc
```
and in checkpoint say it once and without blame:
```
        if hold is None:
            out.append(f"YOUR HOLD on {hold_id} is gone: it was removed. Read the line again before adding to it.")
            remember(hold_id, None)  # said once
```
Re-run: release prints only the medium line.

## [misleads] A clone with core.autocrlf=true (the Git for Windows default) reports five untouched texts as BROKEN at every checkpoint

**Where:** tools/swarm.py blob_id (l.86-91) hashes working-tree bytes; .gitattributes has no rule for texts/, prompts/ or sources/

**Evidence:** `git clone -c core.autocrlf=true -b claude/asoc-autom-swarm-setup-05lf22 <remote2.git> x; cd x; git status --short | wc -l` -> 0; `python3 tools/swarm.py check` -> `broken: prompts/2026-11-28-setup.md no longer matches prompts/manifest.tsv (a text kept as received was changed: restore ...`, likewise sources/forwarded-advice-2026-11-28/response.md, texts/automate-asocial/index.md, original.md, translation.md; `check: 5 invariant(s) broken`; `brief --offline` prints 5 BROKEN lines. The files are unchanged in git; the instruction to restore them cannot be carried out.

**Proposed fix:** Compare git's own id for the file instead of the raw bytes: in manifest_mismatches use `git("hash-object", "--", rel)[1] != cells[1]` (included in the manifest fix above). Re-run in the same autocrlf clone: `check: ok`. Alternative without code, verified at 85e3f4d for texts/ and prompts/ only: add `texts/** -text` and `prompts/** -text` to .gitattributes (sources/ would need the same).

## [misleads] A ' #' in a line's needs_owner or title cuts the field off there

**Where:** tools/swarm.py parse_fields l.103 (`raw.split(" #", 1)[0]`), used for the '---' block of lines, sources and journal entries

**Evidence:** `needs_owner: Should PR #12 be merged, or issue #7 closed first? Recommended: merge.` -> brief, under 'Needs the owner': `why-the-firing-squad: Should PR`. `title: Problem #1: why the firing squad?` -> the status table shows the title `Problem`. No illegible report. The owner is shown two words of the question he is asked to decide.

**Proposed fix:** Keep trailing comments for hold files only:
```
def parse_fields(text: str, comments: bool = True) -> ...:
    ...
    for raw in text.splitlines():
        line = raw.strip()
        if comments and not line.startswith("#"):
            line = line.split(" #", 1)[0].rstrip()
        if not line or line.startswith("#"):
            continue
```
and in parse_marked: `meta, problems = parse_fields(parts[0][3:], comments=False)`. Re-run: `why-the-firing-squad: Should PR #12 be merged, or issue #7 closed first?`

## [misleads] One non-UTF-8 byte, a BOM or a blank first line makes the tool say a line has no fields and no sections, and drops it from the queue and from the anchors

**Where:** tools/swarm.py read (l.79-83 returns "" on any decode error), parse_marked (l.119)

**Evidence:** `printf '\nCaf\xe9 society, pasted from Word.\n' >> lines/why-the-firing-squad.md` -> brief: `[unmined] 2 place(s): no line is anchored at: fn-12, fn-14`, `[illegible] lines/why-the-firing-squad.md: no '---' block of fields at the top`, `status '' is not one of seed, open, resting, closed`, `'## Question' appears 0 times (a merge kept both sides, or it was removed): tidy by hand`. All three statements are false of the file; the real cause (one byte) is never named. Prefixing a UTF-8 BOM, or inserting one blank line before the first `---`, gives the same first two messages. In a hold file a BOM gives `unreadable line: '﻿by: human'` and `check` says `does not say who holds it (by, session)`.

**Proposed fix:** ```
def read(path: Path) -> str:
    try:
        return path.read_text(encoding="utf-8-sig", errors="replace")
    except OSError:
        return ""
```
in parse_marked, first line: `text = text.lstrip()`; and after parsing: `if "�" in parts[1]: problems.append("has bytes that are not UTF-8 (shown as �): save the file again as UTF-8")`. Re-run: the line keeps its fields, status and anchors, with the single report `has bytes that are not UTF-8 ...`.

## [misleads] When the owner hand-edits a held line near where its holder is editing, the union merge duplicates the threads and nothing reports it

**Where:** .gitattributes `lines/*.md merge=union`; tools/swarm.py load_lines (thread count at l.254; SECTIONS check catches only repeated headings)

**Evidence:** Holder a claims why-the-firing-squad. Owner (clone b, no hold, as the web UI would) ticks thread 2 and sets `priority: 2`, pushes. Holder ticks thread 1, sets `status: resting`, adds a pass, `sync` -> `synced (rebased onto the medium)`. The file now has both threads twice, once ticked and once not: `- [ ] State in three sentences...`, `- [x] The history as the article gives it...`, `- [x] State in three sentences...`, `- [ ] The history...`. brief reports only `'status' given twice` and `'priority' given twice ... using the last`. The duplicated threads are unreported and the open-thread count is two too high. 'The last' is the holder's side, so the owner's `priority: 2` loses to a `priority: 1` the holder never touched (status row shows P 1).

**Proposed fix:** In load_lines:
```
        ticks = re.findall(r"^\s*[-*] \[[ xX]\] (.+?)\s*$", body, re.M)
        for tick in sorted({t for t in ticks if ticks.count(t) > 1}):
            problems.append(f"a thread appears {ticks.count(tick)} times (a merge kept both sides?): keep one: {tick[:40]!r}")
```
Re-run on that merged file: two `a thread appears 2 times ...` reports beside the two field reports. The overridden field is already reported; no change proposed there.

## [misleads] A journal entry edited or deleted through the web UI is never noticed

**Where:** tools/swarm.py unpushed_problems (l.552-557) looks only at commits not yet pushed by this clone; AGENTS.md table 'Nothing silently disappears: the journal is append-only'

**Evidence:** Clone a: `sed -i 's/thirty-three first lines/thirty first lines/' journal/2026-11-28T1429Z-protocol.md; git commit -am ...; git push` (plain git, which is what a web-UI commit amounts to). Clone b: `sync` -> `synced (fast-forwarded)`; `check` -> `check: ok`; `brief --offline` has 0 lines naming the entry. The same edit made in clone c and pushed with `sync` is refused (`a journal entry already on the medium is rewritten or deleted. Restore it ...`), so the rule binds only participants who use the tool.

**Proposed fix:** Add to the strays() sensor above, a pressure that the rule in journal/README.md ('a later entry says so') relieves:
```
    said = "\n".join(read(q) for q in (ROOT / "journal").glob("*.md") if q.name != "README.md")
    for name in sorted(set(git("log", "--diff-filter=MD", "--name-only", "--format=", "--", "journal/")[1].splitlines())):
        base = name.rsplit("/", 1)[-1]
        if base and base != "README.md" and base not in said:
            out.append((name, f"was changed or deleted after it was written: add an entry that names {base} and says what changed"))
```
Re-run: `[illegible] journal/2026-11-28T1429Z-protocol.md: was changed or deleted after it was written: ...`; adding an entry that names the file clears it (count 0). Caveat: it reads git history, so a shallow clone sees less.

## [misleads] From a detached HEAD, claim and sync retry for 12 seconds and then blame the medium

**Where:** tools/swarm.py branch (l.448-449) returns 'HEAD'

**Evidence:** `git checkout --detach HEAD` (how many harnesses check out a revision), then `python3 tools/swarm.py claim why-the-firing-squad --by codex` -> after `real 0m12.073s`: `not acquired: why-the-firing-squad (the medium kept moving; read \`brief\` again)`. `brief` prints `medium: origin/HEAD | ...`. `sync` -> `not pushed: the medium kept moving; run sync again`, exit 1. The medium had not moved; no retry can succeed. Nothing was damaged (the hold commit was undone).

**Proposed fix:** ```
def branch() -> str:
    name = git("rev-parse", "--abbrev-ref", "HEAD")[1]
    if name in ("", "HEAD"):
        sys.exit("this checkout is on no branch (detached HEAD), so it has no medium to read or push to: "
                 "`git switch <the branch you were started on>`, then run this again")
    return name
```
Re-run: that message at once, exit 1.

## [misleads] Nothing tells the owner how to answer a needs_owner; answering in the field keeps the line blocked with the answer shown as the question

**Where:** lines/README.md 'Fields' paragraph; AGENTS.md 'needs me' row and the paragraph under 'What is conserved'; brief's 'Needs the owner' heading

**Evidence:** `grep -rn needs_owner AGENTS.md lines/README.md README.md` gives only: what participants put in the field, and "while it is filled in, the line cannot be held". Owner replies in place: `needs_owner: master, pushed to directly. Yes to both.` in lines/medium-and-authority.md -> brief: `Needs the owner (only the owner can decide these; do not work around them):` ... `medium-and-authority: master, pushed to directly. Yes to both.` The line stays unholdable and the decision is listed as an open question.

**Proposed fix:** Append to the `needs_owner` sentence in lines/README.md: "To answer, the owner empties the field and writes the decision as a `### <date> | human | note` under Passes. An answer typed into the field itself still reads as a question and keeps the line blocked." And change the heading printed by cmd_brief to: `Needs the owner (only the owner can decide these; to answer, empty the line's needs_owner and add a note under Passes):`

## [friction] A hold the tool cannot read never lapses: one stray file takes a slot for ever, and six stop the swarm with nothing an agent may do

**Where:** tools/swarm.py load_holds (l.267-278 `"live": until is None or until > now()`), cmd_claim (l.719-722), parse_fields (case- and indent-sensitive keys); holds/README.md 'A hold whose `until` cannot be read stands until a person fixes or deletes it'

**Evidence:** Pushed by hand to a scratch medium: `holds/.DS_Store` (binary), `holds/the-companion` = 'back at 5 - Louis', `holds/signals-and-midpoints` = `By: human / Session: x / Until: 2026-11-28T15:00Z` (capital keys), `holds/a-society-of-words` with `until: 2026-11-28T17:05+00:00`, `holds/map-and-tracing` with `until: 17:00`, `holds/tired-of-trees` with `until: 2027-11-28T17:05Z` (a slip in the year, valid and unreported). Peer: `live holds: 6 of 6 (3 human, 3 unknown)`, `No draw: limits.conf allows no new hold just now.`, no `[stranded]`; `claim why-the-firing-squad` -> `not acquired: 6 live holds, and limits.conf allows 6`; `claim the-companion` -> `... its 'until' cannot be read, so it stands. Its holder, or a person, must fix or delete it`; `check: 3 invariant(s) broken`. None of the six ever lapses. Tab-indented fields are also read as no fields. The seed's opposite fault (such a hold taken over at once) was real; this is the other extreme.

**Proposed fix:** Give an unreadable mark one ordinary lease from its last commit, then let it lapse. In load_holds:
```
    hours = load_limits()["hold_hours"]
    ...
        until = unstamp(meta.get("until", ""))
        readable = until is not None
        if not readable:
            ts = git("log", "-1", "--format=%ct", "--", f"holds/{path.name}")[1]
            until = (dt.datetime.fromtimestamp(int(ts), dt.timezone.utc) if ts.isdigit() else now()) + dt.timedelta(hours=hours)
            problems.append(f"no readable 'until' (write it as 2026-11-28T17:05Z): it stands for {hours}h from its last commit, to {stamp(until)}, and can be taken over after that")
        elif until > now() + dt.timedelta(hours=max(24, 4 * hours)):
            problems.append(f"'until' is {meta['until']}, more than a day away: a slip in the date?")
        ... "until": meta.get("until", "") if readable else stamp(until), "live": until > now(), "readable": readable,
```
skip dotfiles (`path.name.startswith(".")`), delete the `not current["readable"]` refusal in cmd_claim (the live check covers it), and in parse_fields use `line = raw.strip()`, `([A-Za-z_][\w-]*)\s*:` and `key = m.group(1).lower()`. holds/README.md: "A hold whose `until` cannot be read stands for `hold_hours` from its last commit, then lapses like any other; `brief` reports it meanwhile." Re-run: the note and the folder show `held by unknown until 2026-11-28T17:35Z` and refuse a claim until then; the BOM, indented, capitalised hold reads as `human until 23:00Z`; .DS_Store is ignored; the 2027 hold is reported.

## [friction] An ordinary commit message containing 'generated by' is refused as AI attribution, and the refusal does not say which words

**Where:** tools/swarm.py ATTRIBUTION (l.40), unpushed_problems (l.547-548)

**Evidence:** `git commit -am "signals-and-midpoints: thread for a table generated by a script"; python3 tools/swarm.py sync` -> `not pushed: put these right first (nothing has left your clone):` / `  commit 8c09028 carries AI attribution in its message: reword it`, exit 1. The participant must guess the offending words and rewrite history to push at all.

**Proposed fix:** ```
ATTRIBUTION = re.compile(r"^\s*co-authored-by:|^\s*claude-session:|claude\.ai/code|generated (with|by) \[?"
                         r"(claude|chatgpt|codex|copilot|gemini|cursor|antigravity|an? (ai|llm)\b)", re.I | re.M)
...
        found = ATTRIBUTION.search(body)
        if found:
            out.append(f"commit {h} carries AI attribution in its message ({found.group(0).strip()!r}): reword it")
```
Re-run: the 'generated by a script' commit syncs; a commit with `Co-Authored-By: Claude <noreply@anthropic.com>` is refused with `('Co-Authored-By:')`. The new pattern still matches `Claude-Session:` and `Generated with [Claude Code]` lines and `Generated by ChatGPT` (checked in isolation).
