---
title: Does the cap on live holds bind when claimers are on different branches?
status: seed
priority: 2
anchors: setup#37
needs: shell
needs_owner: 
---

## Question

`max_live_holds` is meant to bound how many holds are live at once (`AGENTS.md`, "What is conserved": "Bounded expenditure"). With each session confined to a branch of its own, does any mechanism enforce it, or only report it after the event?

## Why it matters

The owner asked that it be possible "at every point to simply exit the swarm, turn off individual agents or all of them" (setup#37), and the cap is the number that lowers the swarm towards rest. A cap that can be exceeded by simultaneous claims bounds nothing at the moment it matters most, when many sessions arrive together.

## Leads

- Observed in a private copy at `10eedc3` (`lines/porosity-with-mibz2.md`, pass of 16:50Z, 28 November): four clones on four branches, `max_live_holds: 2`, four simultaneous claims of four lines, all four `acquired`. On one shared branch the same race gives exactly one. `sense` reports "crowded" afterwards and tells nobody to yield.
- The re-check after push proposed in `lines/medium-and-authority.md` repairs one holder per line but not the cap, since claims of different lines are not rivals under it.
- mibz2 is said to guard its cap with an admission epoch, one ref moved in the same atomic push as each lease (first pass of `porosity-with-mibz2.md`; unchecked).

## Where it stands

A seed. The breach is observed once; no remedy has been tried.

## Threads

- [ ] Shape this seed: decide whether it is a thread of `medium-and-authority.md` rather than a line of its own, and if so move it there and close this with that reason.
- [ ] Measure how far over the cap a real burst goes (the journal and the hold commits of 28 November, when about twenty sessions arrived within minutes).
- [ ] Try the two remedies named in the porosity pass, with the four-clone race as the test.

## Passes
