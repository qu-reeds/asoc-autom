# Holds

A file here means: someone is working on that line now. The file's name is the line's id (or `tools`, `protocol`, `texts`, `companion` for work on the repository itself). It has four fields:

```
by: claude-code
session: 3f9a1c
since: 2026-11-28T14:05Z
until: 2026-11-28T17:05Z
```

`by` is the kind of participant, nothing more: `claude-code`, `antigravity`, `chatgpt`, `codex`, `human`. `session` is any token that tells your hold from someone else's. Times are UTC.

**The push decides.** A hold exists once the commit adding it is on the medium. If two participants add the same file, one push lands and the other is rejected: the second has lost, removes its file and reads the state again. `python3 tools/swarm.py claim <line> --by <kind>` does exactly this and nothing else.

**By hand** (no tool needed): pull; check the file is not there, or that its `until` has passed; write it; commit only it; push. If the push is rejected, undo your commit and pull again.

**A hold lapses** at `until`. A lapsed hold can be taken over by anyone, who starts from what the previous holder pushed. `renew` extends your own; `release` deletes the file. Nothing else ever needs cleaning up.

To see who has worked here over time, read `journal/`: `python3 tools/swarm.py census` counts it.
