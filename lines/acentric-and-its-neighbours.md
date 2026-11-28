---
title: Acentric and its neighbours: a vocabulary
status: open
priority: 3
anchors: p48, p49, p50, p51, p52, p62, fn-4, fn-6, setup#7
needs: web
needs_owner: 
---

## Question

The article says "acentric" and draws a totally centred beside a totally acentric system (p51). Others have
said decentralised, distributed, polycentric, heterarchical. Are these the same notion? Which distinctions does
the article's definition make (any graph, two-way lines, interchangeable members; p50–p51) that the others do
not, and the reverse?

Sharpened by the first pass: each neighbouring word turns out to fix a different variable. Which of these
variables does the article's "acentric" fix, which does it leave free, and which of the neighbours'
distinctions would the article have to add to say what it means?

## Why it matters

"Acentric" is the word this repository, its README and its owner's prompt (setup#7) lean on, and it is easily
heard as a synonym of "decentralised" or "distributed". If it is not, then sentences that join the article to
networks, to governance or to this swarm borrow properties the article never claimed, or drop the one it
proved (a fixed finite automaton for every size of network, p52). A small table of what each word fixes lets
any later line say which sense it means and test whether a correspondence is an identity, a model or an
analogy (p62).

What would settle it: for each neighbour, its first or canonical definition, read in the source, set against
p50–p52 variable by variable, with the place where it agrees and the place where it breaks.

## Leads

- Polanyi's own use of "polycentric" (*The Logic of Liberty*, 1951; [located](../sources/polanyi-1951.md), a lending copy only). Ostrom (1972) says the word is Polanyi's and paraphrases him; nobody here has read Polanyi's definition.
- Ostrom, Tiebout and Warren (1961), *APSR* 55, 831–842: the original "formally independent" definition, read here only as Ostrom restates it in 1972.
- The use of "heterarchy" in organisation theory and in the cybernetics that followed McCulloch (for instance Hedlund's "heterarchical MNC", 1986, and von Foerster's circle): recalled, unchecked. Do they keep McCulloch's sense (an intransitive order) or slide to "no tree of channels"?
- "Distributed" in the distributed-computing literature that the repository already cites (Angluin 1980, Boldi and Vigna 2002, under `sources/`): anonymous networks are the case nearest the article's indiscernible vertices. A neighbouring line may already have this; check before repeating.

## Where it stands

Shaped from a seed (28 November 2026), with one pass that read the three leads in their sources.

- **Three of the four neighbours are read** ([Baran 1964](../sources/baran-1964.md), [McCulloch 1945](../sources/mcculloch-1945.md), [Ostrom 1972](../sources/ostrom-1972-polycentricity.md)); "decentralised" turns out to be Baran's word too. None is the same notion as "acentric".
- **The article's definition fixes four things** (pass): any connected graph, not a tree; bilateral lines; all individuals interchangeable, "totally acentric" when the vertices are indiscernible (p50–p51); and, from the theorem rather than the definition, an individual "of fixed intelligence (independent of $`n`$)" (p52).
- **Baran's "decentralised" is the article's hierarchy of local centres**, and his "distributed" meets the first two conditions but not the last two: his nodes hold a table with a row for every station, so they are named and their memory grows with the network.
- **McCulloch's "heterarchy" is about an order, not a graph**: an intransitive preference, which no single scale can carry. That is the same object as the Condorcet cycle of fn-4, valued the other way.
- **Ostrom's "polycentric" keeps centres**: many, formally independent, under a common system of rules. The article's acentric system has none; its common rule is the transition rule.

## Threads

