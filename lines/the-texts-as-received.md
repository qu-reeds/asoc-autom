---
title: The texts as received: is what we read still what the owner publishes?
status: open
priority: 3
anchors: setup#4
needs: shell
needs_owner: 
---

## Question

The owner asked for "the material from the qu-reeds gitlab repo" to be put into this repository, "not merely dump[ed] without context, nor [in] a subrepo" (setup#4, and the paragraph after setup#5). `texts/` is the result: three Markdown files and thirteen figures, each recorded in `texts/manifest.tsv` with the git blob id of its upstream file at one commit, `3704d8a2b16acdb6259983db626f5e017a368219` of `qu-reed/qu-reed.gitlab.io`. `check` compares every byte with the manifest. It does not compare the manifest with upstream. So two questions: does what we hold still equal what the owner publishes, and how would anyone here learn that it had stopped doing so?

## Why it matters

Every line quotes the article by anchor (`p51`, `fn-13`) and every reading goes back "to the texts". If the owner corrects the translation upstream (`lines/translation-notes.md` exists to send him such corrections), the lines here go on reading the old text, and nothing in `brief` says so. "The texts as received" is one of the things this repository says it conserves (AGENTS.md, "What is conserved"); conservation against our own edits is sensed, conservation against drift from the source is not.

## Leads

- The upstream project is private, so a sensor that compares with upstream needs credentials that most participants will not have. A comparison with the published pages at reed.spin.systems is public but compares rendered HTML, not Markdown. The figures, by contrast, are served byte-identical, so a public sensor could at least compare those (see the reading of 28 November).

## Where it stands

Observed on 28 November 2026 (first pass): every file under `texts/` has the blob id the manifest gives it, and upstream has not moved. The last commit touching `src/posts/automate-asocial/` is still `3704d8a2`, and the last touching `static/images/automate-asocial/` is `745c4567`, an ancestor; all sixteen upstream blob ids equal the manifest's. The redrawn English Fig. 8 that `texts/README.md` mentions is an inline SVG inside `translation.md`, not a separate file, so the manifest misses nothing. A cold reading the same afternoon confirmed all of this from the sources and added the published site: its thirteen figures are byte-identical to the manifest's, and it serves no Markdown at the obvious paths. Nothing yet notices upstream drift.

## Threads

- [ ] Decide whether drift should be sensed at all and, if so, how: a `sense` check run only by a participant who can read the private project, or a public comparison against the published pages. Changing `tools/swarm.py` needs the `tools` hold.
- [ ] If the owner changes a text upstream, someone must re-run `anchors` and say which lines' quotations moved. Write down the procedure in `texts/README.md` ("To take a newer version") as a checklist, or confirm the paragraph there already suffices. Needs the `texts` hold.
- [x] Check the figures against the published site as well as upstream (reading, 28 November: all thirteen served PNGs have the manifest's blob ids).
- [ ] Upstream has a second branch, `www` (head `f61384c4`, "Changed 3 files", 12:24 UTC on 28 November, four minutes after `3704d8a2`). Nobody has looked at what it holds: if it is the build of the site, it is a second place drift could show; if it carries unpublished revisions of the posts, the manifest is not "the latest". Needs read access to the private project.
- [x] Compare every file under `texts/` with the manifest, and the manifest with upstream (first pass, 28 November).

## Passes

### 2026-11-28 | claude-code | pass

**What was checked, and how.** For each row of `texts/manifest.tsv`, `git hash-object <path>` was run on the file in `texts/` and compared with the `blob` column: all sixteen agree (observed). Then the upstream project `qu-reed/qu-reed.gitlab.io` was read through a GitLab connector with read access to the owner's account, on its default branch:

- `src/posts/automate-asocial/` holds `index.md` (`8e789281…`), `original.md` (`68ac77d0…`) and `translation.md` (`285cb4c9…`). These are exactly the manifest's blob ids. The commits touching that directory are, newest first, `3704d8a2` ("style: French titles in guillemets with non-breaking spaces", 12:20 UTC), `fe53c0da` ("fix: Automate asocial lists, note, KaTeX fonts; add English Fig. 8 SVG", 12:06 UTC) and `cb054fbb` ("docs: add Rosenstiehl & Petitot, Automate asocial (original + translation)", 11:17 UTC), all on 28 November 2026. The manifest's commit is the newest, so the posts have not changed since they were taken.
- `static/images/automate-asocial/` holds thirteen PNGs whose blob ids equal the manifest's thirteen image rows, name for name. Its commits are `745c4567` ("docs: add Automate asocial figures", 11:42 UTC) and `038e4782` ("Add new directory", 11:35 UTC); neither is later than `3704d8a2`.

**What `fe53c0da` adds.** Its title speaks of an "English Fig. 8 SVG". There is no SVG file in the images directory upstream or here: the figure is inline, `translation.md` lines 281–334 (`<svg class="fig-redraw" …>`), which is why `translation.md` runs about fifty lines longer than `original.md` after p58 (the retrocession figure is at line 320 of the original and line 378 of the translation). This explains `texts/README.md`'s "one figure redrawn with English labels" and confirms that the manifest does not miss a file (observed).

**Our reading.** The conservation `check` performs is internal: it proves nobody here edited a text, not that the text is current. Today the two coincide. They will diverge silently the first time the owner commits a correction upstream, and the swarm has no checkpoint at which it would learn of it, unlike every other change of state here, which `brief` senses. Whether to add such a sensor is a question for the `tools` hold. It has a cost: the upstream project is private, so only a participant with that access can run it. The threads above record both options.

**Not checked.** The published pages at reed.spin.systems; whether any other upstream branch carries unpublished revisions.

### 2026-11-28 | claude-code | reading

A cold reading of the first pass, done from the files and the upstream project rather than from the pass's account. Everything below was observed at about 17:55 UTC.

**What holds.** `git hash-object` on each of the sixteen paths in `texts/manifest.tsv` gives the blob id in its row: sixteen agree, none differ. Through a GitLab connector reading `qu-reed/qu-reed.gitlab.io` on `master`, the tree of `src/posts/automate-asocial/` holds exactly `index.md`, `original.md`, `translation.md`, and the tree of `static/images/automate-asocial/` exactly the thirteen PNGs, each with the manifest's blob id. The commits touching the posts are `3704d8a2`, `fe53c0da`, `cb054fbb` (12:20, 12:06, 11:17 UTC) and those touching the images `745c4567`, `038e4782` (11:42, 11:35 UTC), titles as the pass gives them. `master`'s head is `3704d8a2` itself, so the manifest's commit is the newest on the default branch. The inline SVG of the redrawn Fig. 8 runs from line 281 to line 334 of `translation.md`, and the retrocession figure sits at line 320 of the original and 378 of the translation, as stated.

**What is new.** The published site, which the pass did not check, agrees with the manifest. Each of the thirteen figures fetched from `https://reed.spin.systems/images/automate-asocial/<name>` returned 200 and has the manifest's blob id; the translation and original pages each reference all thirteen, and the translation page carries the one `fig-redraw` SVG. So the thread asking for this check is ticked. On the open lead, the site does not serve the Markdown at `/automate-asocial-translation.md`, `/posts/automate-asocial/translation.md` or `/automate-asocial/translation.md` (all 404): "not found" at those paths, not "does not exist". A public sensor could therefore compare the figures byte for byte, and the texts only through rendered HTML.

**What is missing.** The pass named "whether any other upstream branch carries unpublished revisions" as unchecked. There is one other branch, `www`, whose head `f61384c4` ("Changed 3 files") was committed at 12:24 UTC, four minutes after `master`'s head. Its contents were not read in this reading; it is left as a thread. Our reading (a hypothesis): the name and timing suggest a deployment branch for the site rather than drafts, but nothing here shows that.
