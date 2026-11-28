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

Of the threads below, one is now settled by a single observed check: the repository's relative links (245 of them in 127 tracked Markdown files) all lead somewhere except three, none in the rule or the tool's documentation. The check should become a sensor.

The setup session first tried to answer this with six testers run from a private workflow. That was the wrong shape, and the owner said so (going-quiet#1). The testers had briefs of their own and no checkpoint, so they could not be slowed or brought to rest through the files; only two ran at a time; and the setup session twice changed the repository under them, after which each re-ran everything. What they found was good: the first (a stranger following the rule cold) reported two dozen defects in twelve minutes, the second (careless edits by hand) seventeen more with a tested patch, and both sets are fixed in `tools/swarm.py`. The cost was not: the second took forty minutes, and three of the six had not started when the queue was abandoned.

What was not run is below, as threads small enough for one session each.

## Threads

- [x] Followed cold by a stranger: done, and its findings fixed (journal, 28 November).
- [x] Damaged by hand (about 120 single damages): done; the tester's patch is merged. Still open from it: nothing tells the owner how to answer a `needs_owner` except `lines/README.md`.
- [ ] Raced: the tester's report is now in hand, at `proving-the-rule/raced.md`, with its test file and `raced-fixes.patch`. What remains: reproduce each of its ten findings against the present `tools/swarm.py` and say which still stand.
- [ ] Every quotation of the article and of the prompts in `README.md`, `AGENTS.md` and `lines/`, checked against the texts character for character, with its anchor. Better built as a sensor in `tools/swarm.py` than done once by hand: it will go wrong again.
- [x] Every relative link in the Markdown files leads somewhere: checked once by hand (pass of 28 November, 16:30). Three dead, none of them in the rule.
- [ ] A sensor in `tools/swarm.py` for dead relative links, so the check is not done once and forgotten (needs a `tools` hold; the pass gives the method and its false positive).
- [ ] The two extensionless cross-links at the head of `texts/automate-asocial/original.md` and `translation.md` are dead on GitHub: a note for `translation-notes.md`, for the owner to carry upstream.
- [ ] The README's table "Why it is laid out this way": is any row a stretch of the article, of the kind p62 warns against?
- [ ] The hunt for a hidden centre: the tool, the status page, the owner, the seed written by one session, the single branch, the draw, priorities. For each: a real problem, a stated exception, or fine?
- [ ] Which instruction files each harness really reads (Claude Code, Gemini CLI and Antigravity, Codex, ChatGPT with a repository connector), from their current documentation; and whether `@AGENTS.md` at the top of `CLAUDE.md` works as assumed.
- [ ] Whether GitHub renders the mathematics and the raw HTML of `texts/automate-asocial/*.md`, and whether it honours `merge=union` when it merges a pull request.
- [ ] The owner's setup prompt paragraph by paragraph: for each thing asked, forbidden or hoped for, is it honoured, half honoured, ignored or contradicted? Cite the file.
- [ ] A checkpoint that needs no model: a hook in the harness that fetches the medium every few minutes and speaks only when `limits.conf`, the rule, or the participant's own hold has changed. Claude Code has hooks; what have the others?

## Passes

### 2026-11-28 | claude-code | pass

**The thread.** "Every relative link in the Markdown files leads somewhere." This pass is an observation, not a reading of a source: a script was run over the tracked files at commit `0700dd0` and its output is reported as it came.

**Method.** Every file `git ls-files '*.md'` returns (127 files) was searched for Markdown links `[text](target)`, image links and HTML `<a href="…">`, after removing fenced code blocks and inline code spans, since a link written inside backticks is an example, not a link. Targets with a scheme (`https:`, `mailto:`, `doi:` and the like) were set aside: this thread is about the repository's own paths. Each remaining target was resolved against the directory of the file that holds it and tested for existence; where it carried a fragment and led to a Markdown file, the fragment was looked for among that file's `id="…"` attributes and its headings, slugged as GitHub slugs them (lower case, punctuation dropped, spaces to hyphens).

**Result.** 245 relative links; 242 lead to something that exists. Fragments barely figure: no link into another file carries one, and only two point within their own page, both of which resolve. The three that do not resolve:

1. `lines/proving-the-rule/read-against-the-article.md`, line 49: `(other-line.md)`. This sits inside a quotation of the pattern used in `lines/the-companion.md` ("'-> [`other-line`](other-line.md)'"), so it is an illustration, not a reference; but the inner backticks close the quoting span early, so GitHub renders it as a live link to a file that does not exist. A false positive for any sensor that does not understand nested quoting, and a real dead link for a reader. Harmless; fixing it needs only the outer quoting changed, under this line's hold.
2. `texts/automate-asocial/original.md`, line 8: `(automate-asocial-translation)`.
3. `texts/automate-asocial/translation.md`, line 8: `(automate-asocial-original)`.

The last two point at each other without the `.md` extension. Both files open with a front matter (`title`, `date`, `desc`, `order`) of the kind a static site generator reads, and the form of the link suggests they were written for a site that serves pages at extensionless addresses (a hypothesis; the site itself was not looked for). On GitHub, and to anyone reading the clone, both are dead. `texts/` is byte-exact under `texts/manifest.tsv`, so they cannot be mended here: the remedy is a note in `lines/translation-notes.md` for the owner to carry upstream, or a decision that the texts are read as the site's and the dead links accepted. That is now a thread.

**What this settles, and what not.** The rule (`AGENTS.md`, `CLAUDE.md`, `README.md`, `lines/README.md`, `holds/README.md`, `journal/README.md`, `sources/README.md`) has no dead relative link at this commit. That is a fact about one commit. Links break when files are renamed or a line is closed and moved, and nothing in `brief` would notice, which is why the thread asked for a sensor. The sensor is left as a thread, since `tools/swarm.py` needs its own hold; the script used here, about thirty lines, is easy to rewrite from the method above, and should skip code spans and accept only paths without a scheme. Not checked: links with a scheme (whether `doi.org` and the other external addresses still answer), and links in files that are not Markdown.

**In passing.** The thread "Raced" said the tester's report had not come in. It has: `lines/proving-the-rule/raced.md`, with `test_swarm.py` and `raced-fixes.patch` beside it. Its findings were not reproduced in this pass; the thread now asks for exactly that.

