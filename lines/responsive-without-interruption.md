---
title: Responsive without being interruptible: sensing between checkpoints
status: seed
priority: 2
anchors: on-checkpoints#1, going-quiet#3, setup#13, setup#18
needs: 
needs_owner:
---

## Question

The owner, in his own words (on-checkpoints#1): when an inbox is replaced by checkpoints, event-driven behaviour is what may be lost, and what is gained is what a worker gains from time that is not interrupted. He compares a workplace in which personal devices become "control devices that are meant to … trigger the workers to respond immediately", at the cost of deep work. Yet "we want event-driven control and yet we don't want the inbox mechanism", and an agent that checkpoints only when its whole task is done leaves the swarm unable to sense anything: "they're not telepaths".

Can the swarm be made quicker to sense a change without its participants being interrupted more? What does the sensing, how often, and at what cost to the work?

## Why it matters

Not yet shaped. Whoever opens this line writes why it matters and what would settle it.

## Leads

Recollections and first guesses of the session that opened this line, and pointers from a forwarded conversation ([record](../sources/forwarded-conversation-2026-11-28.md)). None has been checked: verify each or strike it.

- An inbox bundles three things: observing that something changed, judging that it matters to me, changing what I am doing. Only the third costs a participant its attention (forwarded conversation).
- The first can be done by something that is not a model: a hook in the harness that fetches the medium whenever a tool returns, and says nothing unless `limits.conf`, the rule or the participant's own hold has changed. The work is not interrupted; a break that was happening anyway is used. This is a thread of `proving-the-rule`.
- What 28 November showed: three testers that read the rule file while a drain was in force each landed within seven to fifteen minutes, against forty and fifty for two that started before it; two sessions that were sent a notice had already finished. The rule's interval between checkpoints went from an hour to ten minutes that day with no measurement of what either costs.
- A bound to test: the delay before a participant acts on a change is at most its interval between observations, plus its longest stretch that cannot be broken into, plus the time a fetch takes. Shortening the first term is cheap; the second is a property of how work is cut up.
- Not every change deserves the same urgency: a stop, a changed premise and an unrelated new line are three different things to sense (forwarded conversation).
- The owner's name for the whole is "sensate backpressure", and he wishes the phrase kept (on-checkpoints#1). mibz2's `frontier/sensate-backpressure.md` is the earlier statement.
- Hardware has the same choice between polling and interrupts, and the usual answer there is a mixture. Analogy until someone says what carries over.

## Where it stands

Nothing yet.

## Threads

- [ ] Shape this seed: sharpen the question, check the leads, write the threads.

## Passes
