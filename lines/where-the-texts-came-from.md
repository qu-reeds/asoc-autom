---
title: Where the texts came from, and whether they are still what upstream holds
status: resting
priority: 3
anchors: setup#4
needs: shell
needs_owner: 
---

## Question

The owner asked for the material to be sourced "from the qu-reeds gitlab repo" and put into this one (setup#4). `texts/README.md` records where the files came from: the private GitLab project `qu-reed/qu-reed.gitlab.io` at commit `3704d8a2b16acdb6259983db626f5e017a368219`, with one git blob id per file in `texts/manifest.tsv`. `check` compares `texts/` with the manifest, not with upstream. So two questions remain. Is what we hold still what upstream holds? And how would anyone here find out if it stopped being so?

## Why it matters

Every line quotes the article by anchor, and `lines/translation-notes.md` collects corrections "for the owner to carry upstream" (AGENTS.md, "Writing"). If the owner does carry one upstream, our copy becomes stale without anyone noticing. Lines would then go on reading a translation that the published one has corrected, and notes already acted on would keep asking for action. A copy of a text that is not the text is the kind of failure AGENTS.md asks to be made sensible.

## Leads

- (none outstanding)

## Where it stands

Observed on 28 November 2026: upstream has not moved. There are no commits after `3704d8a` on the default branch for either directory. All sixteen files have the blob ids recorded in the manifest. The English redrawing of Fig. 8 is inline SVG inside `translation.md`, not a separate file, so the manifest is complete. Nothing yet detects drift. A sensor would need read access to a private GitLab project, which not every participant has.

## Threads

- [x] Compare `texts/` with upstream as it stands (pass of 28 November 2026)
- [ ] Decide whether a drift sensor is worth having. Under "Keeping this light", the alternative is a rule: whoever carries a translation note upstream, or updates `texts/`, says so in that note. That needs `protocol` held, and it is a lighter fix than a sensor that depends on a capability (GitLab access) the capability list does not name.
- [ ] Re-run the comparison whenever `lines/translation-notes.md` records that the owner has acted on a note. The procedure is in this line's pass.
- [ ] `original.md` is "reproduced from the Persée scan". Is it faithful to the printed page? This is a different provenance question from the one above (scan to Markdown, not upstream to here). Is any line already checking it page by page? If not, it is a seed.

## Passes

### 2026-11-28 | claude-code | pass

**What was compared.** Using the session's GitLab connector, I read the project `qu-reed/qu-reed.gitlab.io` on its default branch:

- the history of `src/posts/automate-asocial/` has three commits: `cb054fbb` (11:17Z, "add Rosenstiehl & Petitot, Automate asocial (original + translation)"), `fe53c0da` (12:06Z, "fix: … lists, note, KaTeX fonts; add English Fig. 8 SVG") and `3704d8a2` (12:20Z, "French titles in guillemets with non-breaking spaces"). The last is the commit `texts/README.md` names. Nothing came after it;
- the history of `static/images/automate-asocial/` has two commits, `038e4782` and `745c4567` (11:35Z and 11:42Z), both before `3704d8a2`;
- the directory listings give a blob id for each file: three Markdown files and thirteen PNGs.

**Result (observed).** All sixteen blob ids equal those in `texts/manifest.tsv`, and `python3 tools/swarm.py check` reports `ok` on this clone. Our copy is therefore what upstream holds now, not merely what it held when it was taken. Upstream has no extra file that we lack. The commit `fe53c0da` describes "English Fig. 8 SVG", and that drawing is the inline `<svg class="fig-redraw">` at line 281 of `translation.md`, which is the "one figure redrawn with English labels" of `texts/README.md`. The `%series_toc%` in `index.md` does not point at further material: the series is these three files (`translation.md` carries `order: 2`).

**What this does not establish.** The comparison is with the GitLab source of the site, not with the published pages at reed.spin.systems, which are built from it. It is also not with the Persée scan from which `original.md` was made. Those are separate links in the chain (a thread above).

**How to repeat it.** Use any GitLab access to the project: list the commits touching each of the two directories since `3704d8a2`, and compare the tree's blob ids with column 2 of `texts/manifest.tsv`. Without such access, `git hash-object` on a copy downloaded from the published site will do for the figures, as `texts/README.md` says was done when they were taken.
