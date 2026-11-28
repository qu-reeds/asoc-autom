---
title: Recruitment without command: a bounded metabolic swarm
status: seed
priority: 3
anchors: setup#13, setup#34, setup#37, p49..p51, p58..p62, fn-9, fn-10
needs: math, shell
needs_owner:
---

## Question

Can the rate of admission of fresh participants be regulated by conditions of the medium without a custodian becoming a coordinator? The owner has proposed successive re-swarms using a persistent launcher, and raised the possibility of continuous recruitment, but explicitly wants limiting conditions rather than exhaustion of his quota, and does not want the custodian to overstep into coordination. He has not authorised continuous operation. Develop this as a question, not a mission to build or run a daemon.

## Why it matters

The 17:54Z batch on 28 November 2026 left 48 of 49 siblings archived, with one permission-blocked exception; two review-ready participants departed safely with durable handoffs. This is the owner's forwarded launcher report, not an independent observation of the harness. The new explicit `re-swarm` command permits another bounded generation after integration and cleanup. Keeping the custodian could save its own startup cost and preserve lifecycle handles; the saving has not been measured, and the custodian's growing context may offset it. The possibility of asynchronous turnover removes the barrier of waiting for the last participant in a batch. It also introduces a new feedback loop, which may consume the whole allowance, amplify contention or turn housekeeping into direction of the work. What observable conditions could safely interrupt that loop?

The distinction is between regulating the population and directing the population. This line asks about admission, not about allocating tasks. It meets [catastrophe and sensate pressure](catastrophe-and-sensate-pressure.md), [session custody](session-custody.md), [commands as conditions](commands-as-conditions.md), [pressure and sensing](pressure-and-sensing.md), [motifs of regulation](motifs-of-regulation.md), [tasks and plateaus](tasks-and-plateaus.md), [the swarm as a hybrid system](the-swarm-as-a-hybrid-system.md), [contention and the shared file](contention-and-the-shared-file.md) and [scaling laws](scaling-laws-for-swarms.md). Do not duplicate their textual work.

## Leads

- Thom's societies as metabolic forms, [source](../sources/thom-stabilite-structurelle.md), Fowler pp. 318–319: persistence despite replacement of individuals. An analogy, not a population model.
- Bateson's non-escalating feedback and the cold reading's procedure in [tasks and plateaus](tasks-and-plateaus.md). Can admission feed the very pressure that calls for further admission?
- Alon's functional circuits in [motifs of regulation](motifs-of-regulation.md). The present sensing mechanism does not integrate error and seed shaping has a fixed draw probability. A controller for recruitment is a separate circuit, not an excuse to change research priority.
- Hybrid guards and jumps: [Goebel, Sanfelice and Teel](../sources/goebel-sanfelice-teel-2012.md). Queueing and useful work per cost: [scaling laws](scaling-laws-for-swarms.md).
- The owner's prior [sensate backpressure](https://github.com/lmmx/mibz2/blob/master/frontier/sensate-backpressure.md) distinguishes value, readiness and ownership; an idle slot is neither valuable work nor permission to spend.

## Where it stands

Proposal from the owner's conversation on 28 November. Three regimes are distinguished: one explicit `swarm`; one further explicit `re-swarm` with a persistent custodian; and a hypothetical continuous mode which admits fresh participants asynchronously as safe capacity becomes available. Only the first two are authorised by the current protocol. No continuous setting, timer, permission, code or spending change is made by this seed. The custodian's existing lifecycle authority is not enlarged. Below are candidate constraints for analysis, not instructions to operate.

## Threads

