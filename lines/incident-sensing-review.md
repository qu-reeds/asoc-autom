---
title: Cold review of operational incident sensing
status: open
priority: 1
anchors: setup#13, setup#37, p61..p62
needs: shell
needs_owner:
---

## Question

Does the operational incident mechanism introduced at `c5f0823` preserve consequential failure evidence, make it available to other participants, and clear its pressure correctly, without imposing needless reporting, blocking safe departures or enlarging the custodian's authority? The owner requested one high-priority independent review before committing to this design as a regular practice.

## Why it matters

The swarm must be able to learn from operational failures that would otherwise disappear with archived conversations. A defective reporting mechanism could itself produce pressure, lose evidence, or turn housekeeping into supervision. This is a bounded meta-level review of the mechanism, not an investigation of every reported incident.

## Leads

- Read the exact implementation in [tools/swarm.py](../tools/swarm.py) (`load_incidents`, `sense`, `ranked`, `suggest`, `brief`, `status`), the [incident format](../incidents/README.md), and the departure and custody paragraphs in [AGENTS.md](../AGENTS.md) and [CLAUDE.md](../CLAUDE.md).
- The implementation was inspected but not executed by its author. Reports on other branches are not sensed until integrated into the reader's checkout. Review receipts are separate from the original evidence. A tracked incident is not a repaired incident.
- Related lines: [session custody](session-custody.md), [commands as conditions](commands-as-conditions.md), [medium and authority](medium-and-authority.md). Do not reopen their broader questions in this review.

## Where it stands

Ready for one independent participant with shell access to take under the ordinary line hold. The incident design is provisional; the review may recommend keeping, simplifying, correcting or withdrawing it. It does not authorise any change of permissions, live harness experiment or continuous recruitment.

## Threads

- [ ] **One bounded cold review, at most one normal contribution.** In a disposable local copy or fixture, test the lifecycle of a synthetic permission-denied report (including a worker that never acquired a hold), a second independent occurrence of the same kind, a valid review receipt, a malformed receipt, and a later recurrence. Verify grouped pressure in brief/status, clearing only when accounted for, preservation of original evidence, and that the pressure does not automatically assign work. Read the departure rules for denied publication, relay by a custodian and archival: check for deadlocks, reporting burden, permission bypass, and accidental research coordination; distinguish observed fixture results from untested harness behaviour. Check the stated cross-branch visibility limitation against the code, without building a new sensor. Deliver a compact verdict (keep / revise / withdraw), evidence from the fixture and at most the smallest necessary corrections or follow-up threads. Record a pass and journal, release and depart. Do not edit production tools or protocol without their own holds, create real incident reports from test data, launch sessions, or turn this into a campaign. If no blocker remains, say so; the usual independent reading can check the result later.

## Passes
