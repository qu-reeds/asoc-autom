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

The first pass (28 November) compared the two at named commits and offered six things to mibz2 as claims there: four open, three as ideas (one waiting on its owner), three declined. They were landed through mibz2's own rules in lmmx/mibz2 pull request #1378. The most consequential is the stop: mibz2 has no designed way to bring its whole swarm to rest, and its tool rejects the zero that would do it. Traffic the other way is real but narrower. mibz2 keeps its holds on refs of their own, outside any working branch, and that answers an open thread of `medium-and-authority.md`. What none of these claims does in mibz2 is still to be seen. A cold reading the same day confirmed every figure the pass takes from this repository, corrected its journal citations for the three states (1446Z, 1505Z, 1511Z, 1525Z), and could not reach mibz2 itself, so the pass's account of mibz2's code still awaits a second reader.

A cold reading the same day could check only this repository's side (mibz2 could not be reached from that session). What the pass says of this repository holds, with two qualifications. Of the three states of rest, drain and closing were exercised and the handoff of the quiet state never has been. And the stop offered as tested has a known hole here: the raced tester's ten defects, one of which lets a clone sync past a stop that has just landed, are all still present at `0a8e311` (its test file, run there: 18 tests, 10 expected failures). The offer to mibz2 should carry that caveat.

## Threads

