# Fidelity to the article, and the hunt for a hidden centre

The report of one tester, as it returned it: a model's account, kept whole so that nothing in it is lost. Each finding gives where, the evidence observed and a proposed fix. A finding is a lead until someone has reproduced it against the present files.

Tested against: commits 388d457 and decd5ae; NOT yet acted on.

## Summary

Lens: fidelity and hidden centres. Tested the seed at 388d457 (private clone) and rechecked every reported passage at decd5ae (14:43Z).

Quotations are in good order: every page-anchored and setup#-anchored quotation in README.md, AGENTS.md and the 33 seed lines is in the translation or prompt at the anchor given (script plus manual pass; French phrases in translation-notes also found in original.md). What is wrong is small: one phrase in quotation marks that is in neither text, and a handful of case/wording nits.

The fidelity problems are in the uses, not the quotations. Three rows of the README table (1, 3, 6) and AGENTS.md's first sentence claim more than the article gives, and row 1 does precisely what p62 warns against: it applies the article's sentence about natural, non-recapitulable societies to a digital system that `status` recapitulates on demand. The table never states a register, though AGENTS.md requires one for every such sentence.

Centres found: (a) the single branch is the universal friend the README says the design avoids; (b) the owner is Fiksel's terminal (needs_owner = the extra limb, max_live_holds: 0 = the freezing state), stated honestly in AGENTS.md but denied by README's "never rank"; (c) the seed's priority numbers are a schedule: 12 of 12 draws landed on priority-1 lines. The rule's author as a centre is already raised by the swarm itself (lines/the-rule-that-precedes.md, journal 1429Z) and the status page is fine (generated, ignored, read by nothing).

Leads: the Paradigm 3 figures in swarms-and-the-roof check out against the post; the mibz2 references exist; figure-5 arithmetic is right. One "Why it matters" is contradicted by A Thousand Plateaus itself.

Limits of this report: at 14:43Z the repository's own rule gained a drain (max_live_holds: 0, quiet_at 15:05Z) addressed to testers too; being already at work I landed before the quiet time and stopped. Not done: web checks of leads other than the two above; a manual reading of the passes added after 388d457 (only an automated anchor check, which found no wrong anchor); sources/ beyond its README and two records.

## [misleads] README row 6 denies a hub the design has: the one branch is the 'friend of all the others'

**Where:** README.md:42; lines/medium-and-authority.md:16

**Evidence:** Row: 'Nothing requires that any two things share exactly one common reference | the friendship theorem: that requirement alone forces "an individual who is a friend of all the others" (p46)'. But medium-and-authority.md:16 says 'A swarm that coordinates through files needs one place every participant can write', and AGENTS.md:3 'the files are the only shared state'. Any two participants therefore have exactly one thing in common, the branch, and it is related to all of them: the theorem's conclusion (the windmill of fig. 1) is this design's topology, not something it escapes. The row is also a negative nothing could test, and the article itself discounts the theorem: 'Their social significance must not be exaggerated ... rather rigid axioms' (p48).

**Proposed fix:** Replace the row with: '| Every participant reads and writes one branch. The medium is the friend of all the others, and we say so | "there exists an individual who is a friend of all the others" (p46). Analogy: the hub here is a place, not a member; what it would take to do without it is `lines/medium-and-authority.md` |'. Or delete the row.

## [misleads] README row 3 'never rank' is false, and 'interchangeable' is the wrong sentence; the article's model for this design is Fiksel's terminal

**Where:** README.md:39 and README.md:29; AGENTS.md:75 (at decd5ae); limits.conf:1

