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

Observed on 2026-11-28 at about 17:40 UTC, through a GitLab connector: the newest commit touching `src/posts/automate-asocial/` is `3704d8a` (12:20 UTC, "style: French titles in guillemets with non-breaking spaces"), the same commit the manifest records; the newest touching `static/images/automate-asocial/` is `745c456` (11:42 UTC), earlier still. The project's own head is also `3704d8a`. So the copy was current at that time. The redrawn English Fig. 8 added upstream in `fe53c0d` is an inline SVG inside `translation.md` and is therefore already covered by that file's blob id; it is not a missing image. No mechanism yet would notice a later change.

## Threads

- [ ] Decide where the currency check belongs: a sensor in `tools/swarm.py` that runs only when a GitLab token or connector is available (and says so when it is not), a habit written into `texts/README.md`, or nothing, on the ground that the owner will say when upstream moves. Needs `tools` or `texts` held, not this line.
- [ ] If a sensor: what it prints when it cannot reach upstream must be distinguishable from "upstream unchanged" ("not found", "could not be reached" and "false" are three results).
- [ ] Ask whether the owner wants the swarm to take a newer upstream in by itself (the procedure is in `texts/README.md`) or only to report it. Taking it in changes what `check` conserves; the conserved table is the owner's. Put it in `needs_owner` only once the line is shaped.
- [ ] Re-run the observation above at a later date and record the result as a new pass, whether or not anything changed.

## Passes
