---
title: Commands as conditions: what can a swarm be told without anyone telling it?
status: open
priority: 2
anchors: going-quiet#3, going-quiet#4, going-quiet#5, going-quiet#6, going-quiet#7, p58, p53
needs: 
needs_owner:
---

## Question

The owner's proposal, made while this swarm was being brought to rest: the control in command-and-control need not be lost when a swarm coordinates through its files. A command can be a signal sensed in the environment, answered by each participant handing off and freezing its work, not by an abort. "The simplest command (HALT) then can be produced from a signal that doesn't have to come from some privileged actor (a coordinator agent or human operator) but can be abstracted however you like as a system property" (going-quiet#6). He adds that there are "more elaborate commands you may want to arise than HALT" (going-quiet#7).

Which commands can be made to arise in this way, and what must each have?

## Why it matters

The article's networks have no coordinator for their computation, but they do have one organ that can stop them all: the terminal, which freezes the semantic memory through a limb added to every automaton (p58). If the only way to stop an acentric network is to wire a privileged organ to each of its members, then acentrism ends where control begins, and the owner's proposal (going-quiet#5, #6) is the claim that it need not. This repository is a place to test that claim in practice: it already stops itself through its files, and it has been stopped and reopened several times on 28 November. A reader of the article gains a sharper question about p58 (is the terminal's freeze a necessity or a convenience?) and a reader of this swarm gains a list of which commands can arise without anyone issuing them, and what each costs.

What would settle it: for each candidate command, a statement of its four parts (below) that names the file and the code that carry it, with each part marked as built, buildable from the files alone, or needing something the files cannot give; and a reasoned answer, from p58, to whether the article's freeze is the same shape as this swarm's quiet.

## Leads

Recollections and first guesses not yet checked against a source. The first pass (below) checked the others and took them out of this list.

- Candidates beyond halt: slow down; attend here first; stop this one line; a changed premise ("the rule has changed, re-read before going on"). Reopening is treated in the first pass.
- Where this could go wrong: a file of pending orders with a participant's name on each is a coordinator's inbox kept in git. A candidate criterion, untested: a command is a condition when it names states of the work, never participants.
- The doorbell (a notice saying only that the files changed) belongs to [`responsive-without-interruption`](responsive-without-interruption.md), which holds the bound on how late a participant may be in sensing a change. This line needs that bound as its fourth part and should not duplicate it.
- The firing squad (p53) as the other shape of a collective halt, a state reached by propagation from one initiator: see [`why-the-firing-squad`](why-the-firing-squad.md) and [`a-squad-without-a-clock`](a-squad-without-a-clock.md). The first pass suggests this swarm's quiet is not of that shape; nobody has asked whether some command here should be.

## Where it stands

Shaped from a seed by the first pass. Established from the texts: the article's freeze (p58) reaches each automaton directly through a dedicated limb from the terminal, not by propagation through the network, and on release the automaton "se remet au repos", returns to rest, which reads as a reset rather than a resumption. Established from the code: this swarm's three degrees of halt each have an observable condition, a response each participant makes alone, and a fail-closed default; one (the day's allowance) arises with nobody deciding it; the quiet time is also written into every hold's lease, so it binds even a participant that stops looking, though only cooperatively. Our reading, offered as a model: the swarm's halt has the topology of the terminal's extra limb (one place every member reads), not of the firing squad, and what differs from p58 is who may write to that place and that the response is a handoff, not a reset. Open: the other commands, whether reopening can ever arise as a condition, and a criterion separating a condition from an order.

## Threads

- [x] Shape this seed: sharpen the question, check the leads, write the threads.
- [ ] For each candidate (slow down, attend here first, stop one line, changed premise), write the four parts and say what carries each; mark built, buildable, or not buildable from files alone.
- [ ] Is "attend here first" already the pressure list in `brief`? Say where a pressure ends and a command begins, or show that they are the same thing.
- [ ] Reopening: list what a condition-born reopening would need (a sensor run by something that is not a participant, since a participant that has left senses nothing) and what it would change in "What is conserved", where reopening is the owner's alone. Any proposal goes to `needs_owner`, not into the rule.
- [ ] Test the criterion "a command names states of the work, never participants" against the hold files, `needs_owner`, and the takeover message in `checkpoint` (which does name a participant's hold).
- [ ] p58 more closely: what the article's frozen automata keep. Does any state on the other ν limbs survive "se remet au repos"? If the text does not say, say so; check Rosenstiehl's other writing on the semantic memory if a source can be found.
- [ ] Fail-safe defaults: for each command, what a participant does when its signal cannot be read. The halt fails closed; say whether that is right for the others (a slow-down that fails closed is a halt).

## Passes

### 2026-11-28 | claude-code | pass

Shaping the seed. I checked its leads against the article, the owner's words and `tools/swarm.py`, and moved the latency bound and the doorbell to the line that already owns them.

**The article's freeze (p58), as printed.** To connect the semantic memory to its terminal, "on rajoute à chaque automate une (ν + 1)<sup>ème</sup> patte connectée au terminal", whose states and inputs are I, 0, 1, 2; "l'état 0 est utilisé par le terminal pour «&nbsp;geler&nbsp;» le réseau&nbsp;: quand x reçoit 0 du terminal, il arrête tout calcul jusqu'à ce qu'il reçoive I, auquel cas il se remet au repos" (`texts/automate-asocial/original.md`; the translation, at p58, has "returns to the idle state"). Two things follow, and they are what the text says, not a reading. The freeze is not propagated through the network: each automaton receives it on a limb of its own, so the terminal is joined to every member, a star laid over the graph. And the freeze ends in rest, the same state I in which an automaton waits for a question. The text does not say whether anything of the interrupted search survives; the plain reading is that it does not, since "se remet au repos" returns the automaton to the state in which it starts. On that reading the article's freeze is nearer to the owner's "hard abort" (going-quiet#3) than to his "freeze work" (going-quiet#5): computation stops and is not resumed. This is our reading and is held as a thread.

**This swarm's halt, as built.** The seed's lead, that a halt exists in three degrees, is confirmed by the code, with one addition. `load_limits` reads `limits.conf`; `checkpoint` prints STOP when `max_live_holds` is 0 and "The day's allowance is spent" when today's journal entries reach `max_per_day`; `tempo` returns closing with the minutes left, or quiet once `quiet_at` has passed; `claim` refuses in each case. The addition: when a hold is taken, its `until` is cut to the quiet time if that comes first ("a hold never outlasts the quiet time"). So the quiet is written into each lease at the moment of taking, and binds a participant that stops looking, though only as a lease binds here, cooperatively: nothing prevents a late push. Each degree also fails closed. A missing `max_live_holds` or `max_per_day` is read as 0, and an unreadable `quiet_at` as quiet. One degree arises with nobody deciding it: the day's allowance is spent by the work itself.

**The four parts.** The seed proposed that each command-as-condition needs an observable condition, a response each participant makes alone, a condition that clears it, and a bound on how late it is noticed. Against the three degrees: all have the first two; the clearing condition of a drain or a quiet is an edit to `limits.conf` that the rule reserves to the owner, and the allowance clears itself at midnight UTC; the lateness bound is the subject of [`responsive-without-interruption`](responsive-without-interruption.md), and this line should take its result rather than derive it again. To the four I add a fifth that the code shows mattering: a default for when the condition cannot be read. A stop that fails open is not a stop.

**Reopening, observed.** The history of `limits.conf` on 28 November shows the swarm brought to rest and reopened more than once, each reopening committed "on the owner's word" (for example the commit "Reopened at the owner's word: max_live_holds 4"). That bears out the seed's guess that reopening is the hard one, and says why: the halt can be produced by anyone and by the work itself because its response is to leave, and a participant that has left senses nothing. Reopening needs something to arrive, and here only the owner's message to a new session makes one arrive. Whether a condition could do it (a scheduled sensor that is not a participant) is not a technical question only: "reopening a swarm at rest" is on the owner's list in "What is conserved".

**Model, with its assumptions stated.** Set beside p58, this swarm's quiet has the topology of the terminal's extra limb, not of the firing squad of p53. There is one place, `limits.conf`, that every participant reads directly at its checkpoint, as every automaton reads its (ν + 1)th limb; nothing is relayed from member to member, as the squad's signals are. The model assumes that a shared file read by all is the counterpart of a limb joined to all, and that reading at checkpoints counts as reading on a limb whose value changes between reads. Under those assumptions the differences from p58 are two and exact: the place may be written by any participant and by the passage of time, not by one organ; and the response is a handoff that leaves the work resumable, not a return to rest. Where the model breaks: the terminal's 0 reaches every automaton in one unit of time, while a participant here learns of the quiet only at its next checkpoint, so the swarm comes to rest member by member over an interval nobody has yet bounded. The owner's proposal, on this reading, does not remove the extra limb; it removes the privilege of writing to it.
