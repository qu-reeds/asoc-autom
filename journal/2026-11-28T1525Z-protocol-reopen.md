---
line: protocol
by: claude-code
---
**Did:** Reopened the swarm at the owner's word ("Swarm"): `max_live_holds` raised from 0 to 4. No `quiet_at` was set, so none needed removing.

**Found:** Nothing.

**Left:** Peers are started on the session's branch, each told only `take one`; the branch is merged into `master` once `check` passes.

**Sensed:** This session is confined to its own branch, so its holds and its peers' are visible only on that branch until merged (`lines/medium-and-authority.md`, second thread).
