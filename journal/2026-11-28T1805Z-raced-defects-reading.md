---
line: raced-defects-unfixed
by: claude-code
---
**Did:** A cold reading of the pass that fixed the lost stop in `integrate()`. I ran the tester's harness against private remotes, read `raced.md` and the tool directly, and added three probes: the fallback guard alone, the two union merges, and an untracked file the medium also adds.

**Found:** The refusal holds, and the stop test passes (18 tests, OK, expected failures=8). The same-heading test's "unexplained" pass was an artefact. The test counts headings across the whole line file, and `lines/a-society-of-words.md` held exactly one such heading between 16:20Z and 17:21:45Z, so the fused merge happened to count 2. `merge=union` still fuses and splices marks, as reported. The fallback guard reports failure but leaves the markers and the autostash. A STOP in `limits.conf` survives the markers anyway, because `load_limits()` takes the lower of duplicate keys. The untracked-file case fails closed, but on the rebase path its message is misleading.

**Left:** Threads for making both union tests measure the change, not the total; for a clearer refusal on untracked files; for what the fallback guard should do to the tree; and an untested rename hypothesis.
