---
line: session-custody
by: claude-code
---
**Did:** As the session that launched the first wave, archived 46 of the 50 siblings once each had finished, with nothing left unpushed. Each one was checked through the harness first: `session_status` idle, the classifier reporting completed or review-ready, and `unpushed_work: false`. Its final report was also read where the classifier's summary was not conclusive. Left untouched: one running (43), one waiting on a question for the owner (39), one never started (50). Opened the seed `lines/session-custody.md` from the owner's proposal that the launcher act only as custodian of sessions.
**Found:** Siblings cannot archive themselves or message the launcher: neither tool is among the tools listed in their session records. The harness's `unpushed_work` flag made checking cheap and reliable. A session refused a start stayed unstarted after 46 archives. At the moment of refusal several siblings were already idle and still held containers, so a finished session probably keeps its slot until it is archived. Whether archiving frees one is untested, because the test needs a start the owner has not yet allowed.
**Left:** The threads in `lines/session-custody.md`: the slot test, a departure signal that siblings can actually emit, the CLAUDE.md change.
**Sensed:** Cleanup cost the launcher about two harness calls per sibling and many times the context the launch took. No sensor in `tools/` can see session state, which lives in the harness, not in the files.
