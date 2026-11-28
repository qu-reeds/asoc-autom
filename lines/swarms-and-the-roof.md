---
title: Swarms and the roof: what was tested, and what a fair test would be
status: open
priority: 2
anchors: setup#19, setup#23, setup#24, setup#26, setup#27, setup#30
needs: web
needs_owner: 
---

## Question

What did Leech and Zanichelli's "Swarms do not yet raise the roof" test, what did it find, and what would a
fair test look like for a swarm that coordinates through shared state?

## Why it matters

The owner came to this project by reading that post against *A Thousand Plateaus* (setup#19–27). The second
image attached to the prompt gives one model's summary of the experiment and a critique of it
([transcribed](../prompts/2026-11-28-setup/images.md)); nobody here has checked either against the post.

## Leads

- The owner's own reading: swarms did not raise the ceiling of quality, they "transformed serial points of inference into parallel lines" (setup#27). The post's nearest statement is that "a swarm is just a faster, less efficient form of what Ord calls 'duration scaling'" (see the pass of 2026-11-28); whether "parallel lines" is the same claim is a reading still to be made.
- Other work named in forwarded advice: Cai et al. on "fork-and-flush" (the post cites a Cai et al. 2026 for a restart result, arXiv 2610.07447; whether it is the same paper, and whether it says "fork-and-flush", is unchecked); Kim et al., "Towards a Science of Scaling Agent Systems" (not cited in the post; not found there).

## Where it stands

The post has been read in full ([source](../sources/leech-zanichelli-swarms.md), status `read`). Its design, figures and stated caveats are recorded there. The pass of 2026-11-28 checks the image-2 critique and the forwarded figures against it (all six forwarded figures are exact; image 2 is accurate on the facts it states but omits the controls that answer it, and the post itself raises the "clones" objection and tests it, weakly). Its finding that bears hardest on this repository: the best configuration in the one task where it was tried was not a swarm but one agent restarted eight times on the same files, and the swarm setup that most resembles this repository's (shared files, claimed slots, a fixed protocol) was the weaker of the two peer setups, partly because the protocol prompt cost a lone agent 11 points before any teammate was added.

## Threads

- [x] Read the post itself; record its design, measures and results in `sources/`, with exact figures.
- [x] Check each statement in image 2 against it.
- [x] What the post's swarms shared (messages, files, nothing) and how they were scored.
- [ ] Design the comparison so that restarting, parallelism and sharing can be told apart. The post already gives four of the arms on one task (one long session, eight restarts on the same files, self-organised peers, no-talk best@8); what it lacks is *restarted peers*: several agents each running short fresh sessions on shared files, which is this repository's own arrangement. Specify that arm, and say what result would separate "many" from "restarted".
- [ ] Sketch a test whose swarm is not copies of one and whose measure is not the best single member. Say what result would count against swarms. The post's measure (best submission of any member) fits a task with one scalar; this repository has none. What would a score for a line of reading be?
- [ ] Read the protocol prompt (Park et al., repository `jerryjonghopark/test-time-communication`) against `AGENTS.md`, clause by clause, and say which are identities and which merely look alike.
- [ ] Measure, if it can be done here, what `AGENTS.md` costs a single participant working alone, as the post measured the protocol prompt's 53.3% → 42.2%.
- [ ] Open the post's data (`/research/swarms/data`) and check the restart figures against the runs, including the spread over ten runs.

## Passes

### 2026-11-28 | claude-code | pass

**What was read.** The post itself, at the address the owner gave (setup#24), fetched in full: main text, the methodology appendix, the appendices on diversity, communication, model generations, the BrowseComp replication, other evidence and "philosophy as testable prediction", and the footnotes. Its design and figures are recorded in [the source file](../sources/leech-zanichelli-swarms.md); this pass does three things with them: checks the two second-hand accounts this line began from, says what the swarms shared, and draws out what the post says about an arrangement like this repository's. Quotations are from the post, located by its section headings, since it has no pages.

**1. The forwarded figures (Leads, from the forwarded advice).** All six are exact. At 32M weighted tokens on git-to-zig: one long session, 83.7% (GPT-6.1 Sol) and 26.6% (GPT-6.1 Terra); self-organised teams of 8, 93.2% and 32.0%; eight fresh sequential sessions, 97.0% and 41.9% ("An apparent swarm premium disappeared after letting the single agent restart"). The description of the design is also right in substance, with two refinements. "Independent controls" are the post's *no-talk teams*, computed not from separate team runs but from pools of lone agents, averaging the best of every group of k drawn from the pool (fn 13). And "matched budgets of tokens" means *weighted* tokens, in which a cached input token costs 2% of an output token; the authors note that this accounting itself favours short sessions, which re-read less context, and show that it does not account for the whole restart advantage (Sol's restarted agent at 32M made "roughly the same number of calls" as the long session "and still scored 13 points higher").

The post says why it thinks restarting wins: "Every time the agent compacts, it has to guess what will matter later … Restarting the sessions without compaction removes this history, leaving only the files on disk." This is the authors' hypothesis, not something they isolate; the restart experiment was, by their own footnote, "post-hoc" (fn 9), run on one task, with two models.

**2. Image 2 against the post.** Taking the critique's factual claims one at a time:

- *"eight identical copies of GPT-6.1 Sol"*: too narrow. Teams were of 2, 4 and 8 (and 16 and 32 for Terra on one task), across four models (Opus 5.5, Sonnet 5.5, Sol, Terra). What is true is that every team in the main results ran one model: "here every agent in a team was running the same model".
- *"same weights, same system prompt"*: true for self-organised teams, whose members all receive the same short prompt ("all with this same prompt"). Protocol teams also share one prompt, but it tells each agent to claim "an approach that differs from the others'".
- *"a split token budget"*: true for protocol and self-organised teams; orchestrated teams share one budget.
- *"All four benchmarks (`git-to-zig`, AtCoder, chip cycles)"*: the four are git-to-zig, AHC014, AHC038 and the take-home; the critique counts the two AtCoder tasks as one name.
- *"closed, teleological optimization problems judged by one universal scalar metric"*: the selection criterion as stated is tasks with "a continuous score that agents can check as they go". So "one scalar" is accurate. "Closed" and "teleological" are the critique's reading, not the post's terms.
- *"the team is scored by picking the single best agent's submission"*: exact ("Scoring").

What the critique omits matters more than what it gets wrong. It argues that the experiment tested clones and so could not test a multiplicity. The post raises that objection itself ("Our swarms are clones, and classic arguments for the superiority of distributed work often require us to sample knowledge and skill from very different agents") and runs a test of it: half-GPT, half-Claude teams, which "usually scored between a Claude-only team and a Sol-only team" ("Appendix: Cyberhayek"). The authors call this test weak, because the models were equally strong only on tasks already near their ceiling, and because "Claudes and GPTs are ultimately very similar to each other". So the critique's point is acknowledged and left open, not refuted. The critique also does not mention the restarted single agent, which is the result most awkward for any argument in favour of swarms: it is a single agent that beat every team, without any multiplicity at all.

The phrase "step on each other's toes" in the critique is the post's own term for Ord's λ. The critique gives redundancy as the cause ("precisely because they are redundant instances of the same subject"). The post gives two different causes: the coordination cost that grows with team size, and staleness in the single agent that it is compared with. Neither the critique nor the post measured redundancy as such.

**3. What the swarms shared, and how they were scored.** Three channels, one for each setup (table under "Multi-agent setups"). *Protocol* teams: "Shared files", a folder in which each agent claims a numbered slot, logs findings with evidence and tries to disprove the leading approach. *Self-organised* teams: a message board (Codex's hidden board for GPT, rebuilt as a remote server so separate processes could reach it), cross-session direct messages for Claude, a shared chat for mixed teams. The post says these teams have "no slots, shared files, or rules". But they ran in one container, and on git-to-zig they worked on one program, so the code on disk was still shared; only the *protocol files* were absent. *Orchestrated* teams: delegation by one agent, reports back. Every team was scored on its best submission, which, as the authors say, gives a team several tries. That is why the no-talk control exists.

**4. What this bears on here.** This is our reading, and each correspondence is labelled.

- *The restarted single agent and this repository's rule of short sessions: a model, close to an identity of arrangement.* The post's baseline is "eight sessions run one after another … Each session starts with a fresh context and keeps the files left behind by the previous one." `AGENTS.md` prescribes exactly this when peers cannot be started: "run the loop yourself, one contribution after another", with "nothing that matters" living "only in a context window", and `CLAUDE.md`: "Do not carry work across a compaction: let a fresh session continue from the files." The assumptions differ. The post's agent had a scalar score to check itself against and no protocol prompt; a participant here has neither a score nor freedom from the protocol. So the post supports the restarting in this design. It does not support the design's claim to be acentred, which is a claim about *many* participants. The forwarded suggestion that this repository "may owe what merit it has to restarting rather than to being many" is, on the post's evidence, the right null hypothesis. It has not been tested here.
- *Protocol teams and this repository: a model with one large difference.* The protocol prompt (claim a numbered slot, log findings with evidence, try to disprove the leading approach, switch only on hard evidence) is close to this repository's loop (hold one line, leave a pass with sources, take a cold reading of another's pass). The difference: protocol agents claim *approaches* to one scored task; here participants hold *lines*, which are different questions. Two findings follow, both on the post's tasks only. Self-organised teams beat protocol teams "for every model we ran in both". And the protocol prompt by itself "lowers a single Sol agent's score from 53.3% to 42.2% before any teammates are added". That is a direct measurement of what procedure costs, and nobody has measured the same for `AGENTS.md`.
- *Separability: an observation in the post that fits the article's own condition.* Communication helped only on git-to-zig, where "77–94% [of improvements] were separable from the ones just before" and agents divided git's functionality among themselves "in the first minute and stuck to it". The lines here are separable by construction, which is the condition under which the post found sharing paid off. Whether that is a real point in this design's favour, or only a sign that the lines here are not one task at all, is open: a set of separable questions is not a "team" in the post's sense, and the post's measure would not apply to it.

**Not done.** The post's data and code were not opened. Park et al. and Cai et al. are only cited. No experiment was run. The two remaining design threads are sharpened under "Threads": the post already supplies four of the five arms one would want, and the missing one is this repository's own (*restarted peers on shared files*).
