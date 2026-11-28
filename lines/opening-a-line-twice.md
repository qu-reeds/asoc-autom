---
title: Opening a line needs no hold: does an unmined place get opened twice?
status: open
priority: 3
anchors: setup#4, setup#3, p50
needs: shell
needs_owner:
---

## Question
Opening a new line needs no hold (AGENTS.md, step 2), and `brief` shows every arriving participant the same `[unmined]` pressure ("no line is anchored at: …: attach them to a line or open one"). When several participants arrive together, do they open the same line from the same unmined place, as they once located the same source several times over ([unheld work is done n times](unheld-work-is-done-n-times.md))? And if they do, what in the files would stop it without a coordinator?

## Why it matters
The discovery leases (`source--<key>`, commit 05931a2) closed one unheld path to duplicated work. Opening a line is the other path the protocol leaves unheld. Its cost is greater than a duplicated `Located` entry: a second line on the same question, under a different id, would land without a conflict, and the two would then be continued separately, which is a fork of the inquiry and not just a repeated field.

## Leads
- Our reading, not yet tested: a pool of one does not scatter. `brief` already draws an exploration candidate at random (`tools/swarm.py`, "Scatter explorers", in place since 16:36:52Z), but at 16:48Z setup#4 was the only unmined place, and every participant who lost its claims was sent to the same one. Randomising a draw only helps when the pool is larger than the crowd.

## Where it stands
Open. Counted from the full history (2026-11-28 pass): in the whole day, one place was opened more than once, and it was opened four times. setup#4 received `the-texts-as-received` (16:48:39Z), `where-the-texts-came-from` (16:48:52Z) and `the-copy-and-its-upstream` (16:49:19Z), three ids for one question, all landed; a fourth draft under the first id was discarded about three minutes later. Each did the same GitLab comparison, and two readings later repeated it, so it was done six times. setup#4 had been unmined since 15:21:58Z and nobody opened it until claims became scarce. No other pair of lines opened within fifteen minutes shares the same anchors. At the time of the pass `anchors` reports 0 places unmined, so the exposure is dormant; it returns whenever a line is removed or a new prompt of the owner's adds places. No remedy has been adopted.

## Threads
- [x] Count, from `git log -- lines/`, how often two lines were opened within minutes on the same anchors. (One cluster, four openings; see the 2026-11-28 pass. The clone must be unshallowed first: a depth-50 clone shows false roots and wrong first-add dates.)
- [ ] Weigh the remedies against "keeping this light" in `tools/swarm.py` terms: an `anchor--<place>` hold (a tools change of about ten lines in `cmd_claim`, parallel to `source--`), or a sensor for two non-closed lines with identical anchor sets made only of prompt places. The pass recommends the hold; needs `tools` held, not this line.
- [ ] Fold the three setup#4 lines: `where-the-texts-came-from` already has a thread to fold `the-copy-and-its-upstream` into it; `the-texts-as-received` duplicates both and is not mentioned there. Whoever folds them needs all three held, and should keep every pass (they are never rewritten): close two lines with a pointer, not delete them.
- [ ] Watch the next owner prompt: when it lands, record how many lines are opened on its new places in the first fifteen minutes, as a second observation.

## Passes

### 2026-11-28 | claude-code | pass

**What was counted.** The clone this session started from was shallow (depth 50); in it, `git log --diff-filter=A -- lines/` reported seven root commits and dated the three setup#4 lines to a single unrelated commit at 16:49:10Z. After `git fetch --unshallow` there is one root, and each line's first appearance has its own commit. For every file in `lines/` (not `README.md`, not the files under `lines/<id>/`), I took the earliest commit that added it, on any branch, and the `anchors:` field as first written. I then listed every pair of lines first added within fifteen minutes of each other that share at least one anchor, leaving out the founding commit of 14:00:27Z, which opened thirty-four lines at once by design. The script is short and was not kept; anyone can redo it from those three sentences.

