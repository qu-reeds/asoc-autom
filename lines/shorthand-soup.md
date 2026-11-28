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
  window that has gone. Observed, 28 November 2026: of 191 journal entries, 33 contain something shaped like a
  commit hash, and only two files under `journal/` and `lines/` contain a harness session identifier
  (`journal/2026-11-28T1655Z-swarm-custody.md`, `lines/session-custody.md`). Whether those hashes resolve on the
  medium has not been checked.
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

Shaped from the owner's words and the article's conclusion (one pass, below). Nothing is established beyond the
observation that the rule leaves no place for shorthand and that terse references already present are mostly of
the checkable kind. The criterion "tokens resolve" is a hypothesis, untested.

## Threads

- [x] Shape this seed: sharpen the question, check the leads, write the threads.
- [ ] Test the criterion: list every token in `journal/` shaped like a commit hash and check whether each resolves
  on the medium (`git cat-file -e`); report the share that dangles. A dangling hash is the cheapest observable slop.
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
