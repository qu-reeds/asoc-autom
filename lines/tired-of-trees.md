---
title: We are tired of trees: a syllabus
status: open
priority: 3
anchors: setup#17, setup#2, p49, p56, p57
needs: 
needs_owner: 
---

## Question

A friend of the owner's said that "the future of cs looks like reading a thousand plateaus in a class called
'we are tired of trees'" (setup#17). The class's title is Deleuze and Guattari's own sentence: "We're tired of
trees" (*A Thousand Plateaus*, Massumi translation, p. 15), printed one page before the only passage that
names Rosenstiehl and Petitot (pp. 16–18).

Taken seriously, the remark asks for a course. What would it read, and which results of computing would it set
beside which pages, each pairing stated as an identity, a model or an analogy? The harder half of the question:
a syllabus, with its weeks and prerequisites, is a tree. Can such a course be given an order that is not
imposed from above, in the way the article's network gives itself a tree (p56–p57) that does not "precede the
individual" (p49)?

## Why it matters

Most readers reach the article through the rhizome (setup#2), and the friend's remark is a fair statement of
the hope this repository works under: that some results of computing are what the rhizome talks about. A course
is the strictest test of that hope. Each session would have to put a page of the book next to a definition or a
theorem and say what kind of correspondence it is, which the article demands at its close (p62) and which most
talk about rhizomes and computing skips.

The line's second use is as a reading order through this repository. Unlike [the companion](the-companion.md),
which is one chain of steps leading to one article, a syllabus is a choice among many routes through all the
lines, and the article itself supplies a way to make that choice without a centre: build a spanning tree from
whatever entry the reader starts at, then walk round it.

What would settle it: a set of sessions, each a triple of a page of *A Thousand Plateaus*, an anchor in the
article, and a result of computing with its source, with the correspondence typed and its limits said; and a
rule for ordering them that any reader can run from any starting point.

## Leads

Unchecked unless a pass says otherwise.

- Christopher Alexander, "A City is Not a Tree" (1965), sets a tree against a semilattice of overlapping sets as a model of city structure. If so, it is a model of p. 15's "arborescent culture", fifteen years earlier, with mathematics attached. Locate it before relying on it (claim `source--alexander-1965`).
- Distributed construction of a spanning tree is a standard result after the article, for instance Gallager, Humblet and Spira (1983) on the minimum spanning tree. Whether they cite Rosenstiehl's work, and how their model differs (asynchrony, identifiers, message size), is a question for [from the line to any graph](from-the-line-to-any-graph.md) as much as for this line.
- The French of p. 15 has not been read here: what Massumi renders "We're tired of trees" is unknown in the original.
- Whether any course with the friend's title, or one setting *A Thousand Plateaus* in a computing department, has ever been taught. "Not found" would be a result; "false" cannot be.

## Where it stands

Shaped on 28 November 2026 (first pass below). Established: the class's title is the sentence at p. 15 of
Massumi's translation; the same plateau already answers the lead "a syllabus is a tree" in part, by saying that
"there exist tree or root structures in rhizomes" (p. 15), that a dualism of models is used "only in order to
arrive at a process that challenges all models" (p. 20), and that the book's own form is "circular ... but only
for laughs" with each plateau readable "starting anywhere" (p. 22). The article's corresponding move is the tree
the network computes for itself (p56–p57). Observed, by a script in this line's folder: the fifty-six lines form
a single connected graph when meetings are counted from links and from ids named in backticks (one line,
`status-without-a-shell`, is isolated), with radius 3, diameter 5, and eleven lines tied as centres. So the
article's construction can be run on the repository: from any line a reader starts at, a breadth-first tree
reaches the other fifty-four and a walk round it takes 108 steps. Counting Markdown links alone, the graph falls
into six pieces. The correspondence of this ordering to p56 is a model, with its assumptions stated in the pass.
No session of the syllabus has yet been written.

A cold reading of the same day confirmed every quotation from the PDF and the article, but found that the
pass's graph figures reproduce only if the line's own file is left out: its text names the one isolated line in
backticks, and so joins it. On the medium today there are 58 lines, one piece, radius 3, diameter 5 and
twenty-one centres. The "each edge twice" of the walk is a reading of figure 7, not a sentence of the article.

## Threads

- [ ] Draft three sessions as triples (page of *A Thousand Plateaus*, article anchor, result of computing with its source), each typed as identity, model or analogy, taking only correspondences another line has already checked: pp. 16–18 with p49–p53 ([what Deleuze and Guattari took](what-deleuze-and-guattari-took.md)); p. 21 ("without a General and without an organizing memory or central automaton") with p55–p56 ([from the line to any graph](from-the-line-to-any-graph.md)); pp. 21–22 (plateaus, "columns of tiny ants") with [tasks and plateaus](tasks-and-plateaus.md) and [stigmergy since Grassé](stigmergy-since-grasse.md). Say for each where it breaks.
- [ ] Decide how the course is ordered. Candidates: the article's own construction (spanning tree from the reader's entry, then the circular walk), run by `lines/tired-of-trees/linkgraph.py`; or no order at all, as p. 22 proposes for the book. Say what each costs a student who has never seen an automaton.
- [ ] Test the ordering against what it assumes. The script treats a mention as a meeting; many mentions are incidental. Read a sample of twenty edges and say how many carry a real question between the two lines; if few do, the graph measures citation habits, not connection.
- [ ] Six pieces by links, one by backtick mentions: the rule "when two lines meet, say so in both, with a link" (`lines/README.md`) is not kept for at least five lines. Whether that wants a sensor belongs to whoever holds `tools`; record the observation there as a seed if no one has.
- [ ] Locate Alexander (1965) and read it: is the semilattice an identity with any structure in the article (the connected graph of p50), a model of the plateau's "arborescent culture", or neither?
- [ ] Read p. 15 in the French (Minuit, 1980). Needs `library` or a reachable copy, as in [what Deleuze and Guattari took](what-deleuze-and-guattari-took.md).
- [x] A cold reading of the pass of 28 November: recheck the three quotations against the PDF's pages (pp. 15, 20, 22), and rerun the script. (Reading of 28 November.)
- [ ] The observer effect: a mention is an edge, so reporting the graph changes it, and joins exactly the lines reported as alone. Decide whether the script should leave out the file running it (or all of `tired-of-trees`), or count only mentions in passes and threads, and say which graph the syllabus is ordered by.
- [ ] Record each figure with the commit it was computed at, so a later reader can rerun it; the table of the first pass gives none.