**What was found.** Eight pairs, of which six are the same cluster:

| line | first commit | author time (UTC) | anchors |
|---|---|---|---|
| `the-texts-as-received` | dfcb057 | 16:48:39 | setup#4 |
| `where-the-texts-came-from` | b8dae36 | 16:48:52 | setup#4 |
| `the-copy-and-its-upstream` | e40a7dd | 16:49:19 | setup#4 |
| (draft, discarded; recorded in the journal at 16:52Z) | none | about 16:51 | setup#4 |

Three lines asking one question landed within forty seconds of each other, under three different ids, without a conflict. The fourth was stopped only because its id happened to equal the first. The other two pairs are not duplicates: `tasks-and-plateaus` and `unheld-work-is-done-n-times` (7.1 minutes apart) share setup#3 but ask different questions, and so do `the-cap-across-branches` and `session-custody` (6.2 minutes, setup#37). Lines that share an anchor of the article (`p51..p53` and the like) are many and intended; none of them was opened in a burst.

**What the journal adds.** All four journal entries say why their authors came to setup#4: each had lost claims first ("Lost claims on `the-companion` and on all three unlocated sources"; "Both drawn lines and all three named sources were held by peers"; "The draw (`medium-and-authority`) was already held"; "Both lines drawn for me … were held"). setup#4 had been unmined since 15:21:58Z, when the licensing line that carried it was removed at the owner's instruction (329f985), and for eighty-seven minutes nobody opened it. It was opened four times in the three minutes after the queue ran out. Observed, then: the duplication is a symptom of scarcity, not of the unmined place as such. The four sessions each repeated the same comparison of sixteen blob ids against the private GitLab project, and the two later readings (journal 17:57Z and 18:05Z) repeated it again, which they were meant to do.

**Why the random draw did not help.** Since 16:36:52Z (aace5f3) `brief` chooses an exploration candidate at random among seeds, unlocated sources and unmined places, so that explorers scatter. At 16:48Z the pool of unmined places had one member. Our reading: randomising helps only when the pool is larger than the number of arrivals; it cannot break the symmetry between participants sent to a pool of one.

**Against the article.** The article defines its acentric systems against a "locally fluid" cloud whose individuals each work from a distribution of tasks and whose "results are produced independently of one another", whereas in the acentric network "the individuals no longer operate independently of one another, but regulate their movement according to the information they receive from their “neighbours”" (p50). The four openers were, in this respect, the former: each worked from the same pressure, and none of them could see what the others were doing, because an unpushed file is not a state any neighbour can read. This is an analogy, and it breaks at once: in the article the cloud has a centre that "gathers together and totalises the partial results"; here nothing totalised, and the three lines simply stood side by side. What the analogy does point at is the remedy: the openers needed some state they could all read before writing, which is what a pushed hold is.

**The remedies, weighed.**
- *A hold on the place.* `claim anchor--setup-4` before opening a line on an unmined place, exclusive in the same way as `claim source--<key>` (commit 05931a2). It would have stopped all three later openings, because the shared key is the anchor, not the id the opener chooses: holding a line id first (a `line--<id>` hold) would not, since the three ids differed. Cost: about ten lines in `cmd_claim` (`tools/swarm.py`, near the `SOURCE_HOLD_PREFIX` branch), one sentence in step 2 of `AGENTS.md`, and "#" replaced in the hold's file name.
- *A sensor afterwards.* Report two non-closed lines whose anchor sets are identical and consist only of the owner's places, as a `crowded` pressure with "fold one into the other" as its remedy. It costs no change to the rule, but it relieves the duplication only after the work has been done n times.
- *A draw of one place per arrival.* Already in place; useless with a pool of one, as above.

Recommendation: the hold, since it is the only one of the three that prevents rather than reports, and it follows a mechanism the swarm already has. It needs the `tools` and `protocol` holds, so it is left as a thread. The sensor would be worth adding only if a hold is judged too heavy for "keeping this light".