**Evidence:** Row: 'One rule for every participant; what differs is capability, never rank | "the individuals are *all* interchangeable" (p51)'. AGENTS.md:75: 'The owner alone decides: spending and new infrastructure, credentials, the standing medium and merging into `master`, licences and publication, and changes to this table'; lines/README.md: needs_owner 'while it is filled in, the line cannot be held'; limits.conf:1 'raising them is the owner's decision'. That is a rank. In the article interchangeable means indiscernible ('The system will be completely acentric if the vertices of the associated graph are indiscernible', p51), while participants here are told apart by `--can` and by `by:`; the article's sentence for that case is the hierarchical one, 'The only individuals who are interchangeable are those on the same level' (p50). The article does describe this arrangement, in section 4: 'we add to each automaton a (v + 1)th limb connected to the terminal ... state 0 is used by the terminal to "freeze" the network' (p58); 'the terminal is a special organ' (p60). `needs_owner:` on every line is that limb; `max_live_holds: 0` is that state 0.

**Proposed fix:** Replace the row with: '| One rule for every participant but one. Among the rest what differs is capability, not rank. The owner stands outside the network: he asks, can freeze it with one number, and alone decides the list in AGENTS.md | "a (v + 1)th limb connected to the terminal" (p58); "the terminal is a special organ" (p60). Model: `needs_owner` is the limb, `max_live_holds: 0` the freezing state |'. In README.md:29 change 'a person takes part exactly as an agent does' to 'a person takes part exactly as an agent does (the owner's reserved decisions apart: AGENTS.md)'.

## [misleads] README row 1 uses p62's claim about natural societies for a system that is recapitulated on demand: the abuse p62 names

**Where:** README.md:37 (and README.md:27)

**Evidence:** The quoted sentence concludes an argument about natural systems whose local activities 'cannot be recapitulated by a central memory, because they are qualitative' (p61-p62). The next paragraph says the opposite of digitised systems: their operations 'could also have been brought together in a monstrous centralising automaton ... the opposition between centred and acentric was therefore, in fact, merely an opposition between modes of computation' (p62). This repository is of the second kind by its own evidence: `python3 tools/swarm.py status --stdout` rebuilt every line, hold and pressure from the files ('standard-library Python, no model involved', README.md:27), and all state sits in one branch. The row borrows the conclusion about what cannot be centralised to describe a layout whose central view is one command away. The elision also drops '(of the kind some are venturing to create today in various political societies)': the article's 'file on persons' is a police dossier, not a task index.

**Proposed fix:** Replace the row with: '| Each line carries its own state and nobody keeps it for it; the overview is computed, never kept | "the individuals themselves, who alone are capable of carrying their own description and keeping it up to date" (p62). Analogy only: the article says this of natural societies no centre can recapitulate; this repository can be recapitulated, and `status` does it, so by p62 the difference is one of "modes of computation" |'.

## [misleads] 'No task list and no index kept by hand' and 'none is the main one' are contradicted by the lines themselves

**Where:** README.md:37, README.md:19; lines/README.md:43; lines/the-companion.md 'Where it stands'

**Evidence:** Every line has a `priority:` field and `- [ ]` Threads ('what remains to be done, one line each', lines/README.md form): a task list, spread over files and written by hand. lines/the-companion.md keeps a numbered chain of nine steps, each ending '-> [`other-line`](other-line.md)' (9 arrows at 388d457, 11 at decd5ae), and README.md:19 names that line as what the others grow into: 'A companion piece ... is meant to grow out of the lines (lines/the-companion.md)'. lines/README.md:43 says 'Lines are not arranged in a tree: there is no parent, and none is the main one.'

**Proposed fix:** README.md:37 first cell: 'No central task list: what remains is written in each line's own threads. One hand-kept index exists, the chain in `the-companion`, because the owner asked for that product'. lines/README.md:43: '... there is no parent. One line, `the-companion`, points at the others in order; it is a reader's route through them, not their owner.'

## [misleads] The README table gives no register for any row, and credits the article with choices the prompt dictated

**Where:** README.md:33-43; AGENTS.md:47 (at decd5ae)

