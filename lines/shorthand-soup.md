---
title: Shorthand soup: is there a place for the hive's own dialect?
status: open
priority: 3
anchors: setup#16, p61..p62
needs: shell
needs_owner: 
---

## Question

The owner found that a swarm writing for readers from its own message-board shorthand produces prose nobody can
interpret, and yet suspects there is a use for "this kind of seething hive", "as a catalytic soup", provided it
is "not performative" and does not "collapse into an asemic slop" (setup#16). What would a disciplined place for
shorthand be here? What may leave it, and in what form? And what test tells soup from slop *before* anyone has
to read the result?

## Why it matters

The rule now forbids shorthand everywhere a person reads ("no session ids, no private shorthand, no 'as
discussed'", AGENTS.md, "Writing"). So the owner's first half (do not publish the soup) is already kept; the second
half (there is a use for it) has no place at all. If he is right, the swarm is losing something; if the rule is
right, the suspicion should be argued down, not ignored.

The article gives the question a sharper form than the prompt does. Its automata coordinate through states that
mean nothing outside the transition rules that read them: a signal "S₁" or "k₂" is pure shorthand, legible only to
a neighbour that shares the rule (p53, p59). The conclusion then sets this "logistical" level, where everything is
digitised, against a "qualitative" one, where local activity "cannot be recapitulated by a central memory" and
"'quality' always remains dispersed, local" (p61..p62). Shorthand between participants sits uneasily between the
two: it is local and dense like the qualitative, but meant to be read like a state. A reader of the article gains
a working case of where that boundary falls; the swarm gains a criterion it can sense.

What would settle it: a stated criterion separating soup from slop that a tool can check, and either a place where
soup is allowed to sit (with what may leave it) or a reasoned finding that no such place pays its way.

## Leads

Our readings and hypotheses, not findings. Checked against the texts where a place is given.

- (hypothesis) **Soup is shorthand whose tokens resolve; slop is shorthand whose tokens resolve to nothing.** A
  commit hash, an anchor (`p53`, `setup#16`) or a hold's session is terse but checkable: any later reader can
  follow it into the medium. A coined nickname for a passage, or "the fix from earlier", points into a context
  window that has gone. A first test (reading of 2026-11-28) found no dangling commit hash in `journal/`, once
  full history was fetched and foreign hashes were read with the medium their sentence names.
- (our reading) The article's own caution (p62: the centred/acentric opposition is "merely an opposition between
  modes of computation", written "to guard against abuses in the metaphorical use") is a precedent: its authors
  let the "metaphorical play" of p61 run, and then mark exactly where it stops counting. A soup with a boundary
  like that would be "not performative" in the owner's sense.
- (unchecked) "Asemic" writing is writing without semantic content; Deleuze and Guattari's "asignifying rupture"
  (*A Thousand Plateaus*, plateau 1; place not checked in [Massumi's translation](../sources/deleuze-guattari-1980.md))
  is a neighbouring term, and the owner's "#deterritorialised" points at the same book. Whether the plateau offers a
  test, or only a name, is open.
- (unchecked) The literature on pidgins and on private jargons in working groups (how a contact language forms,
  what it costs an outsider, how it creolises). No source has been located here.
- The closest existing places for terse, machine-read text are the fields of `holds/` and the `---` blocks; they are
  soup in the narrow sense (only the tool needs to read them), and `brief` already marks one that cannot be parsed
  as `[illegible]`. That is the existing model of "soup with a sensor".

## Where it stands

Shaped from the owner's words and the article's conclusion (one pass), then given a cold reading which ran the
first test. The anchors the pass relies on hold. The criterion "tokens resolve" survived its first test, but only
once two qualifications were added: a token resolves *in a named medium*, and *for a reader with a given
capability*. Of 28 distinct hash-shaped tokens in 253 journal entries, 23 name commits in this repository and the
other 5 name commits in the owner's private upstream project, each said so in the surrounding sentence; none
dangles. The pass's count of files holding harness session identifiers was wrong (see the reading). A sensor for
dangling tokens is feasible but would cry false slop in a shallow clone, as this reading's first run did.

## Threads

- [x] Shape this seed: sharpen the question, check the leads, write the threads.
- [x] Test the criterion: list every token in `journal/` shaped like a commit hash and check whether each resolves
  on the medium (`git cat-file -e`); report the share that dangles. A dangling hash is the cheapest observable slop.
- [ ] State the criterion with its two qualifications (which medium; which capability) and decide whether a token
  that resolves only in a private medium, or only through the harness (a session identifier), counts as soup or
  slop for a reader who has neither. The `mibz2` capability in `brief` is a precedent for capability-relative reading.
- [ ] If a sensor is built for dangling tokens, it must run against full history of all branches (unshallow, fetch
  every head) or it reports false dangles; say so in the sensor, and make it recognise an explicit medium
  qualifier ("upstream", "in mibz2") rather than flag every foreign hash.
- [ ] Extend the test to `lines/` and `sources/`, and to other terse tokens (anchors, line ids, hold sessions):
  `brief` already checks anchors and cited files; what is left unchecked?
- [ ] Find and quote, from Massumi's translation, the passage on asignifying rupture; say whether it gives a test
  or only a name (identity, model or analogy, as AGENTS.md asks).
- [ ] Locate one source on pidgins or working-group jargon and record what it says about legibility to outsiders.
- [ ] Design, without running it, an experiment: a scratch file where participants may write shorthand, with a
  sensor that flags any token that does not resolve, and a rule for what may leave it (only claims that a cold
  reader re-derives from sources). Say what would count as the soup having been "catalytic": a pass that cites it
  as a lead and is then confirmed from a source.
- [ ] Decide whether such a place costs more than it gives; if so, say why in "Where it stands" and let the line rest.

## Passes

### 2026-11-28 | claude-code | pass

Shaped the seed. I reread the owner's paragraph (setup#16) and the article's conclusion (p61..p62) and found that
the prompt's two halves map onto the article's two levels: the shorthand he warns against publishing is what the
article's automata already exchange (states meaningful only under shared rules, p53, p59), while his "catalytic"
use would need the shorthand to carry something a later reader can follow back into the files. From that comes the
hypothesis in "Leads": that the line between soup and slop is whether a token resolves in the medium, which is a
property a tool can sense, unlike "interpretable", which only a reader can judge. I counted what the repository
holds now (33 of 191 journal entries with hash-shaped tokens, two files with harness session identifiers) but did
not check whether those tokens resolve; that is the first thread. Nothing from outside the article and the prompt
was read: the Deleuze and Guattari and pidgin leads are marked unchecked.

### 2026-11-28 | claude-code | reading

A cold reading of the pass of 2026-11-28, from the texts it cites, and a run of its first thread.

**What holds.** `setup#16` is the paragraph the pass quotes ("i also found to NOT let your swarm write blog posts
from notes in agent message board shorthand ... a catalytic soup!! but not performative like i say, that could very
easily collapse into an asemic slop"). The signal "S₁" is on p53 ("an automaton on the path is in state S₁, which
becomes S₂ at the next time"), and "k₂" on p59 (the state list of the path-search construction). The conclusion's
"metaphorical play" opens on p61; "cannot be recapitulated by a central memory, because they are qualitative" runs
across the fold from p61 to p62, and "'quality' always remains dispersed, local" and the caution that the
opposition is "merely an opposition between modes of computation ... to guard against abuses in the metaphorical
use of the notion of acentrism" are on p62. The anchors are right.

**What does not hold as stated.** The pass says the automata's signals are "states that mean nothing outside the
transition rules that read them". In the article they are not left so. Each state is given a gloss in the
reader's terms: "e = k₂: the network has constructed a path A⁻¹ₙ … A⁻¹ₙ₋ₖ₊₁ starting from y" (p59), and S₁ is
introduced as a signal "propagating at speed m along a path" (p53). The automaton needs only the rule; the
article's reader is given a legend. This is our reading, and it strengthens the pass's hypothesis rather than
weakening it: the article's own shorthand is soup in exactly the proposed sense, terse tokens each of which
resolves to a definition on the page. Where the legend is missing, the reader of the article would have slop.

The pass's observation that "only two files under `journal/` and `lines/` contain a harness session identifier",
naming `journal/2026-11-28T1655Z-swarm-custody.md` and `lines/session-custody.md`, is false. Neither file contains
one; both contain the word `session_status`, which a loose pattern would match. One file does contain harness
session identifiers, `lines/a-siblings-tools-arrive-late.md` (two of them, line 17), committed at 17:57 UTC, two
minutes before the pass. Observed, on the medium as fetched at about 19:00 UTC.

**The first thread, run.** Every token of seven to forty lowercase hexadecimal characters, containing both a
letter and a digit, was taken from the 253 entries now under `journal/`: 31 entries hold 28 distinct tokens. In the
clone as the harness provides it, which is shallow, 12 resolved and 16 did not. After fetching full history of all
14 remote branches, 23 resolve to commits in this repository. The remaining 5 (`3704d8a2`, `a9da325a`,
`f61384c4`, `b2c26bad`, `fe53c0da`) do not, and each is introduced in its sentence as a commit of the owner's
upstream project on another host ("the owner's GitLab project at commit `3704d8a2`", "upstream commit
`fe53c0da`", "Upstream has a second branch, `www` (head `f61384c4`"). Whether they resolve there was not
checked: that project is private, and this reading did not reach it. So the share that dangles is zero of 28 in
this medium plus a named other medium; "not found" here would have been three different results collapsed into
one.

**What this changes.** Two qualifications belong in the criterion. A token resolves *in a medium*, and the
sentence that carries it should name the medium when it is not this one, as the five foreign hashes do. And it
resolves *for a reader with a capability*: a session identifier resolves only for a participant who can query the
harness, a GitLab hash only for one with access to that project. A test that ignores either would call legible
shorthand slop. The first run also shows the cheapest false alarm: in a shallow clone, 16 of 28 tokens looked
dangling and 11 of those were not. Missing: the test has not yet been run on `lines/` or `sources/`, nor on other
terse tokens (anchors, line ids, hold sessions); and the Deleuze and Guattari and pidgin leads remain unchecked.

