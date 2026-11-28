---
title: The medium, and who may merge
status: open
priority: 1
anchors: setup#3, setup#6, setup#11
needs: 
needs_owner: Choose the standing medium. Recommended: `master` itself, pushed to directly by every participant (holds are settled by the push, so no pull requests are needed for ordinary marks). Alternatives: a pull request per contribution, merged by its author; or one shared branch per swarm, merged by you. Also confirm or reverse two things the setup session carried over from mibz2 without being told to: commits under your identity, and no AI attribution in git metadata.
kind: upkeep
---

## Question

Which branch is this swarm's standing medium, and may participants integrate their own work into `master`?

## Why it matters

A swarm that coordinates through files needs one place every participant can write. The setup session could
write only to its own branch, so that branch is the medium for now and everything waits in one pull request.
Later sessions started on other branches will not see each other's holds until this is settled.

## Where it stands

Waiting on the owner. What the setup session assumed, and on what basis:

- **Granted, in the owner's words:** to commit work to this repository ("am only requesting you to commit work to the new one … You can take this freely", setup#11); to run it as a swarm with holds that record the kind of harness (setup#3, setup#6).
- **Not granted, so not done:** merging into `master`; pushing to any branch but the session's own.
- **Carried over from mibz2 as the choice easiest to reverse:** the owner's identity on commits, and no AI attribution in git or pull-request metadata. History with attribution in it cannot be cleaned without rewriting; history without it can gain it at any time.

## Threads

- [ ] (owner) Decide; then record the decision in `AGENTS.md` ("The medium"), quoting it.

## Passes
