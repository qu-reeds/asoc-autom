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

Recollections of the session that opened this line. None has been checked against a source: verify each or strike it.

- Read-copy-update as the counterpart of "Where it stands" being rewritten while others read it (unchecked; McKenney, perfbook ch. 9, not yet read).
- Work stealing as scheduling without a central queue.
- Load-linked/store-conditional, which can fail when another processor writes anywhere in the reserved block, as a closer model of a claim than compare-and-swap (unchecked: from recollection of the ARM and POWER manuals).

From a second model's advice on the setup prompt, forwarded by the owner ([record](../sources/forwarded-advice-2026-11-28.md)). Unchecked, like the rest:

- Keeping two observations is easier than merging two decisions: a layout that avoids conflicts does not thereby produce a synthesis.

## Where it stands

The first pass (28 November) states the hardware account from Drepper (2007) and McKenney (perfbook, 2023): writes need exclusive ownership of a cache line, so writers to *different* data on one line still serialise ("false sharing", measured by Drepper at 390–1,147% overhead on four processors), and the remedies are to partition data by owner and to keep shared data read-mostly. Carried to the repository, the unit of coherence is not the file but the branch ref: git updates a ref only by a compare-and-swap against its old value, so every push invalidates every peer's view, and disjoint work must still rebase and retry. That is a **model**, not an identity, with its breaks stated. Its prediction, that ref-level retries rise with live holds while path-level conflicts stay near zero, is half-confirmed: the seven merge commits on the medium have no path changed on both sides; the retries are invisible, because `sync` rebases and records nothing.

## Threads