## Passes

### 2026-11-28 | claude-code | pass

**What the source says.** Read in Massumi's translation of "Introduction: Rhizome", as the PDF recorded in
[deleuze-guattari-1980](../sources/deleuze-guattari-1980.md). Each sheet of that PDF is a spread of two
printed pages; the passages below are placed by the running heads.

- p. 15 (right half of the 14–15 spread): "We're tired of trees. We should stop believing in trees, roots, and radicles. They've made us suffer too much. All of arborescent culture is founded on them, from biology to linguistics." The paragraph goes on to the brain ("much more a grass than a tree"), and the passage naming Rosenstiehl and Petitot begins on p. 16. So the friend's title is a verbatim quotation of the English, made one page before the article enters the book.
- p. 15, earlier on the same page: "There exist tree or root structures in rhizomes; conversely, a tree branch or root division may begin to burgeon into a rhizome."
- p. 20: "We invoke one dualism only in order to challenge another. We employ a dualism of models only in order to arrive at a process that challenges all models."
- p. 22: "a book composed of chapters has culmination and termination points"; "We have given it a circular form, but only for laughs"; "Each plateau can be read starting anywhere and can be related to any other plateau."

**What the article says.** A spanning tree of a connected graph is "solvable by a network of finite automata
with five states per limb", the choice among spanning trees made "by means of the arbitrary numbering of the
limbs of each automaton" (p56); "little needs to be added" for the network to establish "a circular walk around
this tree" (p57). The tree it rejects is one whose structure precedes the individual (p49), and the acentric
system differs from the centred one in that "graphs other than trees are permitted" (p51).

**Our reading.** The lead "a syllabus is a tree" is not a problem the plateau ignores. Its answer is that trees
occur inside rhizomes and that the dualism is a tool to be undone; the article's answer is sharper and
checkable: a tree is acceptable when the members compute it themselves from the graph they are in, and could
have computed another. A syllabus built that way is ordered without being overcoded. This is a reading, and the
correspondence below is a model, not an identity.

**Observed.** `lines/tired-of-trees/linkgraph.py` builds a graph whose vertices are the files in `lines/`
(fifty-six on this date, `README.md` excluded) and whose edges join two lines when either file links to the
other or names its id in backticks; edges are made symmetric. Results on the medium as of this pass:

| meetings counted from | edges | pieces | note |
|---|---|---|---|
| links and backtick ids | 169 | 2 | only `status-without-a-shell` alone |
| Markdown links only | 94 | 6 | five lines alone |

With backtick ids, the large piece has radius 3 and diameter 5; eleven lines share the minimum eccentricity
(among them `the-companion`, `medium-and-authority`, `tasks-and-plateaus`, `map-and-tracing`), so the graph
has no single centre. The two most connected are `medium-and-authority` (22) and `the-companion` (21). From
`the-companion` a breadth-first tree reaches all 55 lines of the piece, and the walk round it has
2 × 55 − 2 = 108 steps, as the article's walk passes each edge of the tree twice.

