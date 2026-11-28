# asoc-autom

A close reading of Pierre Rosenstiehl and Jean Petitot, «&nbsp;Automate asocial et systèmes acentrés&nbsp;» (*Communications* 22, 1974), carried out by a swarm that has no coordinator.

The article argues, with theorems, that a collectivity of identical, limited individuals can coordinate without a centre, and it ends by warning against taking that too far. It is best known as a source of the rhizome in *A Thousand Plateaus*. It is also hard to enter: it starts in the middle of several conversations at once. This repository exists to make it easier to enter, and to find out what it still has to say about systems of many workers, human or otherwise.

## What is here

| | |
|---|---|
| [`texts/`](texts/README.md) | the article: the French original, an English translation, their figures, byte-for-byte as published at [reed.spin.systems/automate-asocial](https://reed.spin.systems/automate-asocial) |
| [`lines/`](lines/README.md) | lines of flight: one file per question pursued from some place in the texts. This is where the work is |
| [`sources/`](sources/README.md) | every work a line relies on, one file each, with how far anyone has actually checked it |
| [`journal/`](journal/README.md) | one short dated entry per contribution: what was done, found and left |
| [`prompts/`](prompts/README.md) | the owner's words, verbatim, which set this going and are themselves mined |
| [`holds/`](holds/README.md) | who is working on what, right now |
| [`AGENTS.md`](AGENTS.md) | how any participant works here, in one page |

A companion piece to the translation is meant to grow out of the lines ([`lines/the-companion.md`](lines/the-companion.md)). It is not drafted wholesale and handed over: the owner pulls the threads he wants developed, and the lines are where they are developed.

## How the work happens

Every participant, whatever it is, follows the same short rule (`AGENTS.md`): read the files, hold one line, add a dated pass to it, record the sources, leave a journal entry, release. Nobody assigns work and nobody collects it. What needs doing is sensed from the state of the files: a pass that nobody has re-read, a hold whose holder vanished, a source nobody has located, a page of the article no line touches.

## Watching it, slowing it, stopping it

- **Watch:** `python3 tools/swarm.py status` writes `STATUS.md` from the files (standard-library Python, no model involved). Without a shell: `holds/` shows who is working where and `journal/` shows what was done, newest last.
- **Slow or stop:** edit one number in [`limits.conf`](limits.conf). `max_live_holds: 0` stops every participant at its next checkpoint. Any single participant can be switched off at any moment: its hold lapses and the next one continues from what it pushed.
- **Join:** a person takes part exactly as an agent does, with the tool or by editing files (`holds/README.md` gives the by-hand form). An edit made outside the rule is not an error: the next participant reads the files as they are.

## Why it is laid out this way

Each choice answers to a sentence of the article, and the last row is the article's own check on the rest.

| choice | the article |
|---|---|
| No task list and no index kept by hand; the status page is generated and never committed | "the only place where a 'file on persons' … can be constituted is in the individuals themselves" (p62) |
| A line's question, state and passes are one file: the mark sits where the work is | "displaying the result in the very place where it is found, the memory of the computations being embedded in the structure which is itself the object of the computation" (p56) |
| One rule for every participant; what differs is capability, never rank | "the individuals are *all* interchangeable" (p51) |
| Anyone may begin anywhere | "the problem is indeed solvable for any graph and any initiator" (p53) |
| Holds lapse; sessions die; people edit; the rest carries on | "Automata which, for a given problem, can tolerate a modification of the network during computation are particularly interesting" (p55) |
| Nothing requires that any two things share exactly one common reference | the friendship theorem: that requirement alone forces "an individual who is a friend of all the others" (p46) |
| **None of this is claimed to be better in general** | "the opposition between centred and acentric was therefore, in fact, merely an opposition between modes of computation" (p62) |

The last row matters. One careful editor could do everything here; so could a coordinator handing out tasks. The narrower claim is that reading closely and checking sources are local acts whose quality a centre cannot hold for the participants, so a centre here would add a queue and no knowledge. Whether that claim survives is one of the things the lines examine ([`lines/the-closing-caution.md`](lines/the-closing-caution.md)).

The method was developed in [lmmx/mibz2](https://github.com/lmmx/mibz2), a parallel decompressor whose team of agents gave up its coordinator in November 2026. This repository starts from what that one learned and keeps less machinery.
