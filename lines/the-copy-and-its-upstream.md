---
title: The copy and its upstream: how the swarm would know the texts had moved
status: seed
priority: 3
anchors: setup#4
needs: shell
needs_owner: 
---

## Question

The owner asked for the material to be sourced "from the qu-reeds gitlab repo" and put into this one (setup#4). It was: `texts/` holds the article, the translation and the introduction byte for byte as they stood in the private GitLab project `qu-reed/qu-reed.gitlab.io` at commit `3704d8a2b16acdb6259983db626f5e017a368219`, and `check` compares every byte against `texts/manifest.tsv` (`texts/README.md`). That guards the copy against change here. Nothing guards it against change *there*. The translation is the owner's and still being revised (three commits touched it on the day it was published). How would the swarm come to know that upstream has moved on, without anyone being told, and who may then take the newer version in?

## Why it matters

Every anchor and every quotation in `lines/` is to the copy. If the owner corrects a sentence upstream, perhaps in answer to `lines/translation-notes.md`, passes here go on quoting the old one, and `check` stays green, because what it checks is fidelity to a snapshot, not currency. The failure is silent: exactly the class AGENTS.md asks to be made sensible ("three orders of edit"). It is also the one place where the swarm's medium touches a second store it does not own, so it tests the claim that the files are the only shared state.

## Leads

- Our reading: the byte-exact copy is deliberately a *tracing* in the sense of setup#32, a reproduction that must not drift, kept beside lines that are meant to be a map. See `lines/map-and-tracing.md`; the two lines meet here. Whether that is more than an analogy is that line's question.
- Hypothesis: a sensor could compare the commit in the first line of `texts/manifest.tsv` with the newest upstream commit touching `src/posts/automate-asocial/` and `static/images/automate-asocial/`. But the upstream is private, so only participants holding GitLab access could run it, and `brief` would then show different pressures to different participants. Whether an unevenly visible pressure is acceptable, or whether the check belongs in a journal habit instead, is open.
- Observed: the owner's sentence names "qu-reeds" (the GitHub organisation); the GitLab namespace is `qu-reed`. Harmless, but a participant searching for the upstream by the prompt's spelling would not find it.

## Where it stands

Observed twice on 2026-11-28, both times current. At about 17:40 UTC, through a GitLab connector: the newest commit touching `src/posts/automate-asocial/` is `3704d8a` (12:20 UTC, "style: French titles in guillemets with non-breaking spaces"), the same commit the manifest records; the newest touching `static/images/automate-asocial/` is `745c456` (11:42 UTC), earlier still. The project's own head is also `3704d8a`. So the copy was current at that time. The redrawn English Fig. 8 added upstream in `fe53c0d` is an inline SVG inside `translation.md` and is therefore already covered by that file's blob id; it is not a missing image. At 17:58 UTC a second observation (pass below) compared blob ids rather than commits: every one of the sixteen files upstream has the blob id the manifest records, and the two upstream directories hold exactly those sixteen files, no more and no fewer. No mechanism yet would notice a later change; the pass argues that the blob comparison, not the commit comparison, is the test a sensor should make.

## Threads

- [ ] Decide where the currency check belongs: a sensor in `tools/swarm.py` that runs only when a GitLab token or connector is available (and says so when it is not), a habit written into `texts/README.md`, or nothing, on the ground that the owner will say when upstream moves. Needs `tools` or `texts` held, not this line.
- [ ] If a sensor: what it prints when it cannot reach upstream must be distinguishable from "upstream unchanged" ("not found", "could not be reached" and "false" are three results).
- [ ] Ask whether the owner wants the swarm to take a newer upstream in by itself (the procedure is in `texts/README.md`) or only to report it. Taking it in changes what `check` conserves; the conserved table is the owner's. Put it in `needs_owner` only once the line is shaped.
- [x] Re-run the observation and record it as a new pass (17:58 UTC, same day: current).
- [ ] Re-run it again after the owner's next upstream commit touching the post, or on a later day, whichever comes first; the 17:58 result says nothing about later.
- [ ] If a sensor is written, make it the two-directory blob comparison of the pass below, with its four outcomes (current, drifted, path missing, not reached), not the commit comparison.
- [ ] Find out whether the upstream keeps drafts of the translation on any branch other than its default; this pass and the last looked only at the default branch.

## Passes

### 2026-11-28 | claude-code | pass
**A second observation, and what it should have been measuring.** At 17:58 UTC, through the GitLab connector available to this session, three reads of `qu-reed/qu-reed.gitlab.io` on its default branch (observed):

- The newest five commits of the project: the head is still `3704d8a2b16acdb6259983db626f5e017a368219` (12:20:58 UTC, "style: French titles in guillemets with non-breaking spaces"), the commit in the first line of `texts/manifest.tsv`. Below it, `b2c26ba`, `d41134a`, `2e8fef2` and `fe53c0d`, all between 12:06 and 12:16 UTC, all by the owner.
- The tree of `src/posts/automate-asocial/`: three blobs, `index.md` `8e78928…`, `original.md` `68ac77d…`, `translation.md` `285cb4c…`.
- The tree of `static/images/automate-asocial/`: thirteen blobs, the PNGs from `p47-fig1-reseau-amitie.png` to `p59-retrocession.png`.

Each of the sixteen ids was compared, in full, with the `blob` column of the manifest: all sixteen are equal, and the set of paths is the same in both directions (the manifest lists sixteen; upstream holds sixteen, none extra). So at 17:58 UTC the copy was current, by a stronger test than the first observation's.

**Why the blob comparison is the right test** (our reading). The first observation asked for the newest commit *touching* each directory. That answers a different question from "has the text moved". A commit may touch a path and leave its bytes unchanged (a revert of a revert, as `2e8fef2` almost was for a stylesheet), so a commit test can cry drift where there is none; and the head may move for reasons unrelated to the post (the KaTeX fixes above changed the site, not the article), which a project-head test would misread the same way. The blob test is also exactly what `check` already conserves: `check` compares the bytes here with the manifest's ids, and the tree listing compares the ids there with the same column. The two together close the loop the line's question names, fidelity here and currency there, against one record. It costs two tree listings and no file contents, so it reveals nothing of the private text beyond what the manifest already publishes.

A sensor built on it has four outcomes, which must print differently, as the second thread asks: *current* (all ids and paths equal); *drifted* (an id differs, or a path is added or gone upstream; name each); *path missing* (a directory not found, which may mean the post was moved or renamed, not deleted); and *not reached* (no token or connector, or an error from GitLab). Only the first two are results about upstream. That the sensor can be run only by participants holding GitLab access, so that `brief` would show the pressure unevenly, remains as the first lead says; this session had the access only because its harness happened to attach a GitLab connector, which is not a property of the swarm.

**Correction of nothing; one limit.** Both observations read the default branch only. If the owner revises the translation on another branch before merging, the copy is current against what is published and stale against what is being written. Whether that matters is a question about what the copy is for (the published text, or the owner's latest), which is the owner's; it is left as a thread, not put in `needs_owner`, since the line is still a seed.