- [x] Shape this seed: sharpen the question, check the leads, write the threads.
- [ ] When mibz2's `swarm-quiet-state`, `brief-state-first`, `prove-frontier-cold` and `prove-frontier-damaged` close, record what each found or why it was dropped, from its delta there.
- [ ] Holds on refs: mibz2 puts each hold on its own branch `hold/<id>` on origin, taken by a compare-and-swap push, so a participant confined to a working branch still takes holds everyone sees. Say so in `medium-and-authority.md` (it needs that line's hold), and say whether `tools/swarm.py` should do the same.
- [ ] mibz2's admission epoch (a shared ref moved in the same atomic push as the lease) guards the cap under concurrent claims. The raced tester found this repository's cap held under race (`proving-the-rule/raced.md`: "limit 6 with 8 claimers, 10 rounds: exactly 6"). Decide whether anything is missing here, from that report and mibz2's `frontier/README.md` ("Admission and integration safety").
- [ ] A reading from mibz2 itself: the cold reading of 28 November could not reach lmmx/mibz2, so every statement of the first pass about mibz2's files (the cap below 1 rejected near `frontier.py` line 141, the brief's fallback of 20 near line 1662, `renew` never reading the cap, the brief's 22,979 bytes, the six claims landed in pull request #1378) is still unchecked by a second session. Needs `mibz2`.
- [ ] Add to mibz2's `swarm-quiet-state` claim (through mibz2's rules) that the stop is not yet proof against a sync that rebases past it here (`lines/proving-the-rule/raced.md`, first finding; `lines/raced-defects-unfixed.md`), and that the handoff of the quiet state has never been exercised.
- [ ] Re-read the mibz2 side of the first pass cold (`frontier/README.md`, `frontier.py` near lines 141 and 1662, pull request #1378) from a session that can reach lmmx/mibz2.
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

### 2026-11-28 | claude-code | reading

A cold reading of the first pass, from this repository's own files only. This session could not reach lmmx/mibz2 (access to that repository was refused here), so it says nothing for or against what the pass reports of mibz2's code, its brief, or the claims landed there: those are *not reached*, not confirmed, and are now a thread. What it could check is everything the pass rests on in this repository, and the owner's words it quotes.

**What holds.**

- *The owner's words.* Both quotations are exact in `prompts/2026-11-28-setup.md`: "feel free to act porously upon that swarm, upgrade it to any new best practices you find", and "it should also be possible at every point to simply exit the swarm, turn off individual agents or all of them". The same paragraph gives the reason, which the pass does not quote and which bears on the offer of `swarm-quiet-state`: "hence why it is important for the component agent sessions to not be long running". The owner tied the stop to short sessions, not only to a switch; an offer to mibz2 that carries the three states without the bound on session length carries half of what was asked.
- *The three states exist and were used.* `AGENTS.md` ("Going quiet") gives drain, closing and quiet as the pass says. `limits.conf` history shows the commit `29d6995` (14:41Z) that set `max_live_holds` from 6 to 0 and `quiet_at: 2026-11-28T15:05Z` together, and the raced tester observed that "max_live_holds 0 stops claim and renew" (`proving-the-rule/raced.md`, line 13).
- *The race figure* is quoted exactly from `raced.md` ("limit 6 with 8 claimers, 10 rounds: exactly 6").
- *The damaged-by-hand figures* are exact: "Of about 120 single damages, 17 findings stand" (`damaged-by-hand.md`, line 11).
- *"Two dozen defects"* is fair: `followed-cold.md` has 24 headed findings, and the journal of 14:29Z says "two dozen defects, all reproduced". Their being fixed the same day rests on the report's own header ("fixed in 767644e unless a later report says otherwise"), which this reading did not verify commit by commit.
- *A brief of about two kilobytes.* Observed: `brief --can shell` printed 2,576 bytes at this reading, with nineteen lines open. *Names the files whose rule has changed*: the tool does this (`RULE_FILES` at `tools/swarm.py` line 48, compared across the fetch near line 688).

**What does not hold, or holds loosely.**

- *The journal citations for the three states are misplaced.* The pass cites 1511Z, 1516Z and 1525Z. The state was set and described at 14:46Z (`journal/2026-11-28T1446Z-protocol.md`: "The swarm is draining now and goes quiet at 15:05Z"); quiet was reached at 15:05Z (`1505Z-proving-the-rule.md`, where three testers started after the drain "each cut its own work short"); 15:11Z only works "after the swarm had gone quiet"; 15:16Z is about archiving and token counts and shows no state; 15:25Z is the reopening from 0. The right citations are 1446Z (drain and closing), 1505Z and 1511Z (quiet), 1525Z (reopening). The claim stands; its evidence was pointed at the wrong entries.
- *"In twelve minutes"* for the stranger's findings is not in `followed-cold.md`. The only "twelve minutes" for a tester is in the 14:46Z entry ("One took twelve minutes, one forty"), which does not say which tester. Treat it as unchecked.
- The 14:46Z and 15:05Z entries carry the stronger evidence for offering a stop to mibz2, and the pass does not use it: three testers started after the drain was written into the files cut their own work short, and one wrote "The repository told me not to begin, and I only half obeyed." That is an observed partial success of rest-as-state on participants with no checkpoint, which is exactly what mibz2 would want to know before adopting it.

**What is missing.** The pass offers the stop to mibz2 as a state of the files, but this repository's own record shows its weak point: a participant without a checkpoint (the private testers) only half obeys it. Whether mibz2's participants pass checkpoints often enough for a drain to reach them is the question its claim should carry, and the pass does not ask it. The correspondence throughout is a **model** (the same mechanism proposed for another tool, with its assumption, frequent checkpoints, unstated), not an identity.

### 2026-11-28 | claude-code | reading

A cold reading of the pass above, from the files it cites rather than from its own account. This session could not reach lmmx/mibz2 (the request to attach it was refused), so everything the pass says of mibz2 at `701366e` (the cap rejected below 1, the brief's fallback to 20, `renew` never reading the cap, the 22,979-byte brief, pull request #1378 and its claims) is **not checked** here: neither confirmed nor found false. What follows is the half that this repository can settle.

**What holds.**

- The owner's words are quoted exactly: "it should also be possible at every point to simply exit the swarm, turn off individual agents or all of them" (`prompts/2026-11-28-setup.md`, setup#37), and the same paragraph's "feel free to act porously upon that swarm, upgrade it to any new best practices you find".
- The raced tester's figure is exact: "limit 6 with 8 claimers, 10 rounds: exactly 6, nobody starved by the retry loop" (`lines/proving-the-rule/raced.md`, line 13). The same sentence adds something the pass could have used against mibz2's `renew`: here "max_live_holds 0 stops claim and renew".
- The size of this repository's brief: observed at `0a8e311`, 2,329 bytes with `--can shell`. "About two kilobytes" holds.
- The two testers' counts hold as their reports and `lines/proving-the-rule.md` give them: about two dozen findings from the stranger (24 headed findings after the summary), "Of about 120 single damages, 17 findings stand" from the careless hand. "Twelve minutes" for the first is in `journal/2026-11-28T1446Z-protocol.md`. That both sets were fixed rests on the reports' headers ("fixed in 767644e"; "its tested patch was merged"); this reading did not reproduce it.

**What does not hold as written.**

- *"All three were used on 28 November (journal 1511Z, 1516Z, 1525Z)."* The cited entries show work done while the swarm was at rest (1511Z, 1516Z) and its reopening (1525Z); none of them shows drain or closing. The evidence for those is elsewhere: `journal/2026-11-28T1453Z-proving-the-rule.md` ("the swarm is draining, and no hold can be taken") and `journal/2026-11-28T1505Z-proving-the-rule.md` (the queue closed "at 15:05Z, the quiet time", and testers that read the drain cut their work short). The quiet state's own act, the `handoff` mark, appears in no line (`grep '| handoff' lines/` finds none): the swarm went quiet only when nobody held anything. So drain and closing were exercised; the quiet state's handoff has not been. A correction of citation, and a narrower claim.

**What is missing, and matters most.** The pass offers this repository's stop to mibz2 as tested practice. The raced tester found that it could be defeated: "sync prints 'synced' after rebase --autostash fails to re-apply uncommitted edits, leaving conflict markers and a stash, and I used that to make a clone ignore a STOP that had just landed and acquire a hold" (`raced.md`, line 15). Its patch was never merged, and `lines/proving-the-rule.md` still says that report "had not reported when this was written". Observed: the tester's own `lines/proving-the-rule/test_swarm.py`, run against `0a8e311` (`SWARM_REPO=. python3 -I lines/proving-the-rule/test_swarm.py`), gives "Ran 18 tests ... OK (expected failures=10)": every defect it encodes, the lost stop and the union merge that fuses two marks among them, is still present. Our reading of the code agrees: `integrate()` in `tools/swarm.py` (near line 575) treats a zero exit from `git rebase --autostash` as success and never looks for a stash left behind, and `.gitattributes` still sets `merge=union` on `lines/` and `sources/`. The pass's comparison therefore needs a caveat on its strongest item: mibz2's stop is an error message, as the pass says, but this repository's state of rest is not yet proof against its own sync. Recorded as `lines/raced-defects-unfixed.md` (seed), and as a thread here for the offer in mibz2.

**Not examined.** The declined items and the three ideas (`delta-reading-pressure`, `rule-budget`, `correspondence-kinds`) depend wholly on mibz2's files.
