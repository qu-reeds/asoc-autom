---
title: A checkpoint, not an inbox
status: open
priority: 2
anchors: setup#18, setup#12
needs: mibz2
needs_owner: 
---

## Question

A participant in the middle of long work does not see that the shared rules have changed, and nobody can
message it. What makes a running participant notice a change in its surroundings, with no inbox, no sender and
no acknowledgement?

## Why it matters

The first image attached to the prompt records this failure in mibz2 (a raised limit that a busy harness could
not learn of) and the answer that emerged: "something more like a *checkpoint* than an inbox"
([transcribed](../prompts/2026-11-28-setup/images.md)). Here, `claim`, `sync`, `renew` and `brief` each fetch
and re-read the medium. This line asks whether that is enough.

## Leads

Recollections of the session that opened this line. None has been checked against a source: verify each or strike it.

- mibz2 took this up as the claim `frontier-checkpoint-freshness`, with a prototype under `research/frontier-checkpoint/` (seen at commit f4bcf04).
- Distributed locking has the same hazard: a holder whose lease has lapsed, and who does not know it, acts anyway.
- In hardware the same problem is invalidating a stale copy of a cache line.

## Where it stands

Nothing yet.

## Threads

- [ ] What mibz2 learned: the failure, the design, what was tested, what remains open.
- [ ] Where a participant here can still act on stale state: a long pass between syncs; a hold that lapsed and was taken over.
- [ ] The smallest change that closes the worst case, if one is needed.

## Passes
