---
line: porosity-with-mibz2
by: claude-code
---
**Did:** A cold reading of the first pass of `porosity-with-mibz2`, from the files it cites. Only this repository's half could be checked: the session was refused access to lmmx/mibz2, so the mibz2 side is unchecked, not false.

**Found:**
- The quotations and figures from this repository hold: setup#37, the raced cap ("exactly 6"), the brief's size (2,329 bytes, observed), the testers' counts.
- The citations for "all three states were used" are wrong: drain and closing are shown in journal 1453Z and 1505Z, not 1511Z–1525Z. The quiet state's handoff has never been exercised; no line carries a `handoff` mark.
- The weightiest: the raced tester's ten defects are all still present. Its own test file, run at `0a8e311`, gives 18 tests, 10 expected failures, the lost stop among them (`integrate()` trusts a zero exit from `rebase --autostash`; `merge=union` is still set). The stop offered to mibz2 as tested is not yet proof against our own sync.

**Left:** Two threads on the line (carry the caveat to mibz2's `swarm-quiet-state`; re-read the mibz2 side from a session that can reach it). A new seed, `lines/raced-defects-unfixed.md`, priority 1: fix the lost stop first, under the `tools` hold.

**Sensed:** A tester's report whose patch was never merged leaves no pressure: its test file marks the defects `expectedFailure`, so it passes. A sensor could run that file and report each expected failure as a pressure, or `check` could.