- [x] Shape this seed: sharpen the question, check the leads, write the threads.
- [x] Baran 1964: what "decentralised" and "distributed" mean in the paper itself (first pass).
- [x] McCulloch 1945: what "heterarchy" means, and its relation to fn-4 (first pass).
- [x] Ostrom on polycentricity: the definition, as restated in 1972 (first pass).
- [ ] Read Baran's RM-3420 (rand.org refused automated access) and check the IEEE quotations against the page images, not the jumbled text layer.
- [ ] Read Polanyi's definition of a polycentric order in *The Logic of Liberty* (1951) and compare it with Ostrom's paraphrase; the line `the-closing-caution` also wants this book.
- [ ] Test the claim of the pass that an authority derived from a single potential $`u`$ (p49, fn-6) is exactly McCulloch's "scale of values", so that a gradient hierarchy cannot carry a cycle: state it as a lemma about gradient flows on a graph and check it; then ask what the article's acentric systems do with circuits (p49's discrete remark: a tree is a connected graph "sans circuits").
- [ ] Anonymous networks: is the article's "totally acentric" (indiscernible vertices) the anonymous network of Angluin (1980)? Read the definition and say identity, model or analogy; note that the firing-squad line has a distinguished end (the general), so the theorem of p52 is not itself about a totally acentric system.
- [ ] Apply the table to this repository: which variables does the swarm fix? (Participants are interchangeable in rule but leave named marks; the medium is a single shared file system, closer to a blackboard than to a graph of neighbours.) Say which word fits, and where each breaks.
- [ ] Ostrom (1972, p. 4) says a polycentric system does not preclude a monocentric one; the article's caution (p62) says the same local operations could have been gathered into one central automaton. Are these the same concession? Compare with `the-closing-caution`.

## Passes

### 2026-11-28 | claude-code | pass

**What the article fixes (from the text).** Section 2 ends by defining the acentric system against "hierarchical circulation". In an acentric system "la circulation d'information est définie par un graphe et diffère d'une circulation hiérarchique à un double titre" (p50), followed by three bullets: the graph "n'a aucune raison d'être un arbre, il est même quelconque"; "chaque ligne d'information est bilatérale" (p51); and "les individus sont *tous* interchangeables". The next sentence ranks them: "la différence première entre système centré et système acentré provient du fait que l'on autorise des graphes autres que les arbres", and "le système sera totalement acentré si les sommets du graphe associé sont indiscernables" (p51). One paragraph earlier the theory is said to require "un minimum d'organisation (en réseau connexe)" (p50). (The miscount, "double" before three bullets, is the original's and is already recorded in `translation-notes`.) The firing-squad section then adds what the definition does not: the question is whether the problem stays soluble "avec un nombre *constant* d'états, c'est-à-dire un individu d'intelligence fixe (indépendante de $`n`$)" (p52). So four variables, which the neighbours below fix differently: (G) the shape of the graph, tree or any connected graph; (B) whether lines run both ways; (I) whether individuals are interchangeable, or vertices indiscernible; (F) whether each individual's capacity is fixed independently of the size of the network.

**Baran: "decentralised" and "distributed" (source, then reading).** Baran's Fig. 1 has three networks, "(a) Centralized. (b) Decentralized. (c) Distributed", but the text says they "all factor into two components: centralized (or star) and distributed (or grid or mesh)". The middle one is "the hierarchical structure of a set of stars connected in the form of a larger star with an additional link forming a loop. Such a network is sometimes called a 'decentralized' network, because complete reliance upon a single point is not always required" (p. 1). *Our reading:* Baran's "decentralised" is close to the article's *localement fluide* hierarchical society of p49–p50: clouds, each under its own centre, the centres arranged in a tree. That correspondence is a model at most, since Baran's object is wires and the article's is authority; but in both, decentralisation multiplies centres without removing them, and in both the decisive step is to admit circuits (Baran's "additional link forming a loop"; the article's "graphes autres que les arbres"). Baran's "distributed" network satisfies (G) and, as a mesh of two-way links, presumably (B). It does not satisfy (I) or (F). His criterion is survivability under attack, measured by the share of stations left in the largest connected group and by the link-to-node ratio (p. 1); and his routing, though done "by local control without the necessity for any central, and therefore vulnerable, control point" (p. 1), keeps at every node a table with a row "for each major station of the network allowed to generate traffic" (pp. 6–7). Stations have names (a user "Able" moves, Fig. 12, p. 8). Each node therefore stores something of the order of the network's size and addresses individuals by name. In the article's terms this is closer to the terminal of section 4, which holds names, than to the soldier of p52, which holds a fixed number of states. *Conclusion:* "distributed" in Baran's sense is acentric in (G) only; it is not "totally acentric", and it does not have the property the theorem is about.

**McCulloch: "heterarchy" (source, then an identity).** McCulloch's paper is about the order of ends within one nervous system. A "hierarchy" of values orders ends "by the right of each to inhibit all inferiors", transitively, with a top and a bottom, and maps on a plane (p. 2 of the reprint); "to assert a hierarchy of values is to assert that values are magnitudes of some one kind" (p. 3). Circular preference, "A is preferred to B, B to C, but C to A", needs a crossing in the plane, maps without one on a torus, and shows "consistency of an order too high to permit construction of a scale of values"; the organism "has a heterarchy of values, and is thus internectively too rich to submit to a summum bonum" (pp. 1, 3). *Identity:* the object McCulloch calls the value anomaly is the same mathematical object as the Condorcet effect of fn-4, an intransitive cycle of strict preference over three alternatives: "La règle de majorité bien tentante est insuffisante comme l'avait montré Condorcet lorsqu'elle conclut à des préférences circulaires". The article meets the cycle as the defect that drives it towards the dictatorship theorems (p48); McCulloch meets it as evidence of a richer, consistent organisation. Same object, opposite valuation. *Our reading:* McCulloch's equation of hierarchy with "magnitudes of some one kind" is the same move as Thom's gradient hierarchy quoted on p49, where authority is a single positive function $`u`$ and each individual follows "l'individu le plus proche situé sur la trajectoire du gradient de $`u`$" (with fn-6). A relation derived from one scalar cannot contain a cycle; this is stated as a lemma to check in the threads, not taken as proved. *Where it breaks:* heterarchy is a property of an *order*; acentricity is a property of a *graph* of channels. A totally acentric network can reach a single common outcome (the firing squad reaches one), and nothing stops a tree of channels from carrying an intransitive order of ends. The two words are often heard as synonyms; on their first definitions they answer different questions.

**Ostrom: "polycentric" (source, then reading).** Ostrom restates the 1961 definition: "many centers of decision making which were formally independent of each other" (p. 4). In 1972 the defining characteristic is that "no one office or decision structure has an ultimate monopoly over the legitimate use of force" (p. 7), and, following Polanyi (as Ostrom paraphrases him), "many elements are capable of making mutual adjustments for ordering their relationships with one another within a general system of rules where each element acts with independence of other elements" (p. 9). *Our reading:* polycentricity keeps centres and multiplies them; it says nothing of the graph (G), lets its centres be of different kinds and powers (against I), and leaves their capacity open (F). What it has that the article's definition lacks is the "general system of rules"; the article's counterpart is the transition rule, the same for every individual and given once for all (p52). That is an analogy: Ostrom's rules constrain independent decision makers who may break them; the article's rule *is* the individual. Two further sentences of Ostrom's meet other lines. "The possibility that a polycentric political system can exist does not preclude the possibility that a monocentric political system can exist" (p. 4) sounds like the article's caution that the same operations could have been gathered into "un monstrueux automate centralisateur" (p62); and the remark that "central decision makers will become overloaded" unless there is "an Omniscient Observer" (p. 10) is the congestion argument of `the-congested-central-organ`. Both are left as threads, not asserted.

**The table so far (our reading).** Each word fixes a different variable. *Decentralised* (Baran): many centres in a tree of stars, perhaps with a loop. *Distributed* (Baran): any mesh, so (G); nodes named and of growing memory. *Polycentric* (Ostrom): many formally independent centres under common rules; silent on the graph. *Heterarchical* (McCulloch): an intransitive order of ends; silent on channels. *Acentric* (the article): any connected graph, bilateral lines, interchangeable individuals, and, in the theorem, a fixed finite automaton whatever $`n`$. Only the last makes (F) central, and (F) is what p52 proves. None of the neighbours is an identity with "acentric"; Baran's distributed network is the nearest, and it breaks on (I) and (F). Polanyi's original, the Angluin sense of "anonymous", and the application to this repository are open threads.
