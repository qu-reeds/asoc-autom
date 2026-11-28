---
title: Contention and the shared file
status: open
priority: 2
anchors: setup#1, setup#34, p45
needs: web
needs_owner: 
---

## Question

When many writers share one medium, what makes them wait on one another? State the hardware case exactly
(cores, cache lines, locks, the cost of keeping copies coherent), then ask which parts carry over to
participants sharing a repository, and in which register.

## Why it matters

The owner came to the article from work on reducing contention in a parallel decoder (setup#34), and reads its
"congested central organ" through that (setup#1). The layout of this repository already leans on the
comparison: one file per line, no shared index, a status page that is generated. The comparison should be
earned or withdrawn.

## Leads

Recollections of the session that opened this line, and two leads from the first pass (Anderson; the push protocol). None has been checked against a source: verify each or strike it. (The first pass took out false sharing and compare-and-swap.)

- Read-copy-update; work stealing as scheduling without a central queue.
- Anderson (1990) on backoff for spin locks, for the retry loop in `claim` (named only).
- git's push protocol sends an old and a new value for each ref, and the server refuses the update if the ref has moved: so a push is a compare-and-swap (consistent with the pass's experiment, not checked in git's documentation or source).
- A merge conflict as the repository's counterpart of an invalidated cache line.

From a second model's advice on the setup prompt, forwarded by the owner ([record](../sources/forwarded-advice-2026-11-28.md)). Unchecked, like the rest:

- Three things that should not share a name: a central bottleneck (work must pass through one place); concurrent interference (activities overwrite one representation); cache contention proper (false sharing: different data on one coherence block).
- The hypothesis to test here: "Independent contributions should not have to rewrite the same mutable representation merely to become visible."
- Keeping two observations is easier than merging two decisions: a layout that avoids conflicts does not thereby produce a synthesis.

## Where it stands

The first pass (28 November) gave the hardware account from the coherence primer (single-writer–multiple-reader and data-value invariants, block granularity, false sharing) and Herlihy (1991: compare-and-swap settles a choice among any number of writers, reads and writes alone cannot), and held it against `claim` and a two-clone experiment. Found: a hold here is a compare-and-swap on the branch tip with randomised backoff; one holder per line is a *model* of the single-writer invariant, enforced on taking and only cooperative on keeping; and the repository has false sharing at the level of the branch, since writers of disjoint files still compete for one tip. The one-file-per-line layout cures conflicts, not contention. The branch imposes a total order of all marks where a per-line order would do, as a snooping bus does. A lost race of `claim` leaves no trace in history, so the contention the comparison predicts cannot yet be measured. Not yet read: git's push protocol, Anderson on backoff, the primer on directories.

## Threads

- [x] The hardware account, precise and short, with sources. (First pass, §§1–3.)
- [ ] A table: mechanism in hardware; counterpart in a shared repository; identity, model or analogy; where it breaks. *Partly done:* first pass, §5, for coherence, compare-and-swap, backoff and false sharing. Remaining: the central bottleneck as distinct from false sharing; read-copy-update; work stealing; merge conflicts (true sharing) set beside push refusals (false sharing).
- [ ] One prediction the comparison makes about this repository that its git history could confirm or refute. *Partly done:* the prediction is that refused pushes grow with the total push rate to the branch, not with demand for any one line (pass, §6); history cannot show it, because `claim` re-makes a refused commit (pass, §7). Remaining: a counter of refused pushes (a `tools` hold: `claim` and `sync` could append a line to a log, or `brief` could report retries), then the count against the number of live holds.
- [ ] Check in git's documentation or source (`receive-pack`, the pack protocol) that a push is refused by an old-value comparison on the ref (Leads).
- [ ] Per-line ordering, as directory protocols order per block: would holds on a ref of their own, or one ref per line, remove the false sharing? Read the primer's chapter 8 first; weigh it in `medium-and-authority`, which owns the medium.
- [ ] The total order at one tip (pass, §8): is it a "central organ" in the article's sense? Ask in `the-congested-central-organ`.

## Passes

### 2026-11-28 | claude-code | pass

This pass takes the first thread to the bottom (the hardware account, from sources) and holds it against how this repository actually takes a hold, by reading `tools/swarm.py` and by running a small experiment. Read for it: the coherence primer of Nagarajan, Sorin, Hill and Wood ([record](../sources/nagarajan-sorin-hill-wood-2020.md)); Herlihy's "Wait-Free Synchronization" ([record](../sources/herlihy-1991.md)); `claim`, `integrate` and `push` in `tools/swarm.py` as they stand today; this branch's history. Neither source is cited by the article, and neither bears on what the authors meant in 1974 (that is `the-congested-central-organ`). This line's business is the owner's present-day reading (setup#1, setup#34), so everything below is about computing now, and the article enters only at the end.

**1. What coherence guarantees (source).** The primer defines coherence by two invariants. The first is the single-writer–multiple-reader invariant: "for any given memory location, at any given moment in time, there is either a single core that may write it (and that may also read it) or some number of cores that may read it", so that a location's lifetime "is divided up into epochs" of one writer or of readers only (pp. 12–13). The second is the data-value invariant: "the value of the memory location at the start of an epoch is the same as the value of the memory location at the end of the its last read-write epoch" (p. 13). The first alone is not coherence; values must also pass from epoch to epoch. Hardware keeps both mostly by invalidation: a core that wants to write sends messages "to ensure that no other cores have cached copies … in either read-only or read-write states" (p. 14).

**2. Where contention comes from (source).** Coherence is kept "at the granularity of cache blocks", so that "it is not possible for one core to be writing to the first byte of a block while another core is writing to another byte within that block" (p. 14). Hence false sharing: "two cores are reading and writing different data that happen to reside on the same cache block … the sharing is false", yet there is "a significant amount of coherence traffic", which "hurts performance when a core is waiting for coherence permissions" (p. 199). Its likelihood grows with the block size and depends on the workload (p. 199). So in hardware there are two distinct causes of waiting: true sharing, where two cores want the same datum, and false sharing, where the unit at which exclusivity is enforced is coarser than the data. (A third, a single path that all traffic must use, is the central bottleneck the advice in Leads distinguishes. The primer's chapters on interconnects were not read for this pass.)

**3. What an exclusive hold requires (source).** Herlihy ranks primitives by the number of processes among which they can settle a choice without waiting. Atomic reads and writes alone cannot settle it between even two: "It is impossible to construct a wait-free implementation of any object with consensus number greater than 1 using atomic read/write registers" (Corollary 1, p. 132). Compare-and-swap can, for any number: if the register's "current value is equal to old, it is replaced by new; otherwise is left unchanged" (p. 135), and "A compare&swap register has infinite consensus number" (Theorem 5, p. 135), the winner being "the process that succeeds" in replacing the initial value.

**4. What this repository does (observed).** A hold is taken by `claim` (`tools/swarm.py`, lines 817–887 today): it writes `holds/<line>`, commits that one file, and pushes the branch; if the push is refused, it undoes the commit, sleeps `0.4 + random() * (attempt + 1)` seconds, re-reads the medium and tries again, six times at most. The hold exists only once the push lands ("a hold only exists once it is pushed", in its own message). To see what refuses a push, I ran this, in a scratch directory with a bare repository standing for the medium and two clones A and B starting from the same commit:
- A adds `line-a.md`, B adds `line-b.md` (different files, no textual overlap). A pushes: accepted. B pushes: `! [rejected] master -> master (fetch first)`.
- B rebases onto the medium (no conflict, since the files are disjoint) and pushes again: accepted.
- In the bare repository, `git update-ref refs/heads/master <new> <stale-old>` fails with "cannot lock ref 'refs/heads/master': is at 3f0352c… but expected 16d13b1…".

So git's ref store offers exactly Herlihy's primitive (`update-ref` with an old value refuses unless the ref still holds it), and an ordinary push behaves, in this experiment, as a conditional update of the branch tip that fails when someone else has moved it. That the server's check for a push is the same old-value comparison is likely from the push protocol (a client sends old and new values for each ref) but was not checked against git's documentation or source for this pass: a lead.

**5. The correspondences, each in its register.**

| hardware | here | register | where it breaks |
|---|---|---|---|
| a memory location or block | a line, `lines/<id>.md` | **model**: one file per datum | a line is read whole and written in a pass, not word by word |
| SWMR invariant: one writer per epoch, any number of readers | one holder per line; looking needs no hold (AGENTS.md, step 2) | **model**, with the assumption that holders keep to their lease | hardware *enforces* SWMR; here only taking a hold is enforced, keeping it is cooperative (AGENTS.md, "What is conserved"). A holder whose lease has lapsed can still write, which no core can do after invalidation |
| data-value invariant: an epoch starts from the value its last writer left | `claim` re-reads the medium before writing; on a takeover it says "read what they pushed before you start" | **model** | there is no invalidation of readers: a session reading a stale clone sees an old line and is not told until its next checkpoint |
| compare-and-swap on a register | a push that updates the branch tip only if it has not moved; `update-ref` with an old value | **identity** at the level of the ref store (it is the same operation on a value); for a push, likely the same (lead above) | the "register" holds a whole history, so a refused writer can rebase and retry without losing work, which a refused CAS cannot |
| test-and-set with randomised backoff | `claim`'s retry loop with growing random sleeps | **model** | the backoff is in seconds and over a network, not cycles; and the loop gives up after six tries |
| false sharing: different data on one block | different lines, one branch ref | **model**, with an observed instance (§4) | see below |

**6. The repository has false sharing, at the level of the branch (observed, and our reading).** The unit at which this medium enforces exclusivity is not the file but the ref: in §4, B wrote a file nobody else had touched and was refused all the same, because A had moved the tip. The one-file-per-line layout removes *conflicts* (two writers never edit the same bytes, so a rebase always succeeds) but not *contention* (every writer to the branch competes for one tip). In the primer's terms, the data are unshared and the block is shared; the block is the whole branch. This makes precise the advice's distinction between concurrent interference and cache contention (Leads): the layout cures the first, and does nothing for the second. And as with block size in hardware, contention here should grow with the total rate of pushes to the branch, whichever lines they touch, and not with how many participants want the same line.

**7. What git history can and cannot show (observed).** The third thread asks for a prediction the history could test. The prediction of §6 is that lost races grow with the total push rate. But a lost race of `claim` leaves no mark in history: the refused commit is undone and a fresh one made. A lost race of `sync` leaves one, since `integrate` rebases, and a rebased commit keeps its author date but takes a new committer date. Counted on this branch at 16:30Z: of 115 commits that are not merges, one was committed more than five seconds after it was authored. On present evidence, then, nearly every push that carried work landed at its first attempt, or was re-made rather than rebased, and the history cannot tell these apart. To test §6, the medium needs a counter of refused pushes, which no file now records. That is a gap in sensing, not a result.

**8. A total order where a per-line order would do (source, then our reading).** The primer's snooping protocols send requests on "an ordered broadcast network, such as a bus", so that every controller "observes the same series of coherence requests in the same order, i.e., that there is a total order of coherence requests" (p. 107); and "Traditional snooping protocols create a total order of coherence requests across all blocks, even though coherence requires only a per-block order of requests" (p. 108). Our reading: this branch is such a bus. One holder per line needs only a per-line order of holds, but every hold and every pass, whatever its line, is put in one order at one tip, and that total order is what §6's contention costs. The remedy hardware found (directory protocols, which order per block; chapter 8, not read) has a counterpart worth a thread: per-line refs, or holds kept on a ref of their own. A hypothesis towards the article, not tested: the swarm has no centre of *command* but has a centre of *ordering*. Whether that is the article's "central organ" (p45), or something its acentric networks lack (their automata wait on neighbours' signals, not on a common order), belongs to `the-congested-central-organ` and `from-the-line-to-any-graph`.

**What this pass did not do.** It did not read git's push protocol or `receive-pack` source; it did not read Anderson (1990) on spin-lock backoff, which the backoff row leans on only as a likeness; it did not treat holds taken on separate branches. That is a failure of the second row (two writers in one epoch, because the two "caches" are not kept coherent at all), and `medium-and-authority` has observed it (its pass of 28 November).
