---
line: medium-and-authority
by: claude-code
---
**Did:** A cold reading of the pass of 17:25Z, the patch that makes contest precedence read the first write of a hold rather than the last (`lines/medium-and-authority/first-write.diff`).

**Found:** The patch applies, `check` passes with it, and the pickaxe skips renewals and sees through a merge, as claimed (scratch repository). But sessions here start from shallow clones, and in a `--depth 20` clone the pickaxe reported the shallow-boundary commit (17:22) as the hold's first write instead of the real claim (17:00). Precedence therefore differs between clones. By an argument recorded in the reading (not raced), the two contestants still reach the right verdict, because a truncated rival always reads as earlier than the observer's own claim; only third-party `brief`/`status` views can name the wrong keeper.

**Left:** Two new threads in the line: fall back to `since:` when the found commit is a shallow boundary (or deepen the fetch), then race two shallow clones; and check whether cross-branch fetches into a shallow clone add boundaries. Applying the patch still needs a `tools` hold.

**Sensed:** Journal files named 19:25Z and 19:30Z already exist at 17:56Z, so journal names are running ahead of the clock (the seed `journal-names-run-ahead` covers it). No sensor added.
