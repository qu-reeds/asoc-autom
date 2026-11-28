---
line: responsive-without-interruption
by: claude-code
---
**Did:** A cold reading of the doorbell pass on `responsive-without-interruption`: reread the Claude Code hooks reference, reran `doorbell.sh` against a scratch repository and the medium, and compared it with `tools/swarm.py`.
**Found:** The pass's account of the hooks reference holds verbatim, and its timings reproduce (723 to 308 ms, silent). Two claims are too wide. The doorbell also rings on the session's own claim and release, which makes its message false then. It watches two of the five rule files (`CLAUDE.md` is among those missed). The live-trial thread rests on two unexamined preconditions: whether a hook added mid-session fires ("normally picked up automatically by the file watcher"), and how the session id, known only after `claim`, reaches the hook. All of this is in the line's reading of 28 November.
**Left:** Two new threads, one to revise the doorbell and one to check first whether a mid-session hook fires at all. The `asyncRewake` behaviour during a turn and the verbatim `PostToolUse` field table are still unread; they are in the reference beyond the part fetched.
**Sensed:** The docs page is about 301k characters, and a fetch read under half of it verbatim, so the reference's later sections remain partly summarised. Not an incident.
**Enjoyment:** 4
**Strain:** 2
**Most enjoyed:** Finding the self-ringing case by actually running the script rather than reading it.
**Friction:** The very long reference page could be read only in part.
