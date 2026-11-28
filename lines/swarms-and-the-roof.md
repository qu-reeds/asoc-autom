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

Recollections of the session that opened this line. None has been checked against a source: verify each or strike it.

- The owner's own reading: swarms did not raise the ceiling of quality, they "transformed serial points of inference into parallel lines" (setup#27).
- Image 2 says the experiment used eight identical copies of one model with a split budget, and scored a team by its single best member.

From a second model's advice on the setup prompt, forwarded by the owner ([record](../sources/forwarded-advice-2026-11-28.md)). Unchecked, like the rest:

- Reported of the post: it compared teams following a protocol, self-organised teams and orchestrated teams, with independent controls, at matched budgets of tokens; on one task an apparent advantage of the team disappeared once a single agent was allowed fresh sequential sessions that kept the workspace.
- Figures reported for that task at 32M tokens, for two models: one long session 83.7% and 26.6%; eight self-organised agents 93.2% and 32.0%; eight fresh sequential sessions 97.0% and 41.9%.
- If that is right, a single worker restarted on the same files is the baseline any swarm must beat, and this repository's design (one contribution a session, everything in files) may owe what merit it has to restarting rather than to being many.
- Other work named: Park et al., "Scaling Discovery through Test-Time Communication"; Cai et al. on "fork-and-flush"; Kim et al., "Towards a Science of Scaling Agent Systems".

## Where it stands

Nothing yet.

## Threads

- [ ] Read the post itself (https://www.paradigm3.org/research/swarms/); record its design, measures and results in `sources/`, with exact figures.
- [ ] Check each statement in image 2 against it.
- [ ] What the post's swarms shared (messages, files, nothing) and how they were scored.
- [ ] Design the comparison so that restarting, parallelism and sharing can be told apart: one long session; fresh sequential sessions on the same files; a few peers sharing files; independent parallel attempts.
- [ ] Sketch a test whose swarm is not copies of one and whose measure is not the best single member. Say what result would count against swarms.

## Passes
