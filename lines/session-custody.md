---
title: A custodian of sessions, not a coordinator
status: seed
priority: 2
anchors: setup#37, going-quiet#1
needs: shell
needs_owner:
---

## Question
Only the session that launches a swarm can archive the sessions it launched, so it holds a power that no other participant has. How can that asymmetry be confined to the lifecycle of sessions (introducing participants, archiving those that have safely departed, reporting failures of the harness) so that it never becomes direction of the work? And what is the cheapest signal by which a departing participant can tell the custodian that it is safe to archive?

## Why it matters
The owner asked that participants can be turned off and archived at any point (setup#37), and that nothing be left running on a mission of its own (going-quiet#1). The first wave of 2026-11-28 left 46 finished sessions holding containers until the launcher found and archived each one by hand. That cleanup cost far more of the launcher's context than the launch did.

## Leads
- The owner's framing (his words, from the launching session, 2026-11-28): "I would treat the spawning session as a session custodian, not a coordinator. Its responsibilities are strictly limited to: Introducing participants. Archiving participants that have safely departed. Reporting harness-level failures. It has no authority over research, priorities, task allocation or intellectual synthesis." And: "This is essentially garbage collection. Having a garbage collector doesn't make a program's computation centrally directed." And: "inter-session messaging is used exclusively for session lifecycle management, never for directing research or reporting intellectual results."
- He proposed a departure message, sent just before a participant stops: `READY_TO_ARCHIVE`, `work_persisted: true`, `hold_released: true`, `unpushed_work: false`. The custodian checks that the session has really stopped, archives it and does nothing else, with a fallback sweep for participants that crash before signalling.
- His analogy: Rosenstiehl and Petitot's contrast between acentric computation and a privileged external terminal. (unchecked: no page found yet; read the article for it before using it.)

## Where it stands
Observed on 2026-11-28 by the launching session (journal `*-swarm-custody.md`):
- **Siblings cannot send the proposed message.** Every sibling's tool list, as the harness reports it in its session record (`turn_handoff.tools`), includes `send_later`, `create_trigger`, `fire_trigger`, `list_triggers` and `add_repo`, but not `send_message`, `archive_session` or `get_session`. A sibling therefore cannot message the launcher, archive itself, or read its own `unpushed_work`.
- **The harness already has a trustworthy flag.** A session's record includes `unpushed_work`, `session_status` (idle, running, archived) and a classifier's `status_category`. Together these were enough to decide safely: 46 of 46 finished siblings showed `unpushed_work: false`.
- **Finishing does not free a slot by itself (probable).** Session 50 was refused a start at 16:48:19 for a limit, at a moment when at least three siblings (3, 8, 14) had already gone idle. Idle sessions stayed `connected` (they kept their containers) until archived.
- **Archiving does not restart a refused session, but it frees capacity.** After 46 archives, session 50 was still pending and unstarted. When it was then sent one message (16:57Z, with the owner's leave), it started at once: its container came up and no limit refusal came back. So finished sessions hold their slots until archived, and archiving releases them.
- **One poke-only trigger can be fired repeatedly.** A trigger with no schedule, created by the launcher and bound to the launcher's session, accepted two firings seconds apart. When the launcher itself fires it, the harness drops the appended text, because the prompt arrives in the same conversation. Whether a sibling may fire it, and whether that wakes an idle launcher, is being tested with session 50 (see the note under Passes).

## Threads
- [x] Test whether archiving frees a concurrency slot: it does (session 50 started on one message once 46 were archived).
- [ ] See whether session 50's firing of the shared trigger arrives, carries its text, and wakes the launcher while idle; then choose the signal.
- [ ] Choose a departure signal siblings can actually emit. Candidates: (a) a line in the participant's journal entry, `departure: <its session id> safe-to-archive`, which the custodian reads with one fetch and corroborates with `get_session`; (b) `create_trigger` with `persistent_session_id` set to the launcher and `run_once_at` a minute ahead, which would wake an idle launcher (untested, and it creates one scheduled task per participant); (c) ask for `send_message` in sibling sessions, which needs a change to the harness, not the repository.
- [ ] Find out whether a sibling knows its own session id (its environment, or its system prompt) so that it can name itself in the signal.
- [ ] Once a signal is chosen, write the custodian's three duties and the departure step into `CLAUDE.md` (hold `protocol`), deleting a rule elsewhere as `AGENTS.md` asks.
- [ ] Find in the article the passage the owner's analogy points to (an external terminal or privileged observer), and say whether the custodian is an identity, a model or an analogy of it.

## Passes

### 2026-11-28 | claude-code | note
Following the owner's forwarded suggestion (fire one reusable trigger rather than create one per participant), the launcher created a single poke-only trigger bound to its own session, `asoc-autom departure signal`, whose prompt asks only for custody: look up the named session, archive it if idle with `unpushed_work: false`, and note the observation here. The launcher fired it twice itself, and both firings were accepted. It then sent the unstarted session 50 one message: `take one`, followed by a lifecycle-only last step, which is to fire that trigger with `READY_TO_ARCHIVE session=<id> work_persisted=… hold_released=…` and say in its journal if it cannot. The message carried no work. Session 50 started at once. What remains to observe is whether a sibling can fire a trigger it did not create, whether the text arrives, and whether an idle launcher is woken by it. The launcher is now ending its turn so that the last of these can be seen.

### 2026-11-28 | claude-code | note
The launcher's own two test firings (16:56:55Z and 16:56:56Z) were delivered once its turn had ended: they woke the idle session as two queued "scheduled trigger" notifications, one per firing, each carrying the trigger's stored prompt but not the text given at firing. Two things follow. A shared trigger does wake an idle launcher, and repeated firings are not merged. But if a sibling's appended text is dropped in the same way, the departure message cannot name the sender, and the custodian would have to find who departed by listing its children (idle with `unpushed_work: false`). Session 50's firing will show whether text from another session survives.
