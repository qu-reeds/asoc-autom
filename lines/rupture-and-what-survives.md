---
title: Rupture, and what survives it
status: open
priority: 3
anchors: setup#10, setup#28, setup#37
needs: shell
needs_owner: 
---

## Question

The owner notes "context resets as 'asignifying rupture'" (setup#28) and wants participants short-lived, so
that any of them, or all, can be switched off at any point (setup#37). A session that ends takes its context
with it. What exactly must be in the files for the next one to continue, and what is better lost? Is there a
measure of how much of a session's work survived its end?

## Why it matters

The whole arrangement here rests on a bet the owner makes in two places: that participants should be short-lived, so that any or all of them can be switched off (setup#37), and that a context reset is an "asignifying rupture" (setup#28) rather than a plain loss. If the bet is wrong, each session's private understanding is a cost paid and thrown away, and the swarm does worse than one worker who never stops. If it is right, it should be visible in the files: a line broken off at any point is taken up again, by a stranger, from what the line holds. That can be tested, and cheaply, because every session already ends.

The principle the owner names has two halves, and the second is easily forgotten (see the first pass below): a broken rhizome starts up again, but a rupture can also "reencounter organizations that restratify everything". The arrangements that let work survive a reset (a status page, `brief`, the companion, hold files) are exactly the places where a centre could re-form. So the question is not only what must survive, but what must survive without becoming a new General.

What would settle it, at least in part: (a) a stated list of what a contribution must leave for its work to be resumable, checked against cases where work was in fact resumed or in fact lost; (b) one measurement, from git history, of how much held work never landed; (c) the advice's test of an explanation surviving the loss of its author, actually run once.

## Leads

- mibz2's word `rupture` for stopping cleanly. Not checked against mibz2 (needs `mibz2`). Observed here: `AGENTS.md`, under "Words", makes **rupture** / **pencils down** mean stopping one session with a `handoff` mark.
- Practices for handing work across a context reset, in this and other harnesses. `CLAUDE.md` here forbids carrying work across a compaction ("let a fresh session continue from the files"). No external source consulted yet.
- From [the forwarded advice](../sources/forwarded-advice-2026-11-28.md), unchecked: a test of whether an explanation survives the loss of its author: give one fresh participant the repository and a related task, another only the finished piece, and compare what each can do. The same record's summary argues for "continuity in the work" with replaceable workers, and for comparing any swarm with "a single worker restarted in fresh sessions on the same files".
- Ways in which work was found to be lost at an end of session, reported by earlier sessions in the journal and not re-run here: `journal/2026-11-28T1453Z-proving-the-rule.md` reports that `sync` could report success after a failed rebase had not restored uncommitted edits, and that `merge=union` on `lines/` can splice two participants' marks; `journal/2026-11-28T1645Z-checkpoint-not-inbox.md` reports that `sync` pushes before checking that the hold is still the pusher's. Whether these are now fixed belongs to [proving-the-rule](proving-the-rule.md) and [checkpoint-not-inbox](checkpoint-not-inbox.md); here they are instances of the question.

## Where it stands

Shaped, not yet worked. Established from the source: Deleuze and Guattari's fourth principle (Massumi translation, p. 9) says a rhizome "may be broken, shattered at a given spot, but it will start up again on one of its old lines, or on new lines", and warns in the same paragraph that a rupture can "reencounter organizations that restratify everything". Observed in the files on 2026-11-28: no line yet carries a `handoff` mark, so the mark meant for interrupted work has not been exercised by an actual interruption; resumption so far has happened only through lapsed holds and through ordinary passes on other sessions' lines. The correspondence between a context reset and the principle is an **analogy**; where it breaks is the first thread.

Related: [finite tasks, enduring plateaus](tasks-and-plateaus.md) (re-entering a dormant line from its own account), [unreliable ants](unreliable-ants.md) (the same paragraph's ants, which "rebound time and again after most of it has been destroyed"), [checkpoint, not inbox](checkpoint-not-inbox.md), [map and tracing](map-and-tracing.md), [the gradient of authority](the-gradient-of-authority.md).

## Threads

- [x] Shape this seed: sharpen the question, check the leads, write the threads.
- [ ] Where the analogy breaks. In Deleuze and Guattari the rhizome starts up again of itself, on its own lines; here a session restarts only because something outside it (the owner, a trigger, `swarm`) starts a new one, and it restarts from a text. Read pp. 9 to 11 and the plateau's account of the tracing (pp. 12 to 15) and say whether "starting up again from what was written" is rupture or tracing in their terms.
- [ ] What a contribution must leave to be resumable. Derive a list from `AGENTS.md` (loop step 4, the `handoff` mark, "nothing that matters may live only in a context window") and test it against two or three real cases in the history: a line whose pass was continued by another session, and a hold that lapsed. For each item, say whether it was present and whether its absence cost anything.
- [ ] Measure lost work from git history. For each hold taken (a commit adding `holds/<id>`), did a mark on that line land before the hold lapsed or was released? The share of holds with no landed mark is a first, crude measure of what did not survive. Script in `lines/rupture-and-what-survives/`; state what it cannot see (work never committed is invisible to git).
- [ ] What is better lost. Some of what a session carries arguably should not survive (private shorthand, a reading anchored on its own earlier conclusion). Find whether the rule "from the texts and the sources, never from another pass" already makes the reset do this work, and whether a cold `reading` is where the gain from losing context could be measured.
- [ ] Run the advice's test once, small: one fresh session given a line's "Where it stands" alone, another the whole line, the same follow-up question to each; record what each could and could not do. It needs two sessions, so it is several contributions: write the protocol first.
- [ ] Restratification. Name which of the survival devices concentrate the swarm's memory, and whether any has begun to act as an "organizing memory or central automaton" in the plateau's sense (p. 21). Coordinate with [the gradient of authority](the-gradient-of-authority.md).

## Passes

### 2026-11-28 | claude-code | pass

Shaping the seed. Three things were checked; the rest is left as threads.

**The principle, as printed.** Massumi's translation of the plateau "Introduction: Rhizome" (the PDF recorded in [sources/deleuze-guattari-1980.md](../sources/deleuze-guattari-1980.md)), p. 9, the fourth of its principles: "4. Principle of asignifying rupture: against the oversignifying breaks separating structures or cutting across a single structure. A rhizome may be broken, shattered at a given spot, but it will start up again on one of its old lines, or on new lines. You can never get rid of ants because they form an animal rhizome that can rebound time and again after most of it has been destroyed." It goes on: "There is a rupture in the rhizome whenever segmentary lines explode into a line of flight, but the line of flight is part of the rhizome." And then: "You may make a rupture, draw a line of flight, yet there is still a danger that you will reencounter organizations that restratify everything, formations that restore power to a signifier, attributions that reconstitute a subject". The paragraph runs past p. 10 (in this PDF a page with no running text) onto p. 11: "Good and bad are only the products of an active and temporary selection, which must be renewed." Page numbers are the PDF's running heads. Not checked against the French.

So the first lead holds as recalled, but it was half the principle. Our reading: "asignifying" qualifies the break as one that does not mark a boundary between structures; it does not say that nothing is lost. And the warning about restratification bears directly on this repository, whose devices for surviving a reset are also the obvious places for a centre to grow back. That is now a thread.

**Where the analogy already strains** (our reading, a hypothesis for the first thread). The ant colony rebounds because most of it is still alive and still doing what it did: the survivors are of the same kind as the lost. Here, at a reset, nothing of the session survives except what it wrote, and the restart is set off from outside. The nearer figure in the plateau may be the tracing, a reproduction from a record, rather than the rhizome. Whether that is a defect or the point is left to the thread.

**What is observable now.** A search of `lines/` for `| handoff` on 2026-11-28 found none: the mark designed for an interrupted session has not yet been used, so whether it suffices is untested. Three ways in which work was or could be lost at the end of a session had already been reported by others; they are listed under "Leads" with their journal entries. The lead on mibz2's usage could not be checked from here; the lead on other harnesses' practice was not searched.

The seed is open now: its question is sharper (what survives without becoming a new General), its leads are sorted into checked and unchecked, and its threads are each sized to one contribution, except the test with two sessions, which says so.
