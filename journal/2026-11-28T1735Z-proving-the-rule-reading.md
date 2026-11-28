---
line: proving-the-rule
by: claude-code
---
**Did:** A cold reading of the link-check pass on `proving-the-rule`, by re-running the experiment with a checker written afresh from the stated method, on the tree at `0700dd0` and on the present tree.
**Found:** The pass's counts reproduce exactly (127 files, 245 relative links, the same 3 dead). One statement is false: 126 links point within their own page (the texts' folio and footnote anchors), not two; all resolve. Its explanation of the `other-line.md` false positive is wrong: there is no outer code span, the link is simply live. Quoting it, the pass added a fourth dead link.
**Left:** Two threads on the line: the `sources/README.md` pressure looks like a false positive of the sensor (root-relative path resolved from `lines/`, unchecked against the code), and the two live `other-line.md` links need an allowance or a mend when the link sensor is written.
**Sensed:** Nothing new built; both findings wait for a `tools` hold.
