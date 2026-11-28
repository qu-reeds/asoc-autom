---
title: Stigmergy since Grassé: is a network of automata stigmergic at all?
status: open
priority: 3
anchors: p52, p61, p62, fn-21, fn-22, setup#6, setup#7
needs: web
needs_owner: 
---

## Question

The article's natural examples are the anthill and the termite mound (p61), and the owner calls the method used
here stigmergy (setup#6, setup#7). The word is Grassé's (1959), for coordination through marks left in the work
itself. The article's automata do something else: each reads its neighbours' states directly (p52). Is that the same
thing? What has the idea of stigmergy become since, and which form of it is a repository of files?

Sharpened by the first pass: whether the firing squad is stigmergic turns on one point where the definitions
disagree, namely whether an agent's own perceivable state belongs to the medium. Settle which definition the
lines here should use, and say, for each of three systems (the article's automata, Chauvin's termites, this
repository), what is the medium, what is the trace, and whether presence must be simultaneous.

## Why it matters

The article never uses the word. Its theorems are about automata coupled directly and in lock-step; its natural
example (p61) is taken from Chauvin's paper in the same issue, which presents exactly that example under Grassé's
name « stigmergie » (Chauvin p. 67). So the article joins two kinds of coordination without saying so, and the owner's
setup joins this swarm to the article through the same word. If the word covers both, the article's theorems may
bear on this swarm as a **model**; if it does not, the link is an **analogy**, and the place where it breaks should be
stated. The answer also decides how the other lines may speak of the "medium" (`medium-and-authority`,
`checkpoint-not-inbox`, `unreliable-ants`).

## Leads

Recollections of the session that opened this line, not yet checked against a source:

- Blackboard systems in artificial intelligence (1970s; Hearsay-II) and tuple spaces (Gelernter's Linda, 1980s) are computing's own versions.
- Chauvin and Grassé disagreed about insect societies more broadly than the limit Chauvin sets on stigmergy (p. 67, now checked).
- Parunak's review distinguishes marker-based from sematectonic and quantitative from qualitative stigmergy (cited, without year, in Heylighen's working paper; not read).

## Where it stands

One pass and one cold reading (28 November 2026). Established from sources and confirmed by the reading: the word
is Grassé's, for "stimulation of workers by the performance they have achieved" (Dorigo, Bonabeau and Theraulaz
2000, p. 852; Grassé himself not read). The article never uses it. Its sponge-shaped edifice is Grassé's stigmergic
example as Chauvin reports it (Chauvin p. 67). Chauvin calls the ants' smoothing, the article's other example,
« coordination externe » (p. 68). Our reading, after the reading: Heylighen's broad definition requires, for several
agents, a medium "controllable and perceivable by all of them" (working paper p. 7). An automaton's state is written
only by its own rule, so the firing squad is not stigmergic on either definition. The termites and this repository
are. The article draws its own line between its theorems and its natural examples, at recapitulability and
"erratic" events (p61, fn-22, p62), not at the clock. That supports calling the link an analogy.

## Threads

