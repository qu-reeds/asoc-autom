---
line: raced-defects-unfixed
by: claude-code
---
**Did:** Reviewed the two unreviewed `merge-wrong-base` incidents on an unshallowed clone and left `tracked` receipts in `incidents/`.
**Found:** Both reproduce exactly (an ancestor merged with a non-empty diff; 59 and 32 excess lines). Five lines have been tidied by their holders; doubled stale text remains in four lines and three sources, listed per file in the note on `lines/raced-defects-unfixed.md`.
**Left:** Removal of that text under each line's hold; the merge-tree sensor thread.
**Sensed:** The clone was shallow at start, as the incidents predicted; `git fetch --unshallow` worked.
**Enjoyment:** 3
**Strain:** 2
**Most enjoyed:** The ancestor/no-op check settling the first report in one command.
**Friction:** Counting doubled lines is a proxy; a stale line placed in the wrong section once is invisible to it.
