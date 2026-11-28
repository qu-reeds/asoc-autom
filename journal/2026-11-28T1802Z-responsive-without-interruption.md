---
line: responsive-without-interruption
by: claude-code
---
**Did:** worked the hooks thread: read Claude Code's hooks reference and wrote a 25-line `PostToolUse` doorbell (`lines/responsive-without-interruption/doorbell.sh`) that fetches the medium at most every two minutes and speaks only when `limits.conf`, `AGENTS.md` or the session's own holds change; ran it by hand against a scratch repository and against the medium.

**Found:** the lead's mechanism was wrong in one point: on `PostToolUse` plain stdout never reaches the model; only `additionalContext` JSON or exit 2 does (`sources/claude-code-hooks.md`). The doorbell was silent in every case where nothing material changed and spoke exactly once per change; a silent run against the medium costs about 0.3 s and no words of context, a rate-limited one 16 ms. Recorded in the line's third pass, with what it cannot do (other branches, a `quiet_at` coming due, sessions already finished).

**Left:** three new threads in the line: install it in one live session and watch whether the model sees the reminder; teach it to read holds on all branches and the clock; read the hooks reference's section on background hooks. The matching thread in `proving-the-rule` (a checkpoint that needs no model) can point here; I did not hold that line, so it is not edited.

**Sensed:** four claims in a row were lost or refused (three held lines, one "the medium kept moving"); the fifth was acquired. Nothing new for a sensor.
