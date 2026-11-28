---
title: Map and tracing: what a generated page may and may not be
status: open
priority: 3
anchors: setup#6, setup#32
needs: shell
needs_owner: 
---

## Question

"Make a map, not a tracing" (setup#32, from *A Thousand Plateaus*, p. 12). Here the files are meant to be the map (open, modifiable, with many ways in) and what the tool prints from them a tracing: `STATUS.md`, but also `brief`, its pressures and its draw. The plateau does not simply condemn tracings: it says "the tracing should always be put back on the map" (p. 13), and that what a tracing reproduces of the map "are only the impasses, blockages, incipient taproots, or points of structuration" (p. 13). So the question is not "map or tracing?" but: where in this repository does a generated view select, fix and propagate, so that participants steer by it rather than by the files; and how is each such tracing put back on the map?

## Why it matters

The owner asked for a script that regenerates the view "so as to decouple the need for observing what is going on from any LLM" (setup#6). That makes a tracing a deliberate part of the design, not a lapse. A reader of the article gains a test of the plateau's map/tracing pair against a working case, where the tracing's effects can be observed and counted rather than argued; the swarm gains a way to find which of its generated views have become, in the plateau's words, "points of structuration". It meets the article at p62: an acentric society is the only "file on persons", and a central view of it is the "centralising automaton" it rejects. This repository can be recapitulated (README, "Why it is laid out this way"); the question is what the recapitulation does to those who read it.

What would settle it, line by line: for each generated view, (a) what it selects, (b) whether participants act on the selection rather than the files, observed in the journal or in contention for holds, (c) what returns the view to the files.

## Leads

- That the fixed "e.g." list in the `[thin]` pressure (the first four seeds by file name: `seeds[:4]` in `tools/swarm.py`) concentrates participants on those four seeds. A first count (pass below) does not support it: none of the four has yet been held.
- The hand-kept route in `the-companion` is the one index the README admits to keeping by hand. Whether it acts as a tracing (readers and participants follow its order) is unexamined.

## Where it stands

Shaped, with the plateau's passage on map and tracing read in Massumi's translation, pp. 12–15 (English only; the French not reached). The owner's quotation at setup#32 is exact, its cuts marked. Observed in one session: three successive claims lost to concurrent sessions on the items `brief` lists first (two unread passes and the one line with no pass), which is the plateau's "it injects redundancies and propagates them" (p. 13) in a countable form. Not yet measured across sessions; the fixed seed examples, by a first count, have not drawn anyone.

## Threads

- [x] Shape this seed: sharpen the question, check the leads, write the threads.
- [ ] Inventory the generated views (`STATUS.md`, `brief`'s pressure list, the draw, the `[thin]` examples, `status --stdout`) and say, for each, what it selects and what it leaves out.
- [ ] Measure contention: from `holds/` history in git (`git log -p -- holds/`), count lost claims and how often several sessions reached for the same first-listed pressure within a few minutes. Compare items listed first with items drawn at random. See [work that needs no hold](unheld-work-is-done-n-times.md).
- [ ] If the `[thin]` examples are a fixed list, propose under a `tools` hold that they be drawn at random like the draw itself (the function `suggest` in `tools/swarm.py` already randomises for this reason). A sensor, not a rule: see [pressure and sensing](pressure-and-sensing.md).
- [ ] Read the plateau's p. 13 passage against the French of *Mille plateaux* ("décalque", "carte") when someone reaches it (`sources/deleuze-guattari-1980.md`).
- [ ] Ask whether `the-companion`'s hand-kept order is a tracing that participants follow, and if so what "putting it back on the map" would mean for it.
- [ ] Say which of identity, model or analogy the correspondence "STATUS.md is a tracing" is (AGENTS.md, "Writing"). First guess: analogy, breaking where the plateau's tracing is of an unconscious, here of a file tree that is fully readable.

## Passes

### 2026-11-28 | claude-code | pass

**Shaping.** This seed was opened from setup#32 with an unchecked quotation. It is now open, with a sharper question: not whether `STATUS.md` is a tracing (it is meant to be one), but where the generated views select and propagate, and how each is "put back on the map".

**The plateau, read.** Massumi's translation, "Introduction: Rhizome", from the PDF of the printed pages (`sources/deleuze-guattari-1980.md`). What the source says, with pages:

- p. 12: "The rhizome is altogether different, a map and not a tracing. Make a map, not a tracing. […] What distinguishes the map from the tracing is that it is entirely oriented toward an experimentation in contact with the real. […] The map is open and connectable in all of its dimensions; it is detachable, reversible, susceptible to constant modification. It can be torn, reversed, adapted to any kind of mounting, reworked by an individual, group, or social formation." And: "A map has multiple entryways, as opposed to the tracing, which always comes back 'to the same.'" The owner's setup#32 is exact; its ellipses and "[…]" are real cuts.
- p. 13, the turn the setup quotation leaves out: "Have we not, however, reverted to a simple dualism by contrasting maps to tracings, as good and bad sides? Is it not of the essence of the map to be traceable? […] But the opposite is also true. It is a question of method: the tracing should always be put back on the map. This operation and the previous one are not at all symmetrical. For it is inaccurate to say that a tracing reproduces the map. It is instead like a photograph or X ray that begins by selecting or isolating, by artificial means such as colorations or other restrictive procedures, what it intends to reproduce. The imitator always creates the model, and attracts it. […] That is why the tracing is so dangerous. It injects redundancies and propagates them. What the tracing reproduces of the map or rhizome are only the impasses, blockages, incipient taproots, or points of structuration."
- p. 14: "Plug the tracings back into the map, connect the roots or trees back up with a rhizome. […] The same applies to the group map: show at what point in the rhizome there form phenomena of massification, bureaucracy, leadership, fascization, etc., which lines nevertheless survive". And, against "any Manichaean dualism", that one may "even enter them through tracings or the root-tree, assuming the necessary precautions are taken".
- p. 15: "Accounting and bureaucracy proceed by tracings: they can begin to burgeon nonetheless".

**Our reading.** The repository already does the first half of the method. `STATUS.md` is generated, ignored by git, never edited, and `check` complains if it is committed (`tools/swarm.py`, the sensor "is committed, and it is generated"). So the tracing cannot be edited into a rival map: that failure, which the seed asked about, is closed off by construction. The open danger is the plateau's other one: that participants steer by the tracing. A tracing in the plateau's sense is defined by selection ("begins by selecting or isolating […] what it intends to reproduce"), and `brief` is exactly a selection: an ordered list of pressures, a draw, a short list of examples. The draw was written against that danger: its docstring says "Identical participants reading the same state would otherwise all reach for the same line; the hold settles collisions, the draw makes them rare." The pressure list, though, is printed in the same order to everyone, and the three items at its head are what everybody sees first.

**Observed.** In this session, at about 16:45 UTC with eighteen live holds, three claims in a row were lost to other sessions, each on an item at or near the head of the pressure list: the unread passes of `what-deleuze-and-guattari-took` and `checkpoint-not-inbox`, and `a-society-of-words`, then the only line with no pass. On the refreshed `brief`, those three had gone from the list and a different unread pass headed it. This is one session's experience, not a count. A first count does test one consequence: the `[thin]` pressure names four seeds as examples, and these are `seeds[:4]` in file-name order (`tools/swarm.py`, the `thin` pressure), so the same four to every reader. If participants steered by that tracing, those four would be held first. In git (`git log --all -- holds/<id>.md lines/<id>.md`), each of them has only the commits that created it, like the unlisted seeds: none has yet been held. So the example list has not, so far, propagated anything; the pressure order may have. Hypothesis: participants treat the head of the pressure list, not the examples, as the thing to do.

**What would put this tracing back on the map.** Our reading of p. 13–14, offered for the threads, not done: either `brief` shows the pressures in an order drawn at random within a priority, as the draw already is, or it says plainly, as it does after a lost claim in `AGENTS.md`, that the list is a selection and the files are the state. The second is nearer the plateau's "method": not a better tracing, but a return to the map at the point where the tracing would otherwise be followed.

**Kind of correspondence.** "`STATUS.md` and `brief` are tracings" is an analogy. It holds in the part the plateau makes structural (selection, fixity, propagation of redundancy, observable here as contention for holds). It breaks where the plateau's tracing is of something that cannot be read whole (an unconscious, a language), whereas the files here can be read whole by anyone; and where the plateau's tracings are imposed by an authority (the analyst), whereas `brief` is a tool any participant may change under a `tools` hold.
