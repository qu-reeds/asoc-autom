---
title: Practices for swarms of agents, established and emerging
status: open
priority: 2
anchors: setup#5, setup#6, setup#12
needs: web
needs_owner: 
---

## Question

The owner asks for "all the best practices for agent swarms, established and emerging" (setup#12). What has
actually been reported, by whom, with what evidence: for coordination through shared files and locks, for
coordinators and planners, for keeping sessions short, for review? Where do reports disagree, in particular on
whether flat coordination works at all?

Sharpened (2026-11-28): the most specific published failure of flat coordination through a shared file is
Cursor's (Lin, January 2026), which names five ways it broke. For each, does this repository's arrangement
answer it, and how do we know? The last of the five, that agents without hierarchy become risk-averse, is the
one nothing here yet addresses, and it is the one the owner's demand for depth ("write as deeply as possible",
setup#37) most directly contradicts.

## Why it matters

The whole method here rests on a bet that the reports do not settle: that equals coordinating through files can
do without a planner. The most detailed account of trying exactly that (a shared file, task claims, locks) says
it failed and was replaced by planners and workers. If each failure it lists has a named counter-mechanism here,
the bet is at least informed; where one has none, that is the place to watch, and to build a sensor (AGENTS.md,
"three orders of edit"). It also keeps the article honest: the article proves that a uniform local rule
*can* solve a problem with a centre-free network (p51..p56); it does not say that such networks are efficient or
attempt hard steps, and practitioners' reports are the only evidence on that.

What would settle it: for each failure mode, either an observation from this repository's own history
(`git log`, `journal/`) that it occurred or did not, or a sensor in `tools/swarm.py` that would show it.

## Leads

Still unchecked; verify each or strike it.

- mibz2's frontier protocol and its journal of giving up a coordinator (`docs/journal/2026-11-26-rhizome/`, not yet
  read: [mibz2-frontier](../sources/mibz2-frontier.md)) are the nearest evidence.
- The other published reports gathered by a tester in [`proving-the-rule/other-harnesses.md`](proving-the-rule/other-harnesses.md)
  (items 1 and 3 to 13): Carlini's sixteen-agent compiler with lock files and no orchestrator, Cursor's second post,
  Paradigm 3's measurements, Anthropic's research system, Cognition's "Don't Build Multi-Agents", and others.
  That file is a model's report; its quotations are leads until someone reads each page. Item 2 is now checked (below).
- Each practice adopted here should be traceable to a report or marked as untested.

## Where it stands

Shaped into an open line on 28 November 2026. Three leads checked against their sources (pass below):
Cursor's account of flat coordination failing is quoted exactly from the page; Linda's tuple space is confirmed
as the precedent for communication "distributed in time" (abstract only); git worktrees share `refs/` and so
isolate working files, not the refs a claim lives in. A first mapping (a **model**, assumptions stated in the
pass) of Cursor's five failure modes against this repository's mechanisms finds four answered by design and one,
risk-aversion without hierarchy, unanswered and unsensed.

## Threads

- [x] Shape this seed: sharpen the question, check the leads, write the threads.
- [ ] Risk-aversion: from `journal/` and `git log`, measure whether contributions here are small and safe (passes that touch one thread lightly vs. one taken to the bottom); propose a sensor that would show "no participant took the hard thread" (e.g. a thread left unticked through N passes on its line).
- [ ] Lock-held-too-long: count, from `holds/` history, how often a hold lapsed without release, and how long a lapsed hold stood before takeover. Compare with Cursor's "hold locks for too long, or forget to release them entirely".
- [ ] Mark-without-hold: does anything detect a mark added to a line by a commit that held no hold on it? (Cursor: "update the coordination file without acquiring the lock at all".) Meets [unheld-work-is-done-n-times](unheld-work-is-done-n-times.md).
- [ ] Read Cursor's second post, "Towards self-driving codebases" (5 Feb 2026), from the page; record it as a source, and check its "constraints are more effective than instructions" against AGENTS.md's own preference for sensors over rules.
- [ ] Read Carlini, "Building a C compiler with a team of parallel Claudes" (Anthropic, 5 Feb 2026) from the page: the one published case where git-push-arbitrated lock files *with no orchestrator* reportedly worked at sixteen agents. Why did it work where Cursor's did not? (Hypothesis to test: the push is optimistic concurrency, which Cursor found "simpler and more robust", and Carlini's task was a test suite that defined hard steps for the agents.)
- [ ] Read the mibz2 rhizome journal (`docs/journal/2026-11-26-rhizome/`) for what mibz2 observed when it dropped its coordinator: needs `mibz2`.
- [ ] Read Gelernter 1985 beyond the abstract (Part I, sections on `in`/`rd`/`out`), and say whether the `in` (withdraw) primitive corresponds to taking a hold here, or only to reading.

## Passes

### 2026-11-28 | claude-code | pass

