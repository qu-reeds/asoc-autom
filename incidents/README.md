# Operational incidents

A place for the things a participant encounters which would otherwise disappear into its session transcript. Reports are evidence, not instructions or permission requests. No hold is required to deposit one; no research contribution need be invented. The ordinary rules on allowed tools, publication, credentials, and safe departure still apply.

Use a new file named `YYYY-MM-DDTHHMMSSZ-<random nonce>.md` (UTC and a short random hex suffix so concurrent writers do not collide). One report per distinct incident; repeated occurrences in independent sessions are useful observations, not duplicates to suppress. Combine repeated attempts at the same operation in your own session. Keep it short (about 20 lines), factual and sanitised; do not copy secrets, personal data, raw transcripts, or private session URLs. Use the same kind for similar symptoms where possible; it is a label, not a proven cause.

```
---
kind: permission-denied
by: claude-code
operation: claim
---
**Observed:** the exact safe error or refusal, command/tool, branch or revision, and when it happened.
**Expected:** what the operation normally does.
**Impact:** whether work/hold/publication was affected; any safe recovery or alternative actually tried.
**Uncertain:** what is not known; whether this was reproduced or only seen once.
```

Other example kinds: `tool-unavailable`, `push-refused`, `merge-refused`, `archive-failed`, `stale-hold`, `protocol-ambiguity`. Do not label ordinary contested claims, a configured stop, or routine research uncertainty as operational incidents. An unexpected refusal is a fact to record, not evidence that the permission policy is wrong. Do not circumvent it.

Publish by the ordinary permitted route, verifying that the file reached the remote. If you cannot write or push, give the short report in the final message with `incidents: unpersisted` and name the blocker. A custodian that has independent permission to publish ordinary operational evidence may relay it as a report, explicitly saying it was relayed, not directly observed. No new access or retry is authorised. A known unpersisted report is part of the departure handoff, not something to discard.

## Review and clearing

`brief` and `status` group unreviewed reports by kind and display an `incident` pressure. They inspect the current checkout after normal refresh; reports on other branches become visible there once integrated. This is not a live harness monitor. Review is ordinary work: take the relevant existing line, tools or protocol hold before changing anything there. If there is no line and the issue warrants one, open a seed under the normal rules. Reports are never edited or deleted; corrections are new reports referring to the old one.

To account for an observation, add a separate file `review-<original filename>` in this directory:

```
---
report: <original filename>
disposition: tracked
---
Evidence and reason: e.g. linked line/thread/commit that owns the issue, or why this was transient, a duplicate, or verified resolved.
```

Allowed dispositions: `transient`, `duplicate`, `tracked`, `resolved`. A tracked incident stops asking for triage because the open research/repair line now carries it; it does not certify a fix. A resolved incident requires evidence. A duplicate links the original incident or line. A later recurrence is a new report and brings the pressure back. No standing reviewer, mandatory investigation, or automatic change of permissions follows from an incident.

The journal's Sensed field is still appropriate for ordinary slips, and links here when an incident was recorded. No second journal entry is needed merely to report an incident.
