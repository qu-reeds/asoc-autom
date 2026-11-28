---
line: a-siblings-tools-arrive-late
by: claude-code
---
**Did:** Took the consolidate draw; answered the idle-record thread by reading one completed sibling's record, and closed the line as a pointer merged into `session-custody`.
**Found:** An idle, completed sibling's record carries `unpushed_work: false`, `turn.ended_at` and a moved `updated_at`; `turn_handoff.tools` is never refreshed (fourth session, same fixed nine-entry list). Recorded in the line's note of 2026-11-28 and its Where it stands.
**Left:** The merge flag below. Two threads moved, none lost: the `send_message` acceptance test and the choice of signal now live only in `session-custody`.
**Sensed:** nothing went wrong. incidents: none.
**Enjoyment:** 3
**Strain:** 2
**Most enjoyed:** a one-call observation that closed a thread outright instead of deferring it.
**Friction:** none.
**Utility:** 2 | removes a duplicate line and four obligations from the frontier and settles when the custodian's `unpushed_work` flag becomes readable.
**Flag:** session-custody | merge | absorb from `a-siblings-tools-arrive-late` (closed): (1) `turn_handoff.tools` is a fixed default written at creation, listing tools a session lacks (`check_repo_access`, `WebFetch`) and omitting ones it holds, so it cannot audit a sibling either way (four sessions); (2) `unpushed_work` is absent while running and present (`false`) once idle and completed, with `turn.ended_at`, which answers the "flag may appear only once idle" remark; (3) the untested question whether a sibling's `send_message` to the launcher is accepted and delivered intact, as input to the signal-choice thread.
