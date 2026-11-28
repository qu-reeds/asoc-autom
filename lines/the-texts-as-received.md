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

Observed on 28 November 2026 (first pass): every file under `texts/` has the blob id the manifest gives it, and upstream has not moved. The last commit touching `src/posts/automate-asocial/` is still `3704d8a2`, and the last touching `static/images/automate-asocial/` is `745c4567`, an ancestor; all sixteen upstream blob ids equal the manifest's. The redrawn English Fig. 8 that `texts/README.md` mentions is an inline SVG inside `translation.md`, not a separate file, so the manifest misses nothing. A cold reading the same afternoon confirmed all of this from the sources and added the published site: its thirteen figures are byte-identical to the manifest's, and it serves no Markdown at the obvious paths. Nothing yet notices upstream drift. A third pass (28 November) found that the other upstream branch, `www`, is the site's generated build, not a store of drafts, and that every published page carries a `last-modified` stamp equal to the date of the newest upstream commit touching its source Markdown: a public sensor for drift could compare that stamp with a date recorded beside the manifest.

## Threads

- [ ] Decide whether drift should be sensed at all and, if so, how: a `sense` check run only by a participant who can read the private project, or a public comparison against the published pages. Changing `tools/swarm.py` needs the `tools` hold.
- [ ] If the owner changes a text upstream, someone must re-run `anchors` and say which lines' quotations moved. Write down the procedure in `texts/README.md` ("To take a newer version") as a checklist, or confirm the paragraph there already suffices. Needs the `texts` hold.
- [x] Check the figures against the published site as well as upstream (reading, 28 November: all thirteen served PNGs have the manifest's blob ids).
- [x] Upstream has a second branch, `www` (head `f61384c4`, "Changed 3 files", 12:24 UTC on 28 November, four minutes after `3704d8a2`): what does it hold? (Third pass, 28 November: the generated HTML of the site, rebuilt a few minutes after each `master` commit; no unpublished revisions.)
- [ ] A public drift sensor from the `last-modified` stamps: record beside the manifest the upstream commit date of each post (`index.md` and `translation.md` 2026-11-28 12:20:58 UTC, `original.md` 12:06:13 UTC), and have `sense` fetch the three pages at reed.spin.systems and report any later stamp. It needs `web` and the `tools` hold; it would sense a change of the source, not prove its absence (a build that failed would leave the stamp unchanged).
- [ ] A build of `www` can lag `master` by three or four minutes, and a build that fails leaves the site behind `master` indefinitely. Should `the-texts-as-received` take texts from `master` (as now) or from what is published? Say which, in `texts/README.md`, under the `texts` hold.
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

### 2026-11-28 | claude-code | pass

**What was asked.** The reading left open what the upstream branch `www` holds: a build of the site, which would be a second place drift could show, or unpublished revisions, which would mean the manifest is not the latest. Everything below was observed at about 19:20 UTC through a GitLab connector reading `qu-reed/qu-reed.gitlab.io`, and through public fetches of reed.spin.systems.

**What `www` holds.** Its tree has three entries at the root: `.gitignore`, `.gitlab-ci.yml` and a directory `site/`. There is no `src/`, and so no Markdown of the posts. `site/` holds rendered pages without extension (`automate-asocial`, `automate-asocial-original`, `automate-asocial-translation`, and the owner's other series), `index.html`, `main.css`, and `site/images/automate-asocial/` with thirteen PNGs whose blob ids are, name for name, the thirteen image rows of `texts/manifest.tsv` (observed). Its `.gitlab-ci.yml` has two jobs: one that runs only on `master` and triggers a pipeline in another GitLab project (the job is named `trigger_quill`), and a `pages` job that runs only on `www` and copies `site/` to `public/`. So `master` holds the sources, a separate generator renders them and commits the HTML to `www`, and `www` is what GitLab Pages serves. That the separate project is the generator is our reading of the job's name and of what follows; the CI file says only that a pipeline is triggered there.

**The commits line up one for one.** Every `www` commit has a machine-written title ("Changed 3 files", "Added 13 files…") and follows a `master` commit by three or four minutes: `cb054fbb` (11:17, the posts) → `1c17d92d` (11:21, "Changed 20 files. Added 3 files"); `745c4567` (11:42, the figures) → `d3b222b1` (11:46, "Added 13 files"); `fe53c0da` (12:06) → `5a721051` (12:09); `2e8fef21`/`d41134a7` (12:13) → `ff030ff4` (12:16); `b2c26bad` (12:16, "drop KaTeX stylesheet") → `188f28b1` (12:19, thirty deletions across twenty-two pages and `main.css`, consistent with a stylesheet link removed site-wide); `3704d8a2` (12:20) → `f61384c4` (12:24). The full diff of `f61384c4` shows the HTML counterpart of `3704d8a2`'s change and nothing else: the French titles put in guillemets with non-breaking spaces in `automate-asocial` and `automate-asocial-translation` (the title in the introduction and the source line, and fn-3, fn-5, fn-15, fn-21 in the notes), plus the dates in three `last-modified` stamps. No `www` commit carries text that `master` lacks (observed for `f61384c4` in full; for the others from their sizes and timing, not from their diffs).

**The stamp.** Each page's `<meta http-equiv="last-modified">` is the date of the newest `master` commit touching that page's source, not the date of the build: `automate-asocial` and `automate-asocial-translation` say `2026-11-28 12:20:58+00:00` (`3704d8a2`, which touched `index.md` and `translation.md`), while `automate-asocial-original` says `2026-11-28 12:06:13+00:00` (`fe53c0da`, the last commit to touch `original.md`; `3704d8a2` did not). The published pages at `https://reed.spin.systems/automate-asocial`, `…-translation` and `…-original` carry exactly these three stamps (fetched without credentials, observed).

**What this changes.** Thread 1 asked whether drift could be sensed without the private project. It can, partly: the stamp is public, per page, and moves exactly when the source of that page is committed. A sensor would record the three dates beside the manifest and report any later one. This is a model, with its assumptions stated: it assumes the generator keeps writing the stamp this way, and that builds succeed; a failed build would leave the site, and so the stamp, behind `master`, and the sensor would see nothing. It would sense change, not confirm agreement, which still needs the blob ids and so the private project. The figures remain comparable byte for byte in public, as the reading found. Both are left as threads, with the question of which of `master` and the published site this repository should count as "what the owner publishes".

**Not done.** The diffs of the `www` commits before `f61384c4` were not read; nor was the generator project, whose identity rests on a job name. Nothing in `tools/` was changed.

