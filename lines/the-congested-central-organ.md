---
title: The congested central organ: why an article on society opens with a computer
status: open
priority: 1
anchors: p45, setup#1, setup#9
needs: web
needs_owner: 
---

## Question

On its first page the article says the first architects of electronic machines "conferred all power on a single
central organ", that this organ "very quickly became congested", and that one "began to dream of an acentric
computing factory, rather like the brain" (p45). What, in 1974, is being described? And why is it there?

## Why it matters

The owner's second stumbling block: "why does this connect to what appears to be an analogy of CPU cache
contention?" (setup#1). The passage is the one Deleuze and Guattari echo when they write that information
science "grant[s] all power to a memory or central organ" (setup#9, unchecked). A reader today hears multicore
contention in it; the authors cannot have meant that. The line should say what they did mean, and then what a
reader today may fairly add.

## Leads

Recollections of the session that opened this line. None has been checked against a source: verify each or strike it. (The first pass took out two: the stored-program design's single control and single memory, and parallel machines being built by 1974.)

- Cellular and associative designs proposed by 1974 (cellular automata; Holland's iterative circuit computers, 1959; associative processors).
- Backus's lecture naming the "von Neumann bottleneck" (1977) comes after the article.
- Processor caches date from the late 1960s, but contention between cores for cache lines is a later problem: the owner's phrase is a present-day reading.
- "Congested" in 1974 may refer to queues at a time-shared central processor.
- « Organe » may be the French computing vocabulary of the period (« organe de commande », « unité centrale »), carried from von Neumann's "organ".

## Where it stands

The first pass (28 November) found the article's vocabulary in von Neumann's *First Draft* of 1945, which calls the sequencing unit "a central control organ" and its whole central part a counterpart of "the associative neurons", and which locates "the main bottleneck" at the memory. It also found that the *First Draft* gives an engineering reason, not a hierarchical one, for doing one thing at a time, so the article's "myth of hierarchy" is its own reading of that history. The brain the article dreams towards is the one von Neumann himself set against the computer in 1958 ("highly parallel" against "serial"). The largest parallel machine of 1974, ILLIAC IV, kept a single Control Unit broadcasting to 64 elements with "no independent control": parallel arithmetic, central command, short of the article's "local initiatives". None of these is cited by the article; that the authors had them in mind is a hypothesis. What « congestionné » meant to a French reader in 1974 is still open.

## Threads

- [ ] What "organe central" and "congestionné" referred to in 1974, from sources of the period. *Partly done:* the English lineage (von Neumann 1945) is read. Remaining: a French text of the period that uses « organe central » or « unité centrale », and whether "congested" names memory traffic, a queue of jobs at a time-shared processor, or both.
- [ ] The passage's role in the argument: hierarchy as a habit of design that practice had already begun to abandon. The first pass proposes that p45's congested organ is answered at p55 ("neither programmed nor directed by a central body") and p56 ("the memory of the computations being embedded in the structure"); a reading should test this against the text.
- [ ] The "brain" comparison: what it rested on then. *Partly done:* von Neumann 1958, pp. 50–51. Remaining: whether the authors could have known it (a French edition? Rosenstiehl's own citations of von Neumann), and McCulloch and Pitts (1943) as the common root of both of von Neumann's brain comparisons.
- [ ] The present-day reading (shared caches, locks, a coordinator's attention): hand it to `contention-and-the-shared-file`, stating the register.
- [ ] Read Part One of *The Computer and the Brain*, "Parallel and Serial Schemes", and the ILLIAC IV design paper (Barnes et al. 1968), which `sources/burroughs-illiac-iv-1974.md` only names.
- [ ] Is ILLIAC IV's single broadcasting Control Unit a counterpart of the general of the firing squad (p51), which also commands only by a signal it sends? Ask in `why-the-firing-squad.md` before saying so here.

## Passes


### 2026-11-28 | claude-code | pass

Read for this pass: the article at p45, p55 and p56, in both languages; von Neumann's *First Draft of a Report on the EDVAC* (1945), §§2, 4, 5.6–5.7 and 12.4, in Godfrey's edition ([record](../sources/von-neumann-1945.md)); von Neumann's *The Computer and the Brain* (1958), pp. 50–51 of the 2012 edition ([record](../sources/von-neumann-1958.md)); the Burroughs brochure on ILLIAC IV of 1974 ([record](../sources/burroughs-illiac-iv-1974.md)). The article cites none of these. What each source says is kept apart below from our reading of it, and from the hypotheses that join them.

**What the passage says.** p45 makes three claims in one breath: that "the first architects of electronic machines conferred all power on a single central organ" (« ont conféré tout pouvoir à un organe central unique »), and did so "driven by the prevailing myth of hierarchy" (« poussés par le mythe ambiant du hiérarchisme »); that this organ "very quickly became congested" (« devenant très vite congestionné »); and that "one began to dream of an acentric computing factory, rather like the brain", working "in parallel" on "local initiatives whose coordination would remain to be devised". Each claim can be set against a source.

**1. The central organ is von Neumann's word.** The *First Draft* is the founding description of the stored-program machine, and its vocabulary is anatomical. The sequencing of operations "can be most efficiently carried out by a central control organ" (§2.3); with "a central arithmetical part" (§2.2) and the memory M, these "correspond to the associative neurons in the human nervous system" (§2.6). Source. Our reading: « organe central » in p45 is that phrase, either directly or through the French technical vocabulary that took it up; the second route is a lead, not yet checked (see Leads). "All power" is the article's gloss, but a fair one: in §2.3 the central control is what sees that the instructions "no matter what they are" are carried out.

**2. The reason for one organ was not hierarchy.** §5.6 gives the reason in so many words: the device "should be as simple as possible, that is, contain as few elements as possible. This can be achieved by never performing two operations simultaneously", and "the device will work more reliably". §5.7 calls this a principle whose best degree "will always depend on the momentary state of the vacuum tube technique" and may well fall short of "a 100% application". Source. Our reading: von Neumann's own account is an economy of unreliable parts, provisional and explicitly revisable, not a choice of command. The article's "myth of hierarchy" is therefore an interpretation that its source does not supply. It may still be defended (why was centralisation the economical design to reach for first?), but it is the article's thesis about the history, not the history. This is the place where the passage is least a report and most an argument.

**3. "Congested": the bottleneck was named at the start.** In §12.4 the memory estimate "shows in a most striking way where the real difficulty, the main bottleneck, of an automatic very high speed computing device lies: At the memory." Source. Our reading: the congestion of p45 has a precise ancestor in the design document itself, and it is a congestion of *memory* as much as of the central organ: a single control and a single store, with every word passing between them. "Very quickly" is then literal: the difficulty was written down in the first draft. Whether a French reader of 1974 heard « congestionné » as this traffic, or as the queue of jobs waiting at a time-shared central processor, is not settled (Leads; Threads).

**4. The brain was von Neumann's contrast before it was the article's.** In 1958 he concluded that natural components favour "more, but slower, organs", artificial ones "fewer, but faster"; so "large and efficient natural automata are likely to be highly parallel, while large and efficient artificial automata will tend to be less so, and rather to be serial" (pp. 50–51). He added that the two are "not unrestrictedly substitutable": parallelising may require "a change in the logical approach and organization of the procedure", and serialising "will almost always create new memory requirements" (p. 51). Source. Our reading: von Neumann compared the computer to the brain twice and in opposite senses. In 1945 its central organs *are* the associative neurons, by analogy of element; in 1958 the brain is what the computer is *not*, by contrast of organisation. The article's "rather like the brain" takes the second comparison, and so turns the first architect's own later doubt against his first design. That the authors had read either text is a hypothesis; nothing in the article shows it.

**5. What the parallel machines of 1974 looked like.** ILLIAC IV was described in its year as "a fundamentally different approach to data processing", using "parallelism" (brochure, PDF p. 1). But "in the array is a Control Unit (CU) directly governing 64 identical Processing Units", and each element "has no independent control except for mode, some data dependent conditions, and addressing within its own memory"; it can only "accept or ignore a broadcast control sequence from the CU" (PDF p. 3). Source, observed in the brochure. Our reading: the most celebrated parallel machine of 1974 parallelised the arithmetic and kept the central organ for command. That is the distinction p45 draws: the dream is not of parallel operations alone but of "local initiatives whose coordination would remain to be devised", which a broadcasting controller does not have. So p45 does not describe the machines of its day. It describes a machine that did not yet exist, which is why it says "dream".

**6. Why the passage is there (our reading, offered for a reading to test).** The article returns to its first page in section 3. The network of automata "is the site of an autonomous computation, neither programmed nor directed by a central body" (« ni programmé ni dirigé par une instance centrale »), "performed 'in parallel'" (p55). And it asks whether graph problems can be solved by elementary automata "operating in parallel and displaying the result in the very place where it is found, the memory of the computations being embedded in the structure which is itself the object of the computation" (p56). Set against §12.4, this answers both halves of the congestion: no central control, and no central memory, since the memory is distributed into the graph. Our reading is that p45 states the problem whose solution p55–p56 exhibits, so the computer at the opening is the article's first instance of its thesis, not a digression. It is a **model** in the article's own terms at p55–p56 (a network of finite automata is a mathematical object); at p45, where it is joined to "the nature of things" and to society, it is an **analogy**, and the article itself says so at p45 ("hygienic metaphor") and at p62.

**What this pass did not do.** It found no French text of the period using « organe central »; it did not check when "von Neumann bottleneck" was first said (Backus, 1977, remains a lead); it did not read the ILLIAC IV design paper or Part One of the 1958 book. It says nothing about multicore contention, which belongs to `contention-and-the-shared-file` and comes, on this evidence, at least two decades after the article.
