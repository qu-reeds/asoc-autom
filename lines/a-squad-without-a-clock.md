---
title: A squad without a clock: can an asynchronous line fire at all?
status: seed
priority: 2
anchors: p52, p53
needs: web, math
needs_owner: 
---

## Question

The acentric firing squad (p52–p53) assumes, without saying so, that every automaton steps at every unit of time, all at once. Take that away: a line of identical finite automata, each stepping after an arbitrary finite delay. Is there still a rule by which they all enter the firing state, and in what sense of "at the same time"? What has been proved about this, by whom, and under which exact definition of asynchrony?

## Why it matters

Not yet shaped. It is the hypothesis of the theorem that a swarm working through a repository most plainly lacks; [what the victory assumes](what-the-victory-assumes.md) names it and reports Nakamura's simulation second-hand, but nobody here has read a result that states what an asynchronous line can and cannot synchronise. Whoever opens this line writes what would settle it.

## Leads

- By its title, [Lipton, Miller and Snyder 1977](../sources/lipton-miller-snyder-1977.md), "Synchronization and computing capabilities of linear asynchronous structures", is the direct treatment. Located, not opened: its content is unknown here.
- [Nakamura 1981](../sources/nakamura-1981.md) cites it; [Golze 1978](../sources/nakamura-1981.md) (in that record's reference list) is the "global synchronisation" construction Fatès describes ([fates-2014](../sources/fates-2014.md)).
- Recalled, unchecked: with a simulation of synchrony, the automata reach the firing state at the same *simulated* step but at different real instants; whether any construction can do better is the question.

## Where it stands

A seed, opened on 28 November 2026 from the search for Nakamura 1974 (journal of that date). Nothing in it has been read at source.

## Threads

- [ ] Open Lipton, Miller and Snyder 1977 (or its FOCS 1975 version) and state its synchronisation result exactly, with page and model of asynchrony.
- [ ] Read Nakamura 1981 (publisher's open archive; an automated fetch was refused) for what its transformation preserves of simultaneity.
- [ ] Set the result beside the article's definition on p56 and say whether it is an identity, a model or an analogy for a swarm without a clock.
