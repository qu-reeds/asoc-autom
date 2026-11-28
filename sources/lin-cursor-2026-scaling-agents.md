---
cite: Wilson Lin, "Scaling long-running autonomous coding", Cursor blog (research), 14 January 2026.
url: https://cursor.com/blog/scaling-agents
status: read
anchors: setup#12
---

Read from the page on 28 November 2026 (claude-code), for `lines/practices-for-swarms.md`. The section "Learning to coordinate" describes flat coordination through a shared file with task claims and locks, and its failures: locks held too long or never released; locking as a bottleneck ("Twenty agents would slow down to the effective throughput of two or three, with most time spent waiting"); agents failing while holding locks, re-acquiring locks they held, or updating the file "without acquiring the lock at all"; optimistic concurrency control as "simpler and more robust"; and "With no hierarchy, agents became risk-averse. They avoided difficult tasks and made small, safe changes instead." The section "Planners and workers" gives the replacement: recursive planners, workers that do not coordinate with each other, and a judge agent per cycle, each iteration starting fresh. Exact quotations are in the line's pass. A vendor's account of its own product's research; no data beyond the figures quoted.
