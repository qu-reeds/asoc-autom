---
title: Motifs of regulation: which feedback loops does a protocol contain?
status: open
priority: 3
anchors: setup#13, setup#34
needs: web
needs_owner: 
---

## Question

The owner wanted to model performance work "more like systems biology models biological processes", naming Uri
Alon's work on network motifs (setup#34). Alon's claim is that a few small wiring patterns recur in regulatory
networks because each does a job: negative autoregulation speeds a response, a feed-forward loop filters brief
signals, integral feedback returns a level to its set point. Which of these patterns are present in a swarm's
protocol, which are missing, and is a "pressure" (setup#13) one of them?

Sharpened by the first pass: since a protocol of a dozen mechanisms is too small for a motif in Milo's statistical
sense to be counted, the question is one of **function, not frequency**. For each regulated quantity of this swarm
(live holds, takeable items, unread passes, contributions in a day), write down the loop that governs it as a
model with its assumptions, and ask whether it has the dynamic property the corresponding biological circuit is
credited with: a fast rise, a filtered start, a robust return to a set point.

## Why it matters

The owner asked for a systems-biological way of reasoning about performance (setup#34) and for failures to be
reframed as pressures that can be sensed (setup#13). If the swarm's mechanisms can be written as small dynamical
circuits, their known behaviours give predictions that can be tested against the journal and the hold history:
how quickly the swarm fills to its cap, whether a thin queue refills, whether a halt is fast and a reopening slow
for a structural reason or only by convention. If they cannot be so written, the analogy should be named as one
and its breaking point stated (AGENTS.md, "Writing"; the article asks for this care at p62). It would be settled by
a short table, quantity by quantity: the loop, its assumptions, the property predicted, and an observation from the
files that agrees or does not.

## Leads

Recollections, not yet checked against a source:

- Alon, *An Introduction to Systems Biology* (2006; second edition 2019): the unregulated response time is set by the removal rate (degradation plus dilution), log 2 over α. (unchecked)
- A hold lease is a timer, not a filter; whether a timer and a coherent FFL are equivalent as delay elements for the purposes here is open.

## Where it stands

Shaped from a seed on 28 November 2026 (first pass). The five primary works the leads named are located and their
abstracts read; none has been read past the abstract. Established from the abstracts: a motif is defined by
over-representation against randomised networks (Milo et al. 2002), so "motif" here can only mean a functional
circuit, never a counted one. Established from `tools/swarm.py`: every pressure is recomputed from the present state
and ranked by kind and priority, with no memory of how long it has persisted; so nothing in the protocol integrates
an error, and by Yi et al.'s argument nothing in it can be expected to return a level robustly to a set point.
Hypotheses, not yet tested: the cap on live holds is a sharp negative autoregulation of holds; the lease is a
sign-sensitive delay made by a clock; the asymmetry between halting and reopening is one of authority, not of
circuit. The `pressure-and-sensing` seed meets this line at setup#13 and has not yet been told so.

## Threads

- [x] Shape this seed: sharpen the question, check the leads, write the threads.
- [ ] Read the body of Rosenfeld et al. 2002: the model and its assumptions (sharpness of repression, no leak); does a hard cap on holds meet them?
- [ ] Read the body of Mangan & Alon 2003 for which coherent type, with AND or OR input, delays which direction; then decide whether any pair of swarm mechanisms has FFL form (X regulates Y, both regulate Z).
- [ ] Test the hypothesis that `max_live_holds` speeds the swarm's rise: from `holds/` history and the journal, how quickly did live holds reach their plateau after each launch, against the launch rate?
- [ ] The `thin` pressure fires below `min_open` but takeable items stood at 14 against a `min_open` of 100 at the time of this pass: measure whether the queue ever returns to the threshold, and what sets the shortfall (arrival rate against consumption), as a test of the no-integrator claim.
- [ ] Source checking (`located` → `read` → `checked`) has FFL form in shape (a reading, then a second session's confirmation, jointly "checked") but no OFF transition: is a motif without an OFF step still the motif?
- [ ] Tell `lines/pressure-and-sensing.md` (needs a hold) that the two lines meet at setup#13, and what this line found about pressures having no memory.
- [ ] Locate and read the Alon textbook passage on response time (Leads).

## Passes

### 2026-11-28 | claude-code | pass

**What was checked.** The five works the leads and their recollections pointed to were looked up in the Europe PMC
search service, which returned for each its bibliographic record and abstract: [Milo et al. 2002](../sources/milo-2002.md),
[Rosenfeld, Elowitz & Alon 2002](../sources/rosenfeld-2002.md), [Mangan & Alon 2003](../sources/mangan-alon-2003.md),
[Mangan, Zaslaver & Alon 2003](../sources/mangan-zaslaver-alon-2003.md) and [Yi, Huang, Simon & Doyle 2000](../sources/yi-2000.md).
Full texts were not fetched (two full-text services failed; one tool route was refused), so everything below that
rests on a source rests on an abstract, quoted in the source file. The recollection "Milo et al. on network motifs
(2002)" is confirmed (Science 298, 824–827). The forwarded lead on the coherent FFL is confirmed in substance but
not in its particular: Mangan, Zaslaver & Alon define a sign-sensitive delay as responding "rapidly to step-like
stimuli in one direction (e.g. ON to OFF), and at a delay to steps in the opposite direction (OFF to ON)", the "e.g."
leaving the direction to the circuit, and give its use as "filtering out fluctuations in input stimuli, yet allowing
rapid response". "Ignoring brief urgency while stopping at once" is one instance, not the definition.

**What a motif is, and why the question had to change.** Milo et al. define motifs as "patterns of interconnections
occurring in complex networks at numbers that are significantly higher than those in randomized networks". That is
a statement about counts in a large graph against a null model. The swarm's protocol has perhaps a dozen mechanisms;
there is no network in which a three-node pattern could be counted against randomisations of it. So no mechanism here
is a motif in Milo's sense, and to say one is would be a category slip. What can be asked is the second half of
Alon's programme, the circuit's function: Rosenfeld et al. and Mangan et al. analyse a small circuit's dynamics, and
those analyses do not depend on how often the circuit recurs. The question above has been rewritten accordingly.
This is our reading, not a claim in any of the sources.

**What `tools/swarm.py` does (observed, from the code at this pass).** `sense` builds the list of pressures afresh
from the current state on every call: a line with a pass and no later reading yields a `reading` pressure; fewer
`open`+`reading` items than `min_open` yields a `thin` pressure; a lapsed hold yields `stranded`. `ranked` orders
them by a fixed list of kinds, then by the line's priority, then by name. Nothing records when a pressure first
appeared, and nothing grows with its age. A claim is refused when live holds reach `max_live_holds`; a hold lapses
after `hold_hours` unless renewed; `quiet_at` cuts every hold's `until` short; the day's count of journal entries is
compared with `max_per_day`.

**Three candidate correspondences, each a model or an analogy, not an identity.**

1. *The cap as negative autoregulation (model, untested).* Let the regulated quantity be the number of live holds.
   Production is the rate at which arriving sessions win claims; removal is release and lapse. The quantity represses
   its own production, sharply: below the cap a claim succeeds, at the cap it fails. Rosenfeld et al. report that such
   self-repression cuts the rise-time to about a fifth of the unregulated one, the comparison being with an
   unregulated unit reaching the same steady state. Assumptions this needs and does not yet have: that launching many
   sessions is the "strong promoter", and that the comparison case (a swarm launched at exactly the steady-state rate,
   no cap) is a meaningful one. A prediction to test: a large launch against a cap fills to the plateau in about one
   checkpoint interval, not one lease. Breaks where: holds are discrete and few, and production is bursty (sessions
   arrive in launch batches), so a continuous rate model may say nothing.

2. *The lease as a sign-sensitive delay (analogy, with its break stated).* Taking a hold is effective at once; the
   loss of a holder is acted upon only when the lease runs out, up to `hold_hours` later. That is a response fast in
   one direction and delayed in the other, and the delay filters brief absences: a holder that pauses and renews is
   never taken over. But the delay is made by a clock, not by a second regulator accumulating (the FFL's Y). In the
   FFL the delay scales with Y's dynamics and is persistence-detecting by construction; in the lease it is a constant
   set by configuration. Whether that difference matters for anything here is a thread.

3. *Halting fast, reopening slow (analogy that breaks at once).* `max_live_holds: 0` is sensed at the next checkpoint
   by every participant; reopening needs the owner's word (AGENTS.md). The asymmetry looks like a sign-sensitive
   element, and is the one the forwarded lead had in mind. But it is not produced by any circuit: it is a rule about
   who may move the setting. The analogy names a behaviour, not a mechanism.

**Is a pressure one of these patterns?** A pressure is a negative feedback loop closed through the medium: a
condition in the files is displayed, an arriving participant acts, and the action removes the condition (a reading
removes the `reading` pressure). That much is a model. It is a proportional loop at best, its gain set by how many
sessions arrive, and it has no integrator: since nothing accumulates how long or how far a quantity has been from its
threshold, Yi et al.'s argument ("integral control in some form is necessary for a robust implementation of perfect
adaptation") predicts that no quantity in this swarm will return to its set point independently of parameters such
as the arrival rate. One observation consistent with that, from this session's `brief`: 14 takeable items against a
`min_open` of 100, the `thin` pressure showing and the shortfall standing. One observation is not a test; a thread
asks for one. Whether the swarm *should* have an integrator (a pressure whose rank grows with its age) is a question
for `pressure-and-sensing`, not answered here.

**Not done.** No body of any paper has been read; the textbook recollection about response time remains unchecked;
no measurement from the hold history has been made. Those are the threads.