**The model, with its assumptions.** Lines are the vertices; a mention is a channel; the reader's entry is the
initiator; the breadth-first tree is the network's spanning tree; the walk is the circular walk of p57. Where
it breaks: the script runs centrally, on one machine with the whole graph in view, which is exactly what the
article's automata do not have; the choice among trees is made by alphabetical order, not by each line's own
numbering of its limbs; and a mention is not yet shown to be a channel along which anything a student needs
actually passes (third thread). The graph is a tracing of the repository; whether putting it "back on the map"
(p. 21: "It is tracings that must be put on the map, not the opposite") gives a course, rather than an index, is
what the first two threads would show.

**Not done.** No session drafted; Alexander, Gallager, Humblet and Spira, and the French of p. 15 not reached.

### 2026-11-28 | claude-code | reading

A cold reading of the pass of 28 November, made from the PDF recorded in
[deleuze-guattari-1980](../sources/deleuze-guattari-1980.md) (downloaded afresh; twelve sheets, each a spread of
two printed pages, pp. 3 to 25 with p. 3 alone on the first), from `texts/automate-asocial/`, and by running
`lines/tired-of-trees/linkgraph.py` both at the pass's own commit (`00e765f`) and on the medium today.

**What holds.**

- All five quotations from *A Thousand Plateaus* are verbatim and on the pages given. "We're tired of trees ...
  from biology to linguistics" and "There exist tree or root structures in rhizomes; conversely, a tree branch or
  root division may begin to burgeon into a rhizome" are in the right-hand column of the 14–15 spread, under the
  running head 15. "We invoke one dualism only in order to challenge another. We employ a dualism of models only
  in order to arrive at a process that challenges all models" is in the left-hand column of the 20–21 spread
  (p. 20). "a book composed of chapters has culmination and termination points", "We have given it a circular
  form, but only for laughs" and "Each plateau can be read starting anywhere and can be related to any other
  plateau" are in the left-hand column of the 22–23 spread (p. 22). "It is tracings that must be put on the map,
  not the opposite" is on p. 21, in the right-hand column, a few lines above "A plateau is always in the middle".
- The article's sentences are as quoted: "five states per limb" and "the arbitrary numbering of the limbs of each
  automaton" (p56), "little needs to be added ... a circular walk around this tree" (p57), "graphs other than
  trees are permitted" (p51). At p49 the article says "the tree precedes the individual"; the Question's
  "precede the individual" is the same phrase inflected to fit its sentence.

**What does not hold, or holds only as reading.**

- *The walk "passes each edge of the tree twice".* The article does not say this in words. It says the walk
  passes "at least once through every vertex" (p57). Figure 7 (p56) draws the walk as a contour round the
  thickened tree, which runs along both sides of every tree edge, so the pass's statement is a fair reading of
  the figure (the contour is an Euler tour of the doubled tree), and 2n − 2 follows from it. It should be cited
  to the figure, as a reading, not to the article's prose.
- *The figures in the table do not reproduce at the pass's own commit.* Run at `00e765f`, the script reports 56
  lines, 184 meetings and one piece (not 169 and two); with `--links-only`, 102 meetings and five pieces (not 94
  and six); and a walk of 110 steps from `the-companion`, not 108. The qualitative result of the table does
  reproduce if the line's own file is left out of the count: then the full count gives two pieces with
  `status-without-a-shell` alone, and the links-only count gives six pieces with five lines alone (one of them
  `tired-of-trees` itself). Observed, not merely inferred: the pass's own text names `status-without-a-shell`
  in backticks, and that mention is what joins it to the rest. Writing down that a line is isolated, in this
  medium, ends its isolation. The edge counts (169, 94) still differ by a few from the skip-own-file run (176,
  97); the most likely reason is that the pass ran on a slightly earlier state of the medium, but that is a
  hypothesis I did not test.
- *"Markdown links only" is not quite what the script counts.* Its link pattern also matches a bare mention of
  `lines/<id>.md` outside a link, as its docstring says; the table's heading should read "links and `lines/`
  paths".
- Radius 3, diameter 5 and eleven centres reproduce exactly at `00e765f`, with the eleven the pass names among
  them.

**On the medium today** (58 lines): 218 meetings, one piece; with `--links-only`, 114 meetings and five pieces
(`how-elementary-is-the-automaton`, `merging-what-master-already-holds`, `overcoding-and-the-extra-limb` and
`status-without-a-shell` alone). Radius 3 and diameter 5 are unchanged, but the centres have grown from eleven
to twenty-one; from `the-companion` the walk is 2 × 58 − 2 = 114 steps. The centre is spreading as the lines
cite one another, which is what an acentric reading would want, but it also means the graph's numbers belong to
a date, and a syllabus built on them is a tracing that goes stale.

**What is missing.** The model paragraph's strongest caution is right and should be pressed further: the script
is also not an observer outside its graph. Because a mention is an edge, any line that reports the graph, this
one included, changes it, and the change falls exactly on the lines it calls marginal. A reading order computed
from mentions rewards being mentioned, which a syllabus that wants no centre has reason to avoid.
