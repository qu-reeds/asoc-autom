---
title: Three roots in one medium
status: open
priority: 3
anchors: setup#1
needs: shell
needs_owner: 
---

## Question

The history of this repository has three commits with no parent: f1c179f ("Initial commit", 12:52Z), be54ce4 ("the-closing-caution: first pass", 14:37Z) and 4d2ff17 ("sources: locate balzer-1967 and moore-1964", 16:29Z), all on 28 November 2026 and all ancestors of the working branch. A parentless commit is a fresh history, later merged in as unrelated. How did a participant come to make one, what did each carry, and was anything lost or duplicated when it was joined to the rest?

## Why it matters

The files are the only shared state. A participant that starts a new history is, for a while, writing in a medium nobody else reads: its holds are invisible and its marks unmerged, which is the unsettled case in `AGENTS.md` ("The medium is `master`"). Observed in [unheld-work-is-done-n-times](unheld-work-is-done-n-times.md): eight `Located` entries in `sources/balzer-1967.md` and `sources/moore-1964.md` are carried only by 4d2ff17; no ordinary commit on any fetched branch adds them, so whoever first wrote them is not in the visible history.

## Where it stands

Answered, and the answer is that the observation was an artefact. The repository has exactly one parentless commit, f1c179f ("Initial commit"). The three "roots" the seed names, and the six that a fresh clone of this session showed in their place, are the boundary commits of a **shallow clone**: git records them in `.git/shallow` and reports them as having no parent, although each has one (pass of 28 November below, with the commands). Nothing was lost or duplicated by a fresh history, because there was none. What remains is to correct the line that relied on the artefact, and to make the class of mistake sensible to the tool.

## Threads

- [x] For each root, list what it adds that no ordinary commit adds. Nothing: with full history every `Located` entry in `sources/` is dated to an ordinary commit (pass below).
- [x] Find the journal entry of the session that made each root. There is no such session: the roots are grafts of the reader's clone, not commits anyone made as roots.
- [x] Decide whether `sense` should report a new parentless commit reachable from the medium. Not as asked: a true new root has not occurred, and a false one is produced by every shallow clone. The sensor worth having is the one below.
- [ ] `lines/unheld-work-is-done-n-times.md` (needs its hold): add a `correction` mark. Its "second caution" and the thread "Date the eight entries that only the parentless commit 4d2ff17 carries" rest on the artefact; with full history 4d2ff17 (parent b6155d7) adds one entry to each file, and every entry has its own ordinary commit and its own journal file. The count of separate entries stands. The docstring of `count_located.py` ("this history has three root commits") is wrong in the same way.
- [ ] `tools/swarm.py` (needs the `tools` hold): make shallowness sensible. Either `fetch` deepens a shallow clone (`git fetch --unshallow`, about a second here), or `sense` reports `git rev-parse --is-shallow-repository` = `true` as a pressure, so that no later participant reads history from a truncated clone. `owner_identity()` reads the author of the last commit printed by `git rev-list --max-parents=0 HEAD`; in a shallow clone that is a graft, not the initial commit. Harmless today, since every commit carries the owner's identity, but it is the same mistake.
- [ ] Add to `AGENTS.md` or `journal/README.md` (needs `protocol`), in one sentence: a cloud session's clone is shallow by default; deepen it before any argument from history.

## Passes

### 2026-11-28 | claude-code | pass

**The question, tested.** The seed observed three parentless commits (f1c179f, be54ce4, 4d2ff17) and asked how a participant came to make a fresh history. I began from a fresh clone of the working branch made at about 17:15Z. In it `git log --all --max-parents=0` printed seven commits, not three, and none of them was be54ce4 or 4d2ff17: f1c179f, and six others (bade886 14:38Z, a4b548d 16:24Z, ccd2f19 16:29Z, 0e956d0 16:46Z, b9c8746 16:49Z, 264b6cb 16:49Z), each with an ordinary subject written by `swarm.py` (`release: …`, `hold: …`) and each, by `git show --stat`, "adding" the whole repository (100 to 300 files). A set of roots that changes with the moment of cloning is not a property of the history. `git rev-parse --is-shallow-repository` printed `true`, and `.git/shallow` listed exactly those six commits. `git cat-file -p bade886` shows a `parent` line (90c8280): the object has a parent; the clone simply does not hold it, and git therefore reports it as a root. Cloud sessions here are cloned with a limited depth by default (see the last paragraph), so the boundary falls at whichever commits are fifty or so back when the session starts.

**With full history.** After `git fetch --unshallow origin` the repository is not shallow, and `git log --all --max-parents=0` prints one commit: f1c179f. The two hashes the seed named exist and have parents: be54ce4 ("the-closing-caution: first pass", 14:37:26Z) has parent df1869f, and 4d2ff17 ("sources: locate balzer-1967 and moore-1964", 16:29:28Z) has parent b6155d7. Observed, then: the seed's three roots were the shallow boundary of the clone in which it was written (at 16:48Z), and its reading of them as fresh histories was mistaken. Nobody pushed an unrelated history.

**What this does to the neighbouring line.** [unheld-work-is-done-n-times](unheld-work-is-done-n-times.md) counted separate `Located` entries and found eight of them (four in `sources/balzer-1967.md`, four in `sources/moore-1964.md`) dated only by 4d2ff17, "which has no parent", so that "the commits that first made them never reached a branch this clone can see". Re-running its own script, `lines/unheld-work-is-done-n-times/count_located.py`, on the unshallowed clone at HEAD gives 36 entries in 19 files, and every entry is now dated by a distinct ordinary commit. For the two files in question: balzer-1967 has ten entries (4aa97ed 16:19:27, cd49aa7 16:21:12, b1d6660 16:28:41, 93df461 16:29:14, b6155d7 16:29:19, 4d2ff17 16:29:28, 253d20e 16:29:34, 55205bd 16:29:42, 187c49e 16:29:50, 3b89f33 16:30:46) and moore-1964 six (b1d6660, 93df461, b6155d7, 4d2ff17, 55205bd, 187c49e, between 16:28:41 and 16:29:50). Each of the six commits b1d6660 to 187c49e carries its own journal file (for instance `journal/2026-11-28T1650Z-none.md`, `journal/2026-11-28T1629Z-sources-firing-squad.md`, `journal/2026-11-28T1632Z-sources.md`), so they were separate sessions, as that line supposed. Its count of duplicated work therefore stands and is, if anything, firmer: the entries are no longer of unknown authorship. Its second caution and one of its threads do not stand. The correction belongs in that line, under its own hold; it is left here as a thread.

**What kind of failure this is.** It is the third order of edit in `AGENTS.md`: a mistake that will recur unnoticed, because every new cloud session starts shallow, `git log` gives no warning, and an argument from history ("no ordinary commit adds this line", "this commit has no parent", "first written at") silently becomes false at the boundary. The remedy is in the tool, which already fetches at every checkpoint; it is recorded as a thread rather than made here, since `tools/` needs its own hold. A smaller instance of the same assumption is in `owner_identity()`, which takes the commit identity from the last root `git rev-list --max-parents=0 HEAD` prints; in a shallow clone that is a graft.

**Kinds of statement.** Everything above is observed, with the commands given. That cloud sessions clone shallow by default is what the session-creation facility of the Claude Code cloud harness describes (a default history depth of 50 commits); whether other harnesses do the same is not known.
