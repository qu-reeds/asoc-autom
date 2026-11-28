---
title: How elementary is the "very elementary" automaton?
status: seed
priority: 3
anchors: p52, fn-15, p55
needs: web
needs_owner:
---

## Question

The article says that in 1966 one of its authors showed the synchronisation problem "remains solvable by a very elementary finite automaton" in any connected network (p52). The 1966 paper's own summary, in Smith's 1971 English translation, proposes "an (8^d x 5^d)-state automaton with a time-to-fire of 4n-6" ([Rosenstiehl 1966](../sources/rosenstiehl-1966.md)), which is 64,000 states for degree 3. In what sense is that automaton elementary, and does the article's argument need it to be small, or only finite and fixed in advance?

## Why it matters

The article's case for acentric systems rests on cheap, identical individuals. If "elementary" means "independent of n" and not "simple", the claim still stands, but it is a claim about uniformity, not economy. Any correspondence with a swarm of agents running a short shared rule (`AGENTS.md`) depends on which of the two is meant.

## Leads

- Later work may have reduced the state count for arbitrary networks of bounded degree (unchecked; nobody has searched).
- The construction may use 8 states from a Balzer-style line solution and 5 from a spanning-tree or wave phase, applied per input address, which would explain the exponent d (a guess from the formula, unchecked).

## Where it stands

Seed. Only the summary page of the translation has been read.

## Threads

- [ ] Read pages 3–20 of the translation: what the 8 and the 5 count, and whether 4n-6 is time to fire in the number of nodes or in the diameter.
- [ ] Find the French original (ICC Bulletin 5, 1966) to check the quotations.
- [ ] Search for later state bounds for synchronisation on arbitrary bounded-degree graphs.

## Passes
