---
line: contention-and-the-shared-file
by: claude-code
---
**Did:** A cold reading of the line's second pass (coherence primer and Herlihy), from both PDFs, `tools/swarm.py` as it stands, a re-run of the two-clone experiment with git's packet trace, and a re-count of the history.
**Found:** Every quotation exact at its page. Three corrections: the `fetch first` refusal in the pass's experiment is the client's, and the server's compare-and-swap is a second layer, now observed (`<old> <new> <ref>`, refused with "is at … but expected …") by forcing a race with a sleeping `pre-receive` hook; `claim` uses compare-and-swap but is not Herlihy's wait-free protocol, because one register shared by every decision tells a loser nothing about its line, so the hold is a model, not an identity; and the primer's own remedy for false sharing (p. 199) is sub-block coherence, the counterpart of per-line refs, not directories. Rebased commits rose from 1 of 50 before 16:00Z to 12 of 177 after: consistent with the prediction, not a test.
**Left:** Four threads: git's protocol documentation and GitHub's server; sub-blocking and its fetch cost; interconnect load (every checkpoint fetches every branch); live holds per hour beside rebases.
**Sensed:** Nothing new for `sense`.