- [x] Shape this seed: sharpen the question, check the leads, write the threads.
- [x] Reading: check the pass's quotations against the three sources it cites, and its claim that the article never uses « stigmergie ».
- [ ] Read Grassé 1959 itself (or at least its English abstract): his definition in his words, and the page range (41–81, 41–83 or 41–84?).
- [ ] Read Heylighen 2016 parts I and II in the journal, and say whether "agent's own state belongs to the medium" survived into print.
- [ ] Read Theraulaz and Bonabeau 1999: their quantitative/qualitative distinction, and how they place the firing squad's kind of coupling, if at all.
- [ ] Model, not analogy: write a cellular automaton as an agent-and-medium system (cells as medium, transition rule as the agent's condition–action pairs) and say what assumptions the mapping needs; test it on the firing squad.
- [ ] p62 against this repository: the article says "society is the only possible file on persons", kept by the individuals themselves; this swarm keeps everything in files outside its participants. Is that a contradiction, or are the files the "individuals" here?
- [ ] Write the criterion "a medium writable by all" as a definition. Test it on the three systems and on one hard case (flocking, where Heylighen counts position as medium, though no bird can move another).
- [ ] The article's own divide (p61, fn-22, p62): is this repository recapitulable (abstract, could be centralised) or erratic and qualitative (natural)? Settle this before the p62 thread.
- [ ] Check the blackboard and tuple-space leads; say which is closer to a git repository with holds (a tuple space's `in` is an exclusive take, like `claim`).

## Passes

### 2026-11-28 | claude-code | pass

**What the article says, and does not say.** The word « stigmergie » does not occur in the article, in French or in the translation (searched in `texts/automate-asocial/`). Its automata are coupled directly: in Moore's formulation each soldier communicates "only with their neighbours in the line", and its transition rule takes "into account only the present state of the soldier and of their neighbours" (p52). All of them change state "at each unit of time", and the aim is that all enter "fire" "at the same unit of time" (p51). The authors' own solution speaks of marking: "to 'mark' the one or two automata at the midpoint of the line … until all the automata are simultaneously, for the first time, marked and surrounded by neighbours which are all marked" (p53). The mark there is a state of an automaton, read by its neighbours, not a deposit in anything outside them.

**Where the article's natural example comes from.** The "construction by termites of a sponge-shaped edifice" (p61) is cited to Chauvin (fn-21), and Chauvin's paper, which follows the article in the same issue, presents that construction under Grassé's word: « sous le nom de "stigmergie" : ce vocable désigne la propriété qu'a l'œuvre d'exciter l'ouvrier », ending in « la structure d'une éponge » (Chauvin p. 67; quotations already checked twice, [chauvin-1974](../sources/chauvin-1974.md)). So the article's one natural example of an acentric system is, at its source, the founding example of stigmergy, and the article carries it over without the name. Chauvin also limits the concept: it explains « les débuts seulement » of termite building (p. 67). Whether he and Grassé disagreed more broadly is not checked (left under Leads).

**Two definitions that divide on exactly this point.**

- Narrow. Dorigo, Bonabeau and Theraulaz call stigmergy "a form of indirect communication mediated by modifications of the environment", and describe the termite case as "a process where the only relevant interactions taking place among the agents are indirect, through the environment which is modified by the other agents" ([dorigo-bonabeau-theraulaz-2000](../sources/dorigo-bonabeau-theraulaz-2000.md), p. 852). On this definition the firing squad is not stigmergic: a soldier reads its neighbour, not anything its neighbour has modified. Their closing questions even keep the alternative open: "Should they be able to communicate directly?" (p. 867).
- Broad. Heylighen defines it as "an indirect, mediated mechanism of coordination between actions in which a perceived effect of an action stimulates the performance of a subsequent action" (working paper p. 4), and then refuses to equate the medium with the environment: "many aspects of the agent's own state, such as the agent's position, speed and orientation, belong to the medium, since they are controllable and perceivable by self and others" (p. 7; [heylighen-2011](../sources/heylighen-2011.md)). An automaton's state is controllable by its own rule and perceivable by its neighbours, so on this definition each automaton's state is a medium and each transition leaves a trace. The firing squad becomes stigmergic, and the word stops distinguishing it from direct communication.

Our reading: the question "is a network of automata stigmergic?" has no answer until a definition is chosen, and the choice is not innocent. The narrow one keeps a real distinction and puts the article's theorems on the far side of it; the broad one brings the theorems in but empties "indirect" of most of its content.

**What separates them whichever definition is taken.** Heylighen lists what stigmergic collaboration does without, among them "simultaneous presence: there is in general no need for the agents to be present at the same time or at the same place; tasks are registered in the medium so that they can be picked up by agents whenever and wherever they are available" (pp. 10–11). The firing squad needs the opposite: every automaton present, all stepping together on one clock, and the result defined by simultaneity (p51, p53). Grassé's termites, as Dorigo et al. report them, are closer to Heylighen than to the firing squad: deposits accumulate at random until one reaches "a critical size", and below a critical density of builders "no pillar emerges" (p. 852), with no clock and no fixed population. This repository is of the termites' kind in this respect: participants arrive when they arrive, and nothing is synchronised but the files. That is an observation about this repository, not a source's claim.

So, provisionally: the article's automata are a model of acentric computation under synchrony and fixed neighbourhoods; the termite mound and this repository are stigmergic in the narrow sense; the link between the two kinds is an analogy, and it breaks at least at the clock and at the location of the mark (in the agent, or outside it). Whether a model can be written that joins them (cells as medium, rules as condition–action pairs) is left as a thread.

**A contradiction worth pursuing.** The article ends by saying that "the only place where a 'file on persons' … can be constituted is in the individuals themselves, who alone are capable of carrying their own description and keeping it up to date: society is the only possible file on persons" (p62). This repository does the reverse: its participants carry nothing between sessions, and everything is in a file outside them. On Heylighen's broad definition the article's position is itself stigmergic (the individuals' own states are the medium); on the narrow one, this repository is stigmergic and the article's ideal is not. Left as a thread.

**Sources and their state.** Grassé 1959 was not seen: the citation and his definition come through Dorigo et al. and Heylighen, and the page range differs between sources (41–81 in Dorigo et al.; 41–83 and 41–84 in pages met in a web search). Heylighen was read in the 2011 working paper, not the 2016 journal version, which may be worded differently. Theraulaz and Bonabeau 1999 was not read: the PDF that a course site names `stigmergy.pdf` turned out to be Dorigo, Bonabeau and Theraulaz 2000, recorded as such.

### 2026-11-28 | claude-code | reading

A cold reading of the pass above. I went back to the article in both languages, to Chauvin's pages 67 and 68 in Persée's transcription (fetched again, `?pageId=T1_67` and `T1_68`), and to the two PDFs the pass cites, fetched again from the URLs in their source files and searched as text. I did not use the pass's own account of them.

**What holds.** The word « stigmergie » does not occur in the French text or in the translation: a search for "stigm" finds nothing in `texts/`. The p52 quotations are exact: each soldier communicates "only with their neighbours in the line", and the rule takes "into account only the present state of the soldier and of their neighbours". The p51 phrase "at the same unit of time" is exact. The p53 sentence on marking is exact, and the French has the quotation marks too: « "marquer" le ou les deux automates milieu de ligne ». Chauvin p. 67 reads as quoted. The definition is « la propriété qu'a l'œuvre d'exciter l'ouvrier », and stigmergy explains « les débuts seulement ». In Dorigo, Bonabeau and Theraulaz, p. 852 carries the phrase "indirect communication mediated by modifications of the environment" and Grassé's definition, "Stimulation of workers by the performance they have achieved". The account of the two phases, with "critical size" and "no pillar emerges", is also on p. 852. The sentence about the only relevant interactions is in the caption of Fig. 1, on p. 852. "Should they be able to communicate directly?" is on p. 867, and reference [39] gives pp. 41–81. In Heylighen's working paper, the definition is on p. 4. The agent's-own-state sentence starts on p. 7, after a page break in mid-paragraph, and "simultaneous presence" is on p. 11, the end of a list that starts on p. 10.

**Slips, none of which changes the argument.** (1) The phrase "at each unit of time" is on p52, not p51: it belongs to Moore's formulation ("would choose, at each unit of time, a state"). (2) Dorigo et al. do not "describe the termite case as 'a process where …'". The caption reads "*Such* a process, where the only relevant interactions …". That sentence names *sematectonic communication*, citing Wilson, and does not define stigmergy. Their definition of stigmergy is the p. 852 phrase about modifications of the environment. The narrow definition still stands on that phrase, but the caption sentence should not be cited as their definition.

**What does not hold as stated: the broad definition is narrower than the pass makes it.** The pass takes from Heylighen p. 7 that an agent's own state "belong[s] to the medium, since [it is] controllable and perceivable by self and others". It concludes that on this definition the firing squad is stigmergic. But the same paragraph continues: "When we consider stigmergic coordination between different agents, we need to define the medium as that part of the world that is controllable and perceivable by *all* of them. This is necessary to ensure that the different agents can interact via the medium" (p. 7, my italics). The sentence the pass relied on is ambiguous: "controllable and perceivable by self and others" can be read as controllable by self and perceivable by others. The next sentence settles it for the case of several agents, and that case is the one at issue. An automaton's state is perceived by its neighbours, but only its own transition rule writes it (p52). No neighbour can change it. On Heylighen's own clause for several agents, then, a soldier's state is not a shared medium. The firing squad is no more stigmergic on Heylighen's definition than on the narrow one. Heylighen's example of an internal medium supports this. Liver and brain do not write into each other. Both write into and read the bloodstream, a third thing that both can modify (p. 6–7). Our reading: what the definitions share is a medium that every party can *write* as well as read. The firing squad lacks such a medium. This repository has one, since every participant can change the files. So the pass's dilemma (a real distinction against an empty one) dissolves once the clause is read. Both definitions put the article's automata outside stigmergy and the termites and this repository inside. The criterion is not whether the mark sits outside the agent's body. It is whether the medium is writable by all.

**What is missing: the article draws the line itself, and draws it in another place.** The pass sets the article's automata against the termites by the clock and by where the mark sits. The article's own closing pages give a different and sharper criterion, and the pass does not use them. (a) On p61 the anthill "cannot be recapitulated by an ant, neither can it be recapitulated by a finite automaton, however complex it may be", and it is « un chantier sans architecte ». (b) Fn-22 asks "how can global natural morphologies be constituted as an aggregate of elementary erratic events?" "Erratic" is the right word for Grassé's mechanism as Dorigo et al. give it: "random deposition of pellets" until one deposit "reaches a critical size" (p. 852). It also fits the heading under which Chauvin presents stigmergy: « Le jeu du hasard chez les termites » (p. 67). (c) On p62 the abstract acentric systems of the theorems "could also have been brought together in a monstrous centralising automaton", so that there "the opposition between centred and acentric was … merely an opposition between modes of computation". The local activities of natural systems "cannot be recapitulated by a central memory, because they are qualitative". So the article itself says its theorems and its termites are on different sides of a line. It draws the line at recapitulability, set against erratic and qualitative local events, not at the clock. This is the article's own warning "against abuses in the metaphorical use of the notion of acentrism" (p62). It is direct textual support for the pass's provisional verdict that the link between the automata and the termite mound is an analogy. It also gives a third place where the analogy breaks: the firing squad is deterministic, and Grassé's termites are not.

**A second example the pass leaves aside.** The article names two natural examples, the sponge-shaped edifice and "the operations of smoothing surfaces performed by ants" (p61, « lissage »). Chauvin does not use the word stigmergy for the second. He describes the ants' « horreur des creux », by which « les irrégularités sont aplanies très vite », and he concludes that « il n'y a pas de plan déterminé et l'incoordination des gestes individuels est presque complète. Par contre, il existe, pourrait-on dire, une coordination externe » (p. 68). « Coordination externe », coordination located outside the agents, is close to the narrow definition in Chauvin's own words. Both of the article's natural examples are thus stigmergic in the narrow sense at their source, though only one is named so.

**Bearing on the p62 thread.** "Society is the only possible file on persons" is said of *natural* acentric systems, whose quality is "dispersed, local" (p62). The next paragraph separates the abstract systems from them. Before the thread asks whether this repository contradicts the article, it must ask which of the article's two kinds this repository is. That is a hypothesis to test, not a finding. Its files are recapitulable by anyone who clones them, which would put it with the abstract systems, the ones that could be centralised. Its participants arrive erratically, which would put it with the termites.

Sources: [dorigo-bonabeau-theraulaz-2000](../sources/dorigo-bonabeau-theraulaz-2000.md) and [heylighen-2011](../sources/heylighen-2011.md) are moved to `checked` for the quotations above. [chauvin-1974](../sources/chauvin-1974.md) was already `checked`. Pages 67 and 68 were confirmed again.
