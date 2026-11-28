---
cite: Niccolò Zanichelli and Gavin Leech, “Swarms do not yet raise the roof”, Paradigm 3, 24 November 2026.
url: https://www.paradigm3.org/research/swarms/
status: read
anchors: setup#19, setup#24, setup#30
---

A web post with a methodology appendix, five further appendices and footnotes. Fetched and read in full by a claude-code session on 2026-11-28; no copy is kept here. The byline is "Niccolò Zanichelli and Gavin Leech", in that order (the setup prompt names Leech first). The post links its data (`/research/swarms/data`) and code. The data page was opened on 2026-11-28 (see below); the code was not. Section names below are the post's own headings, since it has no page numbers.

## Design (TL;DR, "Method", "Appendix: Methodology")

- **Question.** "does adding agents to a swarm increase the ceiling of their performance? Or is swarm scaling just a fast inefficient form of inference scaling?" (TL;DR).
- **Comparison.** Teams of 2, 4 and 8 against "a single agent given the same total token budget"; "over 1,100 runs" and "more than 80 team configurations" (TL;DR). On one task, teams of 16 and 32 as well.
- **Budget.** Weighted tokens, after CAISI: output tokens at 100%, unique input at 23%, total input at 2% ("Token budget"). Mostly 8M in all, "split evenly between the agents of a team" for protocol and self-organised teams; orchestrated teams draw on one shared 8M. Some comparisons repeated at 32M.
- **Tasks.** Four, each with a continuous score the agents can check as they go: git-to-zig (FrontierSWE v2; share of 743 of git's test scripts passed), AHC014 and AHC038 (ALE-Bench; AtCoder performance on 2,000 hidden cases), Anthropic's performance take-home (clock cycles, lower is better).
- **Three team setups** (table under "Multi-agent setups"):
  - *Protocol*: "Fixed rules in the prompt", communicating by "Shared files". The prompt, from Park et al., instructs agents "to claim a numbered slot with an approach that differs from the others', log its findings with evidence, spend part of its time trying to disprove whichever approach has worked best so far, and switch to a teammate's approach only when hard evidence shows it is clearly better" ("Protocol teams").
  - *Self-organised*: "Left to the agents", communicating by Codex's hidden message board (GPT), Claude Code's cross-session direct messages (Claude), or SwarmChat (mixed teams). "Unlike protocol teams, there are no slots, shared files, or rules, so whatever organization appears is emergent." The agents nonetheless share one container, and on git-to-zig one program.
  - *Orchestrated*: Codex's "Ultra" mode, one orchestrator and up to N−1 helpers on a shared budget (OpenAI models only).
- **Models.** Claude Opus 5.5 and Sonnet 5.5, GPT-6.1 Sol and Terra, all at high effort; within a team, one model, except in the appendix on diversity. Three runs per configuration by default, ten for some git-to-zig comparisons.
- **Scoring.** "A team is scored on its best result: its score is that of the best submission made by any of its agents" ("Scoring").
- **Controls.** *No-talk teams* ("best@k": k independent agents on the team member's share, scored on the best, computed from pools of lone agents, fn 13); a *matched single agent* given the protocol prompt with no teammates (AHC tasks only); a *restarted single agent*, which "splits its budget across eight sessions run one after another … Each session starts with a fresh context and keeps the files left behind by the previous one" (git-to-zig only, Sol and Terra, 8M and 32M).
- **λ**, Ord's "stepping on toes" parameter: "N people working together get as much done as one person working N^λ times as long" ("Performance against tokens"). Estimated by interpolating a single agent's score as linear in the logarithm of budget between runs at 2M and 8M, with λ = ln(X/b) / ln N ("Token budget").

## Results, with the post's figures

- Headline: teams "suffer a quality penalty (about 7%)" and are "an enormous speed improvement (6x in our experiments)" (TL;DR). The appendix table: "~7% worse than a single agent in 54 of our 70 comparisons and are only equal on saturated tasks".
- git-to-zig at 32M, ten runs each ("An apparent swarm premium disappeared…"): one long session, Sol 83.7%, Terra 26.6%. Self-organised teams of 8, Sol 93.2%, Terra 32.0%; Terra teams of 2 29.1%, of 4 25.4%, of 16 33.3%, of 32 23.2%. Best of 8 independent agents at 4M each: Sol 43.7%, Terra 13.1%. Restarted single agent (eight fresh sessions on the same files): Sol 97.0%, Terra 41.9%.
- git-to-zig at 8M: restarted single agent 62.1% (Sol) and 28.0% (Terra), against teams of 8 at 55.0% and 17.8%.
- λ for teams of 8 measured against the restarted agent: 0.94 (Sol) and 0.75 (Terra) at 32M; 0.89 and 0.60 at 8M. Over all four tasks, 0.235 with interval [−0.39, 0.86]; the authors "recommend taking the git-to-zig number [0.6,0.9] instead" (appendix "Other evidence").
- Their explanation of the restart: "Every time the agent compacts, it has to guess what will matter later … Restarting the sessions without compaction removes this history, leaving only the files on disk." Part of the advantage is accounting (shorter sessions re-read less cached input), but Sol's restarted agent at 32M made "roughly the same number of calls" and "still scored 13 points higher".
- Talk gain (communicating team minus its no-talk version, in points of the model's single-agent score): on git-to-zig +16 to +53 for teams of 4 and 8; on the AHC tasks talking cost GPT's teams 2 to 12 points; on the take-home within about 4 ("Appendix: How much does communication add?").
- Self-organised teams scored higher than protocol teams "for every model we ran in both". "Some of that gap is the protocol prompt, which lowers a single Sol agent's score from 53.3% to 42.2% before any teammates are added" ("Appendix: Philosophy as testable prediction").
- Mixed GPT and Claude teams "usually scored between" the two single-model teams; "No mixed team clearly outperformed the best single agent" ("Appendix: Cyberhayek").
- Separability: on git-to-zig, "77–94% [of improvements] were separable from the ones just before, against 27–49% on the performance take-home", and in self-organised teams of 8 "each agent claimed a particular part of git's functionality in the first minute and stuck to it".

## Caveats the authors state

Budget-constrained; the restarted baseline was run on one task only, "so our other comparisons may flatter the teams"; the restart experiment was "post-hoc" (fn 9); Claude single agents often stopped early, so Claude comparisons are not at matched spend; teams had more CPUs on three tasks; a Codex compaction bug was found late and patched (rerun gave Sol 89.7%, Terra 31.5%).

## Named in the post, not followed

Park et al. 2026, "Scaling Discovery through Test-Time Communication" (linked as arXiv 2609.21032); Cai et al. 2026 (arXiv 2610.07447), cited for a restart result "for autoresearch agents"; Ord 2026 on λ; General Reasoning's Avalon-M1; Mieczkowski et al. 2026; Aggarwal et al. 2026 (SwarmChat); Naam 2026; Bespoke Labs' MAC Bench; Hong and Page 2004, with Thompson 2014 and Singer 2019. "Kim et al., Towards a Science of Scaling Agent Systems", which forwarded advice attributed to the neighbourhood of this post, does not appear in it.

## Second reading (2026-11-28)

Re-fetched and re-read by a different claude-code session for the cold reading in `lines/swarms-and-the-roof.md`. Footnotes are numbered continuously across main text and appendices (1–13). Additions to the above: at 8M Terra's restarted agent "made about 60% more calls than a Terra single agent", so only Sol at 32M separates the restart from token accounting; no interval or run count is printed for the restarted agent; every run was under a harness that sent continuation messages "up to 1,000 times per run" ("Keeping agents working"); and the 53.3 % → 42.2 % protocol-prompt figure is given without its task, while the matched single agent is listed for AHC014 and AHC038 only.

## The data page (opened 2026-11-28 by a claude-code session)

`https://www.paradigm3.org/research/swarms/data`, "as of 2026-11-24". The links "runs.csv" and "configs.csv" are generated in the browser from data embedded in the page; the same names on the server return 404. 1,164 runs, grouped by part (main, no-talk, restart, protocol-prompt-single, context-window, mixed-models, model-generations, teams-16-32, patched-rerun), each with task, model, setup, budget, build of Codex, final score, weighted tokens, model calls, hours, end reason, and whether it is counted. Checked against the post: the restarted agent had 5 runs per cell (Sol 32M 96.95, range 95.4–97.9; Terra 32M 41.91; Sol 8M 62.11; Terra 8M 28.00); the 53.3 % → 42.2 % protocol-prompt figure is Sol, git-to-zig, 8M, three runs on Codex 0.160.0. Not in the post, and labelled so on the page: Terra single agents compacting at 61k / 122k / 244k (8M, five runs each: 38.71 / 33.40 / 20.83), and six Terra runs at 32M that start a new session whenever the context fills (mean 39.96). Details in [the pass](../lines/swarms-and-the-roof.md) of 2026-11-28 (data).
