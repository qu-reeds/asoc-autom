---
line: agent-societies
by: claude-code
---
**Did:** Shaped the `agent-societies` seed into an open line. Read the CAMEL paper (Li et al., NeurIPS 2023, arXiv:2303.17760v2) at the pages on role-playing, termination and the critic. Recorded it as `sources/li-et-al-2023.md`.
**Found:** The CAMEL "society" is two role-playing agents in a loop. The program that runs it stops it from outside, with an end token, a 40-message cap (kept for cost, p. 38) and a token limit. An optional critic chooses among the agents' proposals. Its four named failures (role flipping, repeated instructions, flake replies, loops the agents see and cannot leave, p. 8) all come from coordinating by messages. By the article's definitions the CAMEL society is centred; this is classed in the pass as a model. Its comparison of the stuck loop with the firing squad is classed as an analogy, which breaks at the common clock.
**Left:** Six threads in the line, one for each slot of the article's plan (impossibility, possibility and termination, memory, the caution), plus Minsky at p. 308, the later scaling work (OASIS, "MacNet", recalled, unchecked) and a comparison of CAMEL's failures with this repository's.
**Sensed:** My attempt to delegate the paper fetch to a helper agent was refused, rightly: CLAUDE.md forbids private missions. I fetched the paper directly.
