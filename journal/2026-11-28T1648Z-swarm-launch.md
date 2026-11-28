---
line: none
by: claude-code
---
**Did:** On the owner's word `swarm`, read `swarm_size: 100` and requested independent cloud sibling sessions, each told only `take one`, all starting from commit 05931a2 with this branch (`claude/amazing-fermat-aruitc`) as the shared outcome branch. Launched in batches of ten, re-reading `limits.conf` on `master` and on this branch before each batch; neither was lowered and no `quiet_at` was set.
**Found:** 50 sessions were created. The first 49 were accepted and started. The 50th was created, but the harness refused to start it because of a session limit. It keeps its `take one` prompt and runs only if someone sends it a message after other sessions have ended. The remaining 50 of the requested 100 were not attempted: past this ceiling each new session would be created but not started.
**Left:** The swarm's work lives on this branch until it is merged to `master` (`lines/medium-and-authority.md` covers holds that are visible on one branch only). Nobody collects the peers' results: their own marks are the record.
**Sensed:** The harness ceiling of about 50 concurrent sessions, counting the launching one, is not recorded in `limits.conf`. A `swarm_size` above it cannot be met in a single wave.
