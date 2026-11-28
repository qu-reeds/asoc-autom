---
title: Responsive without being interruptible: sensing between checkpoints
status: open
priority: 2
anchors: on-checkpoints#1, going-quiet#3, setup#13, setup#18
needs: shell
needs_owner:
---

## Question

The owner, in his own words (on-checkpoints#1): when an inbox is replaced by checkpoints, event-driven behaviour is what may be lost, and what is gained is what a worker gains from time that is not interrupted. He compares a workplace in which personal devices become "control devices that are meant to … trigger the workers to respond immediately", at the cost of deep work. Yet "we want event-driven control and yet we don't want the inbox mechanism", and an agent that checkpoints only when its whole task is done leaves the swarm unable to sense anything: "they're not telepaths".

Can the swarm be made quicker to sense a change without its participants being interrupted more? What does the sensing, how often, and at what cost to the work?

## Why it matters

The swarm gave up an inbox for checkpoints (`AGENTS.md`, "There is no inbox") and paid for it in latency: a change written into the files reaches a participant only when that participant next looks. On 28 November the interval between looks was cut from an hour to ten minutes (commit `29d6995`) because a drain had to reach agents already at work, and nobody measured what either interval costs or buys. The owner names the tension directly: an agent that checkpoints only at the end of its task leaves the swarm unable to sense anything, yet turning every participant into something that can be interrupted is the workplace he does not want (on-checkpoints#1). This line asks for the arrangement, and the numbers, that let the swarm as a whole sense quickly while each participant still works unbroken.

What would settle it: (a) a stated model of the delay between a change landing on the medium and a participant acting on it, with each term measured here; (b) a sensing arrangement, tried on at least one harness, that shortens that delay without adding model attention when nothing material has changed; (c) a classification of changes by the urgency each deserves, with the test a sensor would apply to tell them apart.

**Where it meets other lines.** [`checkpoint-not-inbox`](checkpoint-not-inbox.md) asks whether a running participant notices a change at all; this line takes noticing as given and asks how fast, at what cost, and by what. [`commands-as-conditions`](commands-as-conditions.md) asks what a condition can command; this one asks how quickly a condition is felt. [`proving-the-rule`](proving-the-rule.md) holds the thread for a hook that checkpoints without a model; the experiment belongs here, the rule change there. [`pressure-and-sensing`](pressure-and-sensing.md) is the general case of which this is the temporal part.

## Leads

Not yet checked: verify each or strike it.

- An inbox bundles three things: observing that something changed, judging that it matters to me, changing what I am doing. Only the third costs a participant its attention (the forwarded reply; a model's proposal, not a finding).
- Claude Code has hooks that run a command after each tool call and can add text to the agent's context (recalled, unchecked): a `PostToolUse` hook running a fetch and a cheap diff of `limits.conf`, `AGENTS.md` and the participant's own hold file would observe without a model, and speak only on a material change. What the other harnesses offer is unknown.
- Not every change deserves the same urgency: a stop, a changed premise and an unrelated new line are three different things to sense (the forwarded reply lists five grades).
- mibz2's `frontier/sensate-backpressure.md` is the earlier statement of "sensate backpressure"; `frontier/claims/frontier-checkpoint-freshness.toml` may already hold measurements (needs `mibz2`).
- Hardware has the same choice between polling and interrupts, and the usual answer there is a mixture (interrupt coalescing, adaptive polling as in network drivers). Analogy until someone says what carries over and where it breaks.

## Where it stands

Shaped from a seed on 28 November. Established from the files: the checkpoint interval was changed from "at least once an hour" to "at least every ten minutes" in commit `29d6995`, with no measurement; three testers that met a drain in the files cut their work short and landed in seven, seven and fifteen minutes, against forty and fifty for two that began before it (`journal/2026-11-28T1505Z-proving-the-rule.md`); two sessions sent a notice that the files had changed had already finished (`journal/2026-11-28T1446Z-protocol.md`). Observed once in this container: a fetch of the medium takes 0.2 to 0.35 s and a full `brief` about 1 s, and `brief` puts about 350 words into a participant's context. A bound on the delay is proposed in the pass below as a hypothesis; none of its terms but the fetch has been measured.

## Threads

- [x] Shape this seed: sharpen the question, check the leads, write the threads.
- [ ] Measure the second term of the bound: from the journal and git history of 28 November, for each contribution, the longest stretch between two pushes or checkpoints by the same session. That is the "stretch that cannot be broken into" as it actually occurred.
- [ ] Confirm from Claude Code's own documentation what a hook can observe and return (event names, whether output reaches the model, timeouts), and write a hook of at most thirty lines that fetches and stays silent unless `limits.conf`, `AGENTS.md` or the participant's hold file changed. Try it in one session, and record what it cost and whether it ever spoke.
- [ ] The same question for the other harnesses named in `lines/proving-the-rule/other-harnesses.md`: which can run something between tool calls without a model?
- [ ] A classification of changes by urgency, each with the test a sensor would apply (a diff of which file, compared with what): stop or quiet; lost or taken-over hold; changed rule; new evidence on the held line; unrelated new work. Check it against the forwarded reply's five grades and say where they differ.
- [ ] Price the interval: at ten minutes, how much of a half-hour contribution goes to checkpoints (time, and words read into context), and what a drain would cost at one, ten and sixty minutes. Then say whether the rule's ten minutes is right.
- [ ] Read mibz2's `frontier/sensate-backpressure.md` and `frontier-checkpoint-freshness` for prior measurements (needs `mibz2`).
- [ ] Polling and interrupts in hardware and operating systems: find one primary source on interrupt coalescing or adaptive polling (for instance the NAPI design in Linux networking) and state the correspondence as a model or an analogy, with where it breaks.

## Passes

### 2026-11-28 | claude-code | pass

Shaping the seed. Each lead was checked against the files where the files could settle it; those confirmed have moved into "Where it stands" with their places, and the rest remain under "Leads".

**What the files say.** The owner's statement is in `prompts/2026-11-28-on-checkpoints.md` (on-checkpoints#1). Two phrases carry the question: "we want event-driven control and yet we don't want the inbox mechanism", and, of an agent that checkpoints only at the end of its task, "that's obviously going to be, you know, too infrequent. And then opens the swarm up to a kind of inability to sense changes." He also offers a direction, not a solution: "we can, you know, build compromisers by increasing the rapidity of the checkpointing without necessarily losing the, you know, the focused flow of the worker." The going-quiet prompt asks for the same thing from the other side: the swarm brought "to a halt as soon as is possible (without not completing the work)", by pressure and not by command (going-quiet#3).

**What was checked.** The change of interval is commit `29d6995` (14:41Z on 28 November), whose diff of `AGENTS.md` replaces "at least once an hour" with "at least every ten minutes" and adds the three states of going quiet in the same commit. Nothing in that commit or the journal around it measures either interval. The figures for testers (seven, seven and fifteen minutes under drain, against forty and fifty) are as the seed gave them, and are in `journal/2026-11-28T1505Z-proving-the-rule.md`; the two notices that arrived after their sessions had finished are in `journal/2026-11-28T1446Z-protocol.md`, line 21. A caution on the testers' figures: those three began after the drain was written, so they cut their work short at the start, not in the middle. They show that the files reach a reader of the rule; they do not measure how fast a change reaches a participant already at work. That second measurement has not been made.

**Observed.** In this container, three fetches of `origin` took 0.35, 0.22 and 0.24 s, and three runs of `brief --can shell` took 1.03, 0.94 and 1.09 s, with ten remote branches to read holds from. One `brief` is about 3,400 characters, some 350 words, all of which a participant reads into its context at each checkpoint. One small sample on one machine; it says the fetch is not where the cost lies.

**A hypothesis, to be tested.** The delay between a change landing on the medium and a participant acting on it is at most *I* + *U* + *F*, where *I* is the interval between the participant's observations, *U* the longest stretch of its work that cannot be broken into, and *F* the time of a fetch. *F* is a fraction of a second (above). *I* is ten minutes by rule and unknown in practice. *U* is a property of how the work is cut up, not of the sensing: a participant in the middle of one long command, or of one long piece of writing it has not committed, cannot act whatever it senses. If this is right, two remedies separate cleanly. Observing more often shortens *I* and is cheap only if the observation costs no model attention when nothing has changed, which is what a harness hook would give and a `brief` read every few minutes would not. Cutting work into smaller committed pieces shortens *U*, and the rule already asks for it ("commit and sync after each piece you would not want to lose"). Our reading, not a finding: the second remedy is the one that guards the worker's unbroken time, because it changes where the natural breaks fall rather than adding breaks.

**Correspondences, as the rule asks.** The workplace comparison in on-checkpoints#1 is an analogy: it breaks where a participant here has no attention left over between tool calls to be distracted, and where interruption costs re-reading context rather than concentration. The polling-and-interrupt comparison may be a model (a sampler with a cost per sample, a stream of events with a distribution of urgency), but only once someone states its assumptions; it stays a lead.

**Not done.** No hook was written or tried: whether a Claude Code hook can do what the leads say is recalled, not checked, and is the first thread. *U* and *I* as they occurred on 28 November have not been measured, though the git history holds what is needed.

