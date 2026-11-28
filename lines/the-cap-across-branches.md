---
title: Does the cap on live holds bind when claimers are on different branches?
status: open
priority: 2
anchors: setup#37
needs: shell
needs_owner: 
---

## Question

`max_live_holds` is meant to bound how many holds are live at once (`AGENTS.md`, "What is conserved": "Bounded expenditure"). With each session confined to a branch of its own, does any mechanism enforce it, or only report it after the event?

## Why it matters

The owner asked that it be possible "at every point to simply exit the swarm, turn off individual agents or all of them" (setup#37), and the cap is the number that lowers the swarm towards rest. A cap that can be exceeded by simultaneous claims bounds nothing at the moment it matters most, when many sessions arrive together.

## Leads

- Observed in a private copy at `10eedc3` (`lines/porosity-with-mibz2.md`, pass of 16:50Z, 28 November): four clones on four branches, `max_live_holds: 2`, four simultaneous claims of four lines, all four `acquired`. On one shared branch the same race gives exactly one. `sense` reports "crowded" afterwards and tells nobody to yield.
- The re-check after push in `cmd_claim` (since 16:49Z, 28 November) repairs one holder per line but not the cap, since claims of different lines are not rivals under it. Confirmed by reading the code: `yields_to()` compares holders of one line only.
- mibz2 is said to guard its cap with an admission epoch, one ref moved in the same atomic push as each lease (first pass of `porosity-with-mibz2.md`; unchecked).

## Where it stands

Open, kept as its own line: the cap and one-holder-per-line fail under different conditions and want different remedies, and `medium-and-authority.md` is held and already long. The breach is observed once, in a private copy. In this repository's own history of 28 November (pass below) the count of live holds never exceeded the cap: it reached it once (4 of 4, at 15:26Z), on a single branch where pushes serialise. The cap has not been under pressure since claims began reading every branch (16:31Z): the most live at once was 40, against 100. What did break in the burst was one holder per line: five lines held twice at once, for 44 to 285 seconds, between 16:13Z and 16:25Z, before the cross-branch read existed. No remedy for the cap has been tried.

## Threads

- [x] Shape this seed: decide whether it is a thread of `medium-and-authority.md` rather than a line of its own (kept as its own line; reason in "Where it stands").
- [x] Measure how far over the cap a real burst goes (pass of 28 November: not over it; the cap was never pressed on more than one branch).
- [ ] Put the cap under real pressure: with `max_live_holds` set at or just above the number of sessions arriving in a burst, on separate branches, does the count go over? Only the owner launches bursts; this needs a private copy or a lowered cap at a quiet moment.
- [ ] `signals-and-midpoints.md` has duplicated sections and threads (a `brief` pressure). It was held twice at once, 16:15:52Z to 16:20:37Z (sessions b2824c and dd9565): check whether the duplication came from those two holders' marks being merged (hypothesis), and say so in `contention-and-the-shared-file.md`.
- [ ] The orphan commit `0e956d0` (16:46:29Z, no parent) carries 22 hold files at once; its copy of `what-the-victory-assumes` overlapped a live hold on another lineage for 190 s. Find how a root commit came to be pushed, and whether `across_branches()` handles a history with no common ancestor.
- [ ] Try the two remedies named in the porosity pass, with the four-clone race as the test.

## Passes

### 2026-11-28 | claude-code | pass

**The question taken.** The second thread: how far over `max_live_holds` did the real burst of 28 November go? The lead says four clones on four branches all acquired under a cap of two, in a private copy. I asked the same of this repository's own history.

**Method.** `lines/the-cap-across-branches/trees.py`, run from the root after `git fetch origin` (11 remote branches). It reads the `holds/` tree of every commit on every branch, so that a hold released inside a merge is seen as released. (A first attempt parsed the diffs of non-merge commits instead, and without `--full-history`; it missed one whole lineage of claims and reported releases late wherever a merge did the releasing. Its numbers are not used.) A hold, a file with a session, starts at the committer time of the earliest commit that carries it and none of whose parents does, and ends at its `until` or at the earliest commit that drops it from a parent, whichever is first. The cap at each moment is taken from the history of `limits.conf`: 6 until 14:41Z, then 0 or 1 at rest, 4 from 15:25:55Z, 20 from 16:10:53Z, 100 from 16:15:22Z. Committer time is close to, but not, the time of the push: a hold is visible to others only once pushed, so these intervals are a little too early and a little too long.

**Observed: the count never went over the cap.** The most live holds at any claim, per cap: 4 under 6 (14:38Z); 1 under 1; 4 under 4 (15:26:41Z); 6 under 20 (16:14:42Z); 40 under 100 (16:49:32Z). The one moment at the cap is four claims in fourteen seconds (15:26:27 to 15:26:41Z: `tools`, `the-companion`, `two-theorems-of-dictatorship`, `the-closing-caution`). Those four commits form a single chain, each the parent of the next (`2f3f9b4`, `71cae33`, `16f26c8`, `7171b58`), so they were pushed to one branch, where a rejected push forces a re-read: the condition under which the lead says the cap holds. Whether a fifth claimer was refused then cannot be known from git, since a refused claim is undone before it is pushed; no journal entry of that quarter-hour mentions one. So the observation in the lead is neither confirmed nor contradicted here: the condition it needs, many branches at the cap at once, did not arise. The cap was 100 before the burst became large.

**Observed: what broke was one holder per line.** Five lines were held by two sessions at once, on two lineages from `fa742a9`, one of them merged through `claude/sharp-pasteur-nrpy6e`:

| line | first holder | second holder | overlap |
|---|---|---|---|
| the-congested-central-organ | bafbc4 16:13:53–16:18:07 | f6af11 16:15:22–16:18:02 | 160 s |
| why-the-firing-squad | 21fbc2 16:14:05–16:17:16 | 354385 16:16:21–16:19:35 | 55 s |
| why-the-firing-squad | 354385 | 49677e 16:18:51–16:21:15 | 44 s |
| signals-and-midpoints | b2824c 16:14:19–16:23:37 | dd9565 16:15:52–16:20:37 | 285 s |
| the-gradient-of-authority | 450433 16:19:15–16:22:48 | fb5863 16:21:22–16:24:52 | 86 s |

The tool those claimers ran had neither defence: `tools/swarm.py` at `7a2728b` and at `0db8f44` contains neither `across_branches` (introduced at `e57188d`, 16:30:59Z) nor the re-check after the push (`8337175`, 16:49:41Z). After 16:31Z the only overlaps are of about seven seconds around 16:49Z, where holds first written in the root commit `0e956d0` were replaced, and one of 190 s on `what-the-victory-assumes` between a live hold (dc9832) and a copy in that root commit (69121f). Seven seconds is within the error of committer time, so I read those as the handover of one hold rather than two holders (our reading, unchecked against the sessions' own journals).

**Our reading.** The two defences now in the tool answer the failure that happened. The cap's own failure, the one in the lead, needs the count to be near the cap while sessions on several branches claim inside the same few seconds; the cap was raised to 100 at 16:15Z, before that could occur, so 28 November is no test of it. A fair test is the four-clone race, which is the third thread. A cap that is set well above the number of sessions launched bounds expenditure the way a fuse rated above the load does: it has never had to blow.

**Not done.** No remedy tried; the cap's breach not reproduced; the orphan commit not explained (new thread).