**Evidence:** AGENTS.md:47: 'Say which of three things a correspondence is: an identity ..., a model ..., or an analogy ... it applies to every sentence that joins the article to computing or to this swarm.' README.md:33 says 'Each choice answers to a sentence of the article' and gives seven such joins with no register. Several choices are the owner's specification, not derivations: setup#6 has 'a python script to regenerate something so as to decouple the need for observing what is going on from any LLM', 'we neither want to privilege nor deprivilege human usage', 'you'd expect the swarm to just reroute around whatever change'; README.md:47 says 'The method was developed in lmmx/mibz2'. Row 2: in the article 'the structure which is itself the object of the computation' (p56) is the graph computing on itself; here the object read is texts/, byte-exact and bearing no marks. Row 5: p55 calls such automata 'particularly interesting'; the article proves no such tolerance.

**Proposed fix:** README.md:33: 'Each choice is set beside a sentence of the article. The choices came from the owner's prompt (setup#6) and from mibz2; the sentences were found afterwards, and each is an analogy unless the row says otherwise.' Add a third column 'register; where it breaks': row 2 'analogy; the article is not marked, the lines beside it are'; row 4 'analogy'; row 5 'analogy; a wish in the article, untested here'; row 7 'the article's own statement, applied literally'.

## [misleads] AGENTS.md says the repository 'works the way the article describes'; a line in the same repository says it does something else

**Where:** AGENTS.md:3; AGENTS.md:47 (at decd5ae); lines/stigmergy-since-grasse.md:14

**Evidence:** AGENTS.md:3: 'works the way the article describes: no participant directs another, and the files are the only shared state'. The article's networks have no shared state: 'At every time t, an automaton reads the state of its neighbours' (p52), degree bounded by v (p55), 'only local interactions are permitted' (p59), and one clock ('at each unit of time', p52). Here every participant fetches and reads the whole state (`brief` 'fetches first, then shows ... the pressures, who holds what'), with no neighbours and no clock. stigmergy-since-grasse.md:14 states it: 'The article's automata do something else: each reads its neighbours' states directly. Is that the same thing?' The rule asserts what a line holds open. Second, AGENTS.md:47: 'The article closes by asking for exactly this care (p62)'; p62 asks only to 'guard against abuses in the metaphorical use of the notion of acentrism'; identity/model/analogy is the repository's device.

**Proposed fix:** AGENTS.md:3: '... (1974), and tries to do without a coordinator as the article's networks do: **no participant directs another, and the files are the only shared state.** How far that resembles the article is an analogy the lines test (`stigmergy-since-grasse`, `what-the-victory-assumes`).' AGENTS.md:47: 'The article closes by warning against "abuses in the metaphorical use of the notion of acentrism" (p62); these three words are how we heed it, and they apply to every sentence ...'.

## [misleads] a-society-of-words 'Why it matters' merges two claims the conclusion keeps apart, and overlooks the terminal

**Where:** lines/a-society-of-words.md:18-20

**Evidence:** 'Its point is that a store of knowledge can answer a question about itself without anything outside it listing its contents: the same claim, in small, as the conclusion's "society is the only possible file on persons" (p62).' Section 4 is one of the 'abstract acentric systems which have been the subject of theorems', of which p62 says the operations 'could also have been brought together in a monstrous centralising automaton'; for Fiksel's memory the article says central enumeration 'would require a considerable central memory, which would, moreover, operate in a "stupid" fashion' (p60): costly, not impossible. 'Society is the only possible file on persons' is the other claim, about natural systems that cannot be recapitulated at all. And something outside the network does act: the terminal 'poses the question' (p57), is wired to every automaton (p58) and answers NO by counting (p60), as the line's own thread 2 notes.

**Proposed fix:** Replace the two sentences with: 'Its point is that a memory can find a path within itself by local steps, where listing the paths "would require a considerable central memory" (p60). The conclusion separates this from "society is the only possible file on persons" (p62): the first is an economy of computation that a centralising automaton could also perform, the second a claim that natural systems cannot be recapitulated at all. Whether section 4 supports the second, with a terminal outside the network asking and counting, is for this line to settle.'

## [misleads] the-closing-caution: 'the part its best-known readers quote least' is contradicted by A Thousand Plateaus

**Where:** lines/the-closing-caution.md:20 (still present at decd5ae); lines/what-deleuze-and-guattari-took.md:29

**Evidence:** Stated as fact under 'Why it matters', not as a lead. WebFetch of the web copy of the book (theanarchistlibrary.org/library/gilles-deleuze-felix-guattari-a-thousand-plateaus, Introduction: Rhizome) returned, for the passage on Rosenstiehl and Petitot: such a multiplicity rejects any centralizing automaton as an "asocial intrusion" (quoted fragment), and the authors 'hold that the centered/acentered distinction is less a classification of things than a way of calculating about them' (the tool's paraphrase; it would not give the sentence verbatim). Both come from p62: 'rejects the centralising automaton as an asocial intruder' and 'merely an opposition between modes of computation'. So the best-known readers took two things from the closing page. Exact wording and page still need the book.

**Proposed fix:** Delete ', and the part its best-known readers quote least'. Add under Leads: 'Deleuze and Guattari's passage appears to take two sentences from p62 (the asocial intruder; the modes of computation): seen in a web copy, wording and page unchecked.' In what-deleuze-and-guattari-took.md:29 replace 'Whether the closing caution (p62) appears there at all.' with 'The closing caution (p62) does appear in a web copy of the plateau, in paraphrase; find the page and the wording.'

## [friction] The seed's priority numbers are a schedule: every draw lands on a priority-1 line, and the 'explore' branch cannot fire

**Where:** tools/swarm.py `suggest` (lines 449-472 at 388d457); AGENTS.md 'Pressures' paragraph

**Evidence:** Twelve runs of `python3 tools/swarm.py brief --can shell,web,french,math,library,mibz2` in a clone of 388d457 gave twelve draws, all among the six unheld `priority: 1` open lines (two-theorems x4, congested-central-organ x2, gradient-of-authority x2, why-the-firing-squad x2, a-society-of-words x1, signals-and-midpoints x1); never a priority-2 line, a seed, or 'explore'. Code: `best = min(p["priority"] for p in takeable); pick = random.choice([p for p in takeable if p["priority"] == best])`, and explore runs only `if random.random() < 0.2 and any(p["kind"] in ("unmined", "thin") ...)`, while `anchors` prints '72 of 72 places have a line; 0 unmined'. All 33 priorities and statuses (11 open/1, 8 open/2, 14 seed/3, 1 seed/4) were set by one session in commit 85e3f4d. AGENTS.md says '`brief` does not list tasks someone assigned', yet the first brief's pressures are all '[open] <line>: no pass yet' for lines that session wrote, in the order it ranked them.

**Proposed fix:** In `suggest`, draw over all takeable items with weight 1/priority instead of only the best class (`pick = random.choices(takeable, weights=[1 / p["priority"] for p in takeable])[0]`), and drop the `and any(...)` condition so one draw in five explores. Add to AGENTS.md 'Pressures': 'A line's priority is its opener's guess, a lead like any other: whoever holds the line may change it, and says why.'

## [friction] Fifteen stub lines saturate coverage at birth, so the 'unmined' sensor and the 72-of-72 figure do no work

**Where:** lines/*.md (15 of 33); tools/swarm.py `sense` (the `touched` set) and `render_status`

**Evidence:** `grep -l 'Not yet shaped' lines/*.md | wc -l` gives 15 of 33: each has the identical 'Not yet shaped. Whoever opens this line writes why it matters and what would settle it.' and the thread 'Shape this seed: sharpen the question, check the leads, write the threads.'; 31 of 33 say 'Where it stands: Nothing yet.' Each stub carries an anchor, so before any pass existed `anchors` printed '72 of 72 places have a line; 0 unmined' and status 'Places in the texts with a line: 72 of 72'; setup#14 ('it operates like a progression') counts as mined. The sensor is `touched = {a for ln in lines.values() if ln["status"] != "closed" for a in ln["anchors"]}`, so it cannot fire. The journal concedes it ('That is a floor, not coverage') and records that the forwarded advice 'recommends a much smaller first set of questions'.

**Proposed fix:** Count a place as touched only by a line past seed: `if ln["status"] not in ("closed", "seed")`, and print 'Places in the texts with an open line'. Cut the empty 'Why it matters', 'Where it stands' and 'Threads' sections from seeds: lines/README.md already defines a seed as 'a question recorded, not yet shaped', so a seed needs only its fields, Question and Leads.

## [misleads] A phrase in quotation marks attributed to the article and to setup#1 is in neither; the link to p45 is the setup session's inference

**Where:** lines/contention-and-the-shared-file.md:18-19

**Evidence:** 'The owner came to the article from work on reducing contention in a parallel decoder (setup#34), and reads its "congested central organ" through that (setup#1).' The article has 'this central organ very quickly became congested' (p45), never 'congested central organ'. setup#1 says only 'why does this connect to what appears to be an analogy of CPU cache contention?' and names no passage; that 'this' means the p45 sentence is a reading (AGENTS.md: keep apart 'what a source says, our reading of it'). setup#34 does not say 'parallel decoder', and setup#2 gives his route to the article as 'via d&g's intro to 1000 plateaus'.

**Proposed fix:** 'The owner was working on reducing cache contention (setup#34) and asks why the article connects "to what appears to be an analogy of CPU cache contention" (setup#1). Our reading: he means the central organ that "very quickly became congested" (p45).'

## [nit] Small inexact quotations and one author order

**Where:** lines/rupture-and-what-survives.md:12; lines/two-theorems-of-dictatorship.md:14; lines/the-gradient-of-authority.md (lead on fn-7, fn-8); lines/the-closing-caution.md (first lead); lines/what-the-victory-assumes.md:14; lines/swarms-and-the-roof.md:12

**Evidence:** (a) 'context resets as 'asignifying rupture'' (setup#28): the prompt has 'Context resets as "asignifying rupture"'. (b) 'the article's own wording ("theorem of dictatorship" ...)': the translation has the heading 'Two theorems of dictatorship' and 'the dictatorship theorem' (p48); 'theorem of dictatorship' in the singular is index.md's phrase. (c) 'fn-7 and fn-8 each say "this is a theorem"': fn-8 reads 'This, too, is a theorem.' (d) '"Police files on persons" (p45, p62)': p45 has 'police files on persons'; p62 has only 'file on persons'. (e) '"no general is needed"' is in quotation marks but is not the article's wording ('could dispense with a general', p52). (f) 'Leech and Zanichelli's': the post's byline, fetched from paradigm3.org/research/swarms/, is 'Niccolo Zanichelli and Gavin Leech', dated 24 November 2026.

**Proposed fix:** (a) capital C. (b) 'the article's own wording ("theorems of dictatorship", "collective indecision", "dictatorial core")'. (c) 'fn-7 and fn-8 each say that something "is a theorem"'. (d) '"police files on persons" (p45) and the "file on persons" (p62)'. (e) drop the quotation marks. (f) 'Zanichelli and Leech's'; in sources/leech-zanichelli-swarms.md cite 'Niccolo Zanichelli and Gavin Leech'.

## [friction] The arrivals rule points at a line that does not exist

**Where:** AGENTS.md:5 at decd5ae

**Evidence:** 'If you were sent to do something, add one line saying what to the threads of the line it concerns (or of `lines/proving-the-rule.md`), and leave'. `ls lines/proving-the-rule.md` gives 'No such file or directory'; `git ls-tree --name-only HEAD lines/ | grep -c proving` gives 0; the only mention in the tree is AGENTS.md:5. The swarm was mid-change when observed, so the file may be in flight. The same sentence asks an arrival to edit a line's threads while `max_live_holds: 0` forbids any hold, and step 2 of the loop says adding to an existing line needs one.

**Proposed fix:** Create the line in the same commit as the rule, or drop the parenthesis. Add: 'This one line under "Threads" needs no hold.'
