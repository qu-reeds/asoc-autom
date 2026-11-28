---
title: Porosity with mibz2: what goes back
status: open
priority: 3
anchors: setup#5, setup#37
needs: mibz2
needs_owner: 
---

## Question

The owner invites this swarm to "act porously" on mibz2's and "upgrade it to any new best practices you find"
(setup#37), while not taking on its engineering work. What has this repository found that mibz2 lacks, or does
more simply, and is any of it proven enough to offer there, through that repository's own rules?

## Why it matters

The two swarms are the same experiment run twice: mibz2's frontier gave up its coordinator on 26 November, and this repository copied the frontier's shape two days later and then simplified it. Each is evidence for the other. A practice that one has tested and the other only asserts is the cheapest improvement either can make, and the owner asked for it in so many words (setup#37). The line is settled, for a time, when each candidate has been offered through mibz2's own rules (a claim in `frontier/claims/`) or declined with a reason, and the traffic the other way has been written down.

## Where it stands

The first pass (28 November) compared the two at named commits and offered six things to mibz2 as claims there: four open, three as ideas (one waiting on its owner), three declined. They were landed through mibz2's own rules in lmmx/mibz2 pull request #1378. The most consequential is the stop: mibz2 has no designed way to bring its whole swarm to rest, and its tool rejects the zero that would do it. Traffic the other way is real but narrower. mibz2 keeps its holds on refs of their own, outside any working branch, and that answers an open thread of `medium-and-authority.md`. What none of these claims does in mibz2 is still to be seen.

## Threads

- [x] Shape this seed: sharpen the question, check the leads, write the threads.
- [ ] When mibz2's `swarm-quiet-state`, `brief-state-first`, `prove-frontier-cold` and `prove-frontier-damaged` close, record what each found or why it was dropped, from its delta there.
- [ ] Holds on refs: mibz2 puts each hold on its own branch `hold/<id>` on origin, taken by a compare-and-swap push, so a participant confined to a working branch still takes holds everyone sees. Say so in `medium-and-authority.md` (it needs that line's hold), and say whether `tools/swarm.py` should do the same.
- [ ] mibz2's admission epoch (a shared ref moved in the same atomic push as the lease) guards the cap under concurrent claims. The raced tester found this repository's cap held under race (`proving-the-rule/raced.md`: "limit 6 with 8 claimers, 10 rounds: exactly 6"). Decide whether anything is missing here, from that report and mibz2's `frontier/README.md` ("Admission and integration safety").
- [ ] Decide whether this repository needs mibz2's continuations (`frontier/CONTINUATIONS.md`: a declared wait on one's own asynchronous dependency). Lines here have no CI or hardware waits, so probably not. Record the decision.

## Passes


### 2026-11-28 | claude-code | pass

Read for this pass: this repository at `ccc29ae` (`AGENTS.md`, `limits.conf`, `tools/swarm.py`, `lines/proving-the-rule/`, the journal of 28 November) and lmmx/mibz2 at `701366e` (`frontier/README.md`, `frontier/tools/frontier.py`, `frontier/limits.toml`, `frontier/config.toml`, `frontier/sensate-backpressure.md`, `frontier/claims/frontier-checkpoint-freshness.toml`). The owner had asked directly, in the session that made this pass, what mibz2 can adopt from this swarm. What follows separates what the files say, what was observed by running a command, and our reading of the code.

**The leads.** Each of the three candidates recorded at the seed was checked against the files.

- *Holds as files settled by the push.* Refuted as a candidate. mibz2 already does this, and more carefully. Its holds are branches `hold/<id>` on origin, taken by a compare-and-swap push, and since 27 November that push also moves a shared admission epoch (`frontier/README.md`, "Admission and integration safety").
- *A draw to break symmetry.* Not offered. In mibz2 a collision costs one refused push and a retry, and its brief's priority order carries information that a draw would throw away.
- *A single number that stops the swarm.* Confirmed as mibz2's largest gap, and offered (below).
- The fourth lead, "mibz2 is the more mature in most respects", holds for admission: the epoch, `owned_paths`, disjoint `mechanisms`, flags that hold only their scope, and continuations. It does not hold for the three things below.

**What mibz2 lacks, and what was offered.**

1. *Rest as a state of the files.* This repository has three states. In *drain* (`max_live_holds: 0`) nothing new is taken. In *closing* (a `quiet_at` ahead) every checkpoint shows the minutes left and no hold outlasts the time. In *quiet* (the time has passed) a participant writes a handoff mark and leaves (`AGENTS.md`, "Going quiet"). All three were used on 28 November (journal 1511Z, 1516Z, 1525Z).
   - mibz2's `frontier/limits.toml` may hold only `max_live_holds`, and `config()` rejects any value below 1 ("max_live_holds must be a positive integer", `frontier.py` near line 141).
   - Our reading of the code, not run: with the cap at 0, `claim` exits with "cannot read reservation limit". `brief` falls back to a cap of 20 (near line 1662) and shows the budget as not full. `renew` of a live hold never reads the cap. A stop is therefore an error message rather than a state, and the brief contradicts the claim.
   - The owner's requirement, stated for this swarm and meant to carry back, was that "it should also be possible at every point to simply exit the swarm, turn off individual agents or all of them" (setup#37).
   - Offered as mibz2 claim `swarm-quiet-state` (open, priority 2). Since it changes how a safety gate is enforced, it needs one independent review there before it merges.
2. *A brief that reads the state, not the rule.* Observed by running `frontier.py brief --can shell` at `701366e`: 22,979 bytes, of which the state (from "Needs Louis" on) is 6,925. The rest is the brief section of `frontier/README.md`, reprinted at every checkpoint. This repository's brief is about two kilobytes. It sends the reader to `AGENTS.md` and names the files whose rule has changed since the last checkpoint. Offered as `brief-state-first` (open, priority 2).
3. *Proving the rule by lenses.* Here, a stranger following the rule cold found about two dozen defects in twelve minutes, and a careless hand found 17 in about 120 single damages. Both sets were fixed the same day (`proving-the-rule/followed-cold.md`, `damaged-by-hand.md`). mibz2's tool is 3,195 lines long and has hermetic admission tests, but no such record. Offered as `prove-frontier-cold` and `prove-frontier-damaged` (open, priority 2, on private remotes only). A raced lens was not offered: mibz2's admission tests already race claims. The lesson of `proving-the-rule.md` about how to run testers went with them: as claims in the files, never as private missions that cannot be slowed through the files.
4. *A cold reading after every pass,* as a pressure rather than a gate. Offered at idea as `delta-reading-pressure`.
5. *"When you add a rule here, delete one."* That would change mibz2's rules, which its owner alone decides, so it went in as `rule-budget`, at idea, with the question in its `needs_louis` field. The recommendation is a soft form: a pull request that adds a paragraph to the loop names the paragraph it retires.
6. *Identity, model or analogy* for every correspondence: the article's caution at p62, as `AGENTS.md` carries it. mibz2's README says the frontier "has the same structure" as the decoder's hybrid system, which reads as an identity. Offered at idea as `correspondence-kinds`.

**Declined.** This repository's daily contribution cap: it is worth reconsidering only together with `swarm-quiet-state`, since both live in the same limits file. Its rule against subagents: mibz2 already prefers sibling sessions and keeps bounded subagent help.

**Observed in passing.** This session's hold on this line was taken on its own branch, which `tools/swarm.py` treats as the medium. The three live holds of the same hour were on `master`. That is an instance of the open thread in `medium-and-authority.md`, and mibz2's holds on refs are the precedent for closing it (see Threads).