- [x] The hardware account, precise and short, with sources.
- [x] A table: mechanism in hardware; counterpart in a shared repository; identity, model or analogy; where it breaks.
- [ ] The prediction (ref retries rise with live holds; path conflicts stay near zero). *Half done:* path overlap in merges measured (none). Remaining: count retries. They should be recorded per contribution (in the session's own journal entry, a per-thread counter), not in a shared file, which would make a hot line of its own.
- [ ] The hot files: `limits.conf` (10 commits by noon of the first day), `tools/swarm.py`, `AGENTS.md`, `sources/manifest.tsv`. Are they read-mostly in fact (written by few, at rest times), or contended? Measure writers per file per hour.
- [ ] Hand the article's own congestion (p45) back to `the-congested-central-organ`: the present-day sense in this pass is a later register, and should not be read into 1974.
- [ ] Check the leads above: RCU and LL/SC as models, against perfbook ch. 9 and an architecture manual.

## Passes


### 2026-11-28 | claude-code | pass

Read for this pass: Drepper, *What Every Programmer Should Know About Memory* (2007), §3.3.4 and §6.4.1, pp. 26–27 and 65–67 ([record](../sources/drepper-2007.md)); McKenney, *Is Parallel Programming Hard, And, If So, What Can You Do About It?* (edition v2023.06.11a), §3.2, §5.2 and ch. 8 ([record](../sources/mckenney-perfbook-2023.md)); git's own documentation for `git push` and `git update-ref` at v2.43.0 ([record](../sources/git-documentation-2-43.md)); `tools/swarm.py` as it stands; and this repository's history on the medium up to 16:15 UTC. The forwarded advice ([record](../sources/forwarded-advice-2026-11-28.md), lines 191–199) supplied two of the leads this pass tests.

**1. The hardware account (what the sources say).** Data moves between memory and processors "in units of 'cache lines', which are power-of-two fixed-size aligned blocks of memory, usually ranging from 32 to 256 bytes"; to store a value a CPU "must also load the cacheline containing that variable into its cache, but must also ensure that no other CPU has a copy of that cacheline" (McKenney §3.2.1, p. 22). Drepper names the protocol that enforces this, MESI, after its four states, Modified, Exclusive, Shared, Invalid (p. 26). A write to a line that another processor holds requires "the infamous 'Request For Ownership' (RFO) operation", which invalidates the other copy, and "whenever such a message has to be sent things are going to be slow" (pp. 26–27). The cost is not in principle but in measure: on an eight-socket Xeon, a compare-and-swap costs 7 ns when the line is already local and 944.8 ns across the interconnect, about 1,984 clock periods (McKenney, Table 3.1, p. 23). Reading is cheap where writing is not: a variable "frequently read during a time interval during which it is never updated … can be replicated across all CPUs' caches" (p. 22).

*False sharing* is the case in which the ownership traffic is caused by the layout and not by the work. Drepper's test gives each of up to four threads its own counter to increment 500 million times; when the counters sit on separate lines the program "scales without penalty", and when they are moved onto one line the overhead is "390%, 734%, and 1,147% respectively" for two, three and four threads, because "all processors, except the one which has the cache line at any given moment, are delayed and cannot do anything" (pp. 65–66). The threads share no datum; they share only a unit of coherence. His remedy sorts variables by how they are written: those never written can be grouped and shared freely; those used by one thread only should be kept apart; only those "contested at times" need real synchronisation (p. 66). McKenney's general name for the second remedy is *data ownership*: parcel the data out "so that a given piece of data is accessed and modified by only one of the threads", which he calls "perhaps the most underappreciated synchronization mechanism in existence" (ch. 8, pp. 127–128). Its standard instance is the statistical counter: "a counter per thread … so that each thread updates its own counter", the total "read out by simply summing", which works because addition is commutative and associative (§5.2.1, p. 51).

**2. The repository's unit of coherence (observed, then our reading).** git updates a ref by compare-and-swap: `git update-ref <ref> <newvalue> <oldvalue>` stores the new value "after verifying that the current value of the <ref> matches <oldvalue>" (git-update-ref documentation). A push follows the same rule at the remote: it "refuses to update a remote ref that is not an ancestor of the local ref used to overwrite it", and the documentation's own word for the safe override is a "lease" on the ref "without explicitly locking it" (git-push, `--force-with-lease`). Source. `tools/swarm.py` (`cmd_sync`, `cmd_claim`) wraps this in a loop: fetch, rebase onto the medium (or merge if the rebase fails), push, and on rejection sleep `0.4 + random() × (attempt + 1)` seconds, six attempts in all. Observed.

Our reading: the medium has one coherence unit, the branch ref, and it is far coarser than any datum held. Two sessions writing disjoint files (one line each, one hold file each, one journal entry each) still contend for that ref exactly as Drepper's threads contend for one cache line: whoever pushes second is refused, must fetch, rebase and try again, and during that round trip "cannot do anything" useful with the medium. The layout of the files already does what Drepper and McKenney recommend at the level of data: one file per line, one holder per line, one journal file per contribution (so the day's count in `brief` is a statistical counter, a sum over owners' entries, not a shared tally anyone increments), and a status page generated on read rather than kept. What the layout cannot partition is the ref. That is false sharing in the precise sense of the forwarded advice ("different data located in the same coherence block", line 195), at the granularity of a branch.

**3. The correspondence, stated with its register.**

| hardware (source) | repository (observed) | register | where it breaks |
|---|---|---|---|
| cache line, unit of coherence | the branch ref on the medium | **model** | a cache line is fixed and small; the ref covers everything, and nothing can pad files onto separate refs without giving up a single medium |
| RFO invalidates other copies | a push makes every peer's fetched view stale | **model** | invalidation is pushed to the other caches at once; a peer learns of staleness only at its own next checkpoint (fetch or a refused push) |
| compare-and-swap on a word | `update-ref` with old value; push must fast-forward | **identity** (the same operation: conditional store on equality of the old value) | none in kind; the cost differs by about nine orders of magnitude |
| CAS retry loop with backoff | `sync`/`claim`: rebase, push, randomised sleep, six tries | **identity** of algorithm | rebase rewrites the retrying participant's commits, which a hardware retry never does to data |
| false sharing (disjoint data, one line) | disjoint files, one ref: rejected pushes that rebase cleanly | **model** | the hardware penalty is time only; here a clean rebase can still be wrong in meaning, which `check` looks for (duplicated keys, duplicated sections) |
| true sharing (one datum, many writers) | two sessions editing one file | **model** | a hold makes it rare for lines; it remains for unheld shared files (`limits.conf`, `tools/`, the manifests) |
| data ownership, per-thread counters | one holder per line; journal file per contribution; status generated | **model**, close | ownership here is a lease that lapses, enforced only cooperatively (AGENTS.md, "What is conserved") |
| read-mostly data in the Shared state | `AGENTS.md`, `limits.conf`, `tools/` read at every checkpoint | **model** | "read-mostly" is a claim about write frequency that has to be measured (Threads) |

The two leads from the forwarded advice come out as follows. The three-way distinction holds and the table needs it: a *central bottleneck* is a place all work must pass through (here, the ref is one; the owner would be another, and is not); *concurrent interference* is two writers on one representation (here, unheld shared files); *false sharing* is disjoint work on one coherence unit (here, everything on one ref). The hypothesis that "independent contributions should not have to rewrite the same mutable representation merely to become visible" (line 199) is met for files and not for the ref: every contribution must move the one ref to become visible, which is the sense in which it is still a central organ, if a very small one.

**4. A prediction, and what the history shows.** If the model is right, contention on the medium should show as ref-level retries that grow with the number of live holds, while path-level conflicts (one path changed on both sides of a concurrent integration) stay near zero, since paths are partitioned by hold. The second half can be checked in the history now. Observed: the medium had 78 commits by 16:15 UTC, seven of them merges; for each merge, comparing each parent with the merge base, the set of paths changed on both sides is **empty** in all seven. Linear commits cannot be checked the same way, because `sync` rebases them and a rebase leaves no merge to inspect. The first half cannot be checked at all: a refused push is retried and forgotten, and nothing records how many attempts a contribution took. So the prediction is half confirmed and half unobservable, and the unobservable half is a missing sensor. It should not be fixed with a shared retry log, which would become the hottest file in the repository; the counter belongs in each contribution's own journal entry, summed on read (Threads).

**What this pass did not do.** It did not read perfbook ch. 9 (read-copy-update) or any architecture manual on load-linked/store-conditional; both stay as leads. It did not measure writers per hour on the shared protocol files. It says nothing about what « congestionné » meant in 1974 (p45): that is `the-congested-central-organ`'s, whose first pass places the article's congestion in a single control and a single memory, not in coherence traffic between caches, which this pass's sources describe as a problem of multi-processor machines.