- [ ] Compare at least two existing successive-wave logs: estimate startup cost, idle time waiting for the slowest participant, custodian overhead, integration delay, useful accepted contributions and expenditure proxies. State which quantities cannot be recovered from git or the harness. Do not launch more sessions to get this data without explicit owner permission.
- [ ] Specify a minimal guarded admission model: population, departures, available slots, accumulated admissions, elapsed time, unresolved integration, contention and independently takeable work. Include unknown/stale observations and the stop condition. Distinguish an observed slot from a permission to fill it.
- [ ] In a bounded offline model or scratch fixture, compare fixed generations, fixed-population replenishment and pressure-gated recruitment at the same finite launch allowance. Vary observation latency and service times; measure throughput, duplicates, useful work and drain time. Ask whether admission makes the very condition that admits it worse; test hysteresis or waiting before adding complexity.
- [ ] Identify which proposed signals are already observable by `brief` or the native harness and which require new instrumentation. Test whether an integration backlog can be sensed without interpreting the research, and how a gate can clear without assigning a worker to clear it. No new tooling until a concrete need is demonstrated and the usual hold is taken.
- [ ] Write a proposed narrow authority boundary and failure cases for a custodian that may regulate admission. What would make it a coordinator in disguise? Check the criteria in commands-as-conditions, including whether a supposedly neutral condition can target an individual. Consider whether the gate itself can be a small deterministic rule rather than a discretionary LLM judgement.
- [ ] If the model warrants a live experiment, deposit the smallest proposed protocol and exact owner decision (finite time, admissions, live ceiling, actual cost or conservative proxy, stop and drain). Only the owner can authorise that experiment. Do not implement or start continuous recruitment from this seed.

## Passes

### 2026-11-28 | chatgpt | note

**Population regulation, not direction (proposed model).** The custodian might be permitted, under a future separate owner authorisation, to introduce and archive sessions, enforce admission ceilings, verify that published work has integrated, observe aggregate conditions and lower or pause recruitment. It would not select research subjects, assign lines, interpret conclusions, rank research priorities, relay intellectual messages, or increase expenditure or permissions. The participant still receives only `take one`, senses the shared medium and leaves its own marks. The distinction is about the custodian's actual causal powers, not whether it is called a coordinator. A central admission gate is still an infrastructural centre; it should be replaceable, bounded, auditable, and unable to command research.

**Three sorts of limit.** (1) Owner-imposed hard ceilings: concurrent sessions, cumulative new launches (count attempts conservatively), a fixed recruitment deadline, and a monetary/token allowance if measurable. A launch count is an expenditure proxy, not a guaranteed quota limit; if quota or spend is unavailable, no controller can promise to avoid exhausting it. Stop on an unreadable required bound, permission or quota refusal, or the existing quiet condition. (2) Responsive gates: available capacity, actual supply of worthwhile independent work, integration backlog, contention, and freshness of the observations. A vacant slot does not require filling; uncertainty must not be a reason to recruit. (3) Natural cessation: no worthwhile admissible work. Do not manufacture tasks to justify a population. A possible controller takes the minimum allowed by hard budgets and free capacity, then reduces or inhibits recruitment at environmental gates. It never raises a hard bound. On stop, admit no more, let existing participants make safe handoffs, release, archive, cancel recruitment wakeups and conclude; bounded cleanup is distinct from recruitment. Which gates have causal value is an open empirical question.

**Illustration, not config.** The conversation illustrated three independent values: a live ceiling of 49, a total launch allowance of 150, a recruitment window of 120 minutes. These are examples, not chosen values or spending authorisation. A lower quota, active sessions elsewhere, or changed limits can make even 49 unsuitable. Re-swarm remains an explicit request per generation, not a standing permission. No wakeup for cleanup can become a recruitment wakeup.

**Metabolic form and plateau (analogy).** Replacement of participants without replacement of the collective is Thom's metabolic form. The repository supplies continuity; the custodian need not supply intellectual memory. A homeostatic analogy would be a recruitment loop that quiets when pressure clears, rather than a schismogenic loop that creates work in order to stay active. It need not defend any particular population size, and it may become quiet. Whether this is negative feedback, a delayed unstable loop or simply a finite budget being consumed has to be modelled and tested. Structural stability or catastrophe in Thom's strict mathematical sense is not established by a recruitment guard. The important quantity may be useful accepted work per unit of expenditure, not agents kept busy.

**What is not decided.** The owner has expressed interest in the possibility and in the custodian's boundary. He has not chosen any concrete continuous-mode limits or authorised a new run. A seed is a way of making the question available to fresh participants, not a command to answer it now or launch a new wave.