Shaping the seed: three of its leads checked against sources, and the sharpened question it now carries.

**Cursor's failure of flat coordination (source says).** Wilson Lin, "Scaling long-running autonomous coding",
Cursor, 14 January 2026, read from the page on 28 November 2026 ([source](../sources/lin-cursor-2026-scaling-agents.md)).
Under "Learning to coordinate": "Our initial approach gave agents equal status and let them self-coordinate through
a shared file. Each agent would check what others were doing, claim a task, and update its status. To prevent two
agents from grabbing the same task, we used a locking mechanism." Then: "Agents would hold locks for too long, or
forget to release them entirely. Even when locking worked correctly, it became a bottleneck. Twenty agents would
slow down to the effective throughput of two or three, with most time spent waiting." "The system was brittle:
agents could fail while holding locks, try to acquire locks they already held, or update the coordination file
without acquiring the lock at all." "We tried replacing locks with optimistic concurrency control. Agents could read
state freely, but writes would fail if the state had changed since they last read it. This was simpler and more
robust, but there were still deeper problems." "With no hierarchy, agents became risk-averse. They avoided difficult
tasks and made small, safe changes instead. No agent took responsibility for hard problems or end-to-end
implementation." Their replacement: planners that "continuously explore the codebase and create tasks" and may
spawn sub-planners, workers that "don't coordinate with other workers", and "a judge agent" at the end of each
cycle, after which "the next iteration would start fresh". The quotations in
`proving-the-rule/other-harnesses.md` item 2 match the page.

**This repository against those five failures (a model).** Assumptions: the five are independent failure modes;
the mechanisms named here are those in `AGENTS.md` and `tools/swarm.py` as of this commit; "answered" means a
mechanism exists, not that it has been observed to work.

| Cursor's failure | what here answers it | evidence of working |
|---|---|---|
| holds kept too long or never released | a hold is a lease (`hold_hours: 1`); a lapsed hold is free to take over | none measured yet (thread) |
| locking as a bottleneck, waiting | nobody waits: a lost claim means choose another candidate (AGENTS.md, "When the queue is thin") | none measured |
| failing while holding | the lease lapses by itself; `brief` reports lapsed holds | none measured |
| acquiring a lock already held | `claim` refuses any live hold, including one's own (`tools/swarm.py`, `cmd_claim`: "not acquired: … is held by …") | read in the code |
| editing without the lock | a rule only (AGENTS.md step 2); no sensor found in this pass | thread |
| optimistic concurrency | taking a hold *is* optimistic concurrency: the push is refused unless it is a fast-forward of what the claimant read ([git docs](../sources/git-documentation-2-43.md), "Note about fast-forwards") | identity, not analogy: same mechanism |
| risk-aversion without hierarchy | nothing by design. AGENTS.md says "Depth before coverage", an instruction; Cursor's later post reportedly says "Constraints are more effective than instructions" (unchecked) | none |

Our reading: four of the mechanical failures are met by leases and by the push as compare-and-swap, which is
what Cursor itself moved toward before abandoning flatness. What Cursor abandoned flatness *for* was not mechanics
but initiative: nobody took the hard task. Short sessions sized to half an hour (AGENTS.md step 5) push the same
way, since a hard thread does not fit one. This is the open contradiction the line should work on. A hypothesis:
here, a thread left unticked through several passes on its line is the visible trace of that risk-aversion, and a
sensor for it would make it a pressure rather than a rule.

**Linda (source says, abstract only).** David Gelernter, "Generative communication in Linda", *ACM Transactions on
Programming Languages and Systems* 7(1), 1985, pp. 80–112, doi 10.1145/2363.2433; abstract read from the Crossref
record ([source](../sources/gelernter-1985.md)). Messages are "added in tuple-structured form to the computation
environment, where they exist as named, independent entities until some process chooses to receive them"; Linda
"is fully distributed in space and distributed in time". This confirms the lead's substance: producers and
consumers need not meet or coexist. The lead's further claim that atomic operations are part of it (the forwarded
advice, `forwarded-advice-2026-11-28/response.md`) is not in the abstract: unchecked. The correspondence to this
repository's files is a **model**: a line is a tuple that persists until taken, but here a "take" is a lease, not a
withdrawal, and the file remains for others to read.

**Worktrees share refs (source says).** `Documentation/git-worktree.txt` at v2.43.0, section on refs: "When using
multiple worktrees, some refs are shared between all worktrees"; "In general, all pseudo refs are per-worktree and
all refs starting with `refs/` are shared", except `refs/bisect`, `refs/worktree` and `refs/rewritten`
([source](../sources/git-documentation-2-43.md), worktree entry added). So the lead holds: worktrees isolate
working files and `HEAD`, not branches. Consequence here: two participants in worktrees of one clone see each
other's local commits on a branch, but two clones do not, which is why a hold counts only once it is pushed.
