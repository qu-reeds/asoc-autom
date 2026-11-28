---
title: Proving the rule: followed cold, raced, damaged by hand, read against its sources
status: open
priority: 2
anchors: setup#6, setup#12, setup#37, going-quiet#1, going-quiet#2
needs: shell
needs_owner:
---

## Question

Does the rule in `AGENTS.md`, with its tool, do what it says: when a stranger follows it, when participants race, when a person edits the files carelessly, and when it is read against the article it quotes and the prompt it answers?

## Why it matters

The owner asked for something that routes around a person's edits and a dead session (setup#6), that rests on practices known to work (setup#12), and that can be switched off at any point (setup#37). Those are claims about behaviour, and they can be tested.

## Where it stands

The setup session first tried to answer this with six testers run from a private workflow. That was the wrong shape, and the owner said so (going-quiet#1). The testers had briefs of their own and no checkpoint, so they could not be slowed or brought to rest through the files; only two ran at a time; and the setup session twice changed the repository under them, after which each re-ran everything. What they found was good: the first (a stranger following the rule cold) reported two dozen defects in twelve minutes, the second (careless edits by hand) seventeen more with a tested patch, and both sets are fixed in `tools/swarm.py`. The cost was not: the second took forty minutes, and three of the six had not started when the queue was abandoned.

What was not run is below, as threads small enough for one session each.

## Threads

- [x] Followed cold by a stranger: done, and its findings fixed (journal, 28 November).
- [x] Damaged by hand (about 120 single damages): done; the tester's patch is merged. Still open from it: nothing tells the owner how to answer a `needs_owner` except `lines/README.md`.
- [ ] Raced: the tester of concurrent claims had not reported when this was written. Its test file and findings are to be added here when they are in hand.
- [ ] Every quotation of the article and of the prompts in `README.md`, `AGENTS.md` and `lines/`, checked against the texts character for character, with its anchor. Better built as a sensor in `tools/swarm.py` than done once by hand: it will go wrong again.
- [ ] Every relative link in the Markdown files leads somewhere. Also better as a sensor.
- [ ] The README's table "Why it is laid out this way": is any row a stretch of the article, of the kind p62 warns against?
- [ ] The hunt for a hidden centre: the tool, the status page, the owner, the seed written by one session, the single branch, the draw, priorities. For each: a real problem, a stated exception, or fine?
- [ ] Which instruction files each harness really reads (Claude Code, Gemini CLI and Antigravity, Codex, ChatGPT with a repository connector), from their current documentation; and whether `@AGENTS.md` at the top of `CLAUDE.md` works as assumed.
- [ ] Whether GitHub renders the mathematics and the raw HTML of `texts/automate-asocial/*.md`, and whether it honours `merge=union` when it merges a pull request.
- [ ] The owner's setup prompt paragraph by paragraph: for each thing asked, forbidden or hoped for, is it honoured, half honoured, ignored or contradicted? Cite the file.
- [ ] A checkpoint that needs no model: a hook in the harness that fetches the medium every few minutes and speaks only when `limits.conf`, the rule, or the participant's own hold has changed. Claude Code has hooks; what have the others?

## Passes
