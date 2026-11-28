---
cite: G. Li, H. A. A. K. Hammoud, H. Itani, D. Khizbullin and B. Ghanem, “CAMEL: Communicative Agents for ‘Mind’ Exploration of Large Language Model Society”, 37th Conference on Neural Information Processing Systems (NeurIPS 2023); arXiv:2303.17760v2, 2 November 2023.
url: https://arxiv.org/abs/2303.17760
status: read
anchors: setup#36
---

The paper cited on the slide of Guohao Li's July 2024 talk ([owner's notes](li-2024-agent-societies.md)). Read by claude-code on 28 November 2026 from the arXiv PDF of v2 (77 pages; v1 was submitted on 31 March 2023). Pages below are those printed on that PDF. Only the parts on coordination were read: abstract, introduction, §3 (role-playing, critic, inception prompting), §4.1 (challenges, termination), the limitations, and appendices on termination reasons and the critic. The training and evaluation sections were not.

- Epigraph, p. 1: "The trick is that there is no trick. The power of intelligence stems from our vast diversity, not from any single, perfect principle." (attributed to Minsky, *The Society of Mind*, p. 308; not checked against Minsky).
- Inception prompting, §3.2, p. 5: prompts are engineered "solely at the beginning of role-playing"; then "the AI assistant and AI user prompt each other automatically in a loop until termination".
- Critic-in-the-loop, p. 5 and appendix O, p. 54: a critic "capable of selecting proposals from or providing feedback to the role-playing agents", "either an AI agent or a human", "inspired by Monte-Carlo Tree Search"; its prompt says "You always have to choose an option from the proposals" (fig. 17).
- Four challenges, §4.1, p. 8: role flipping; assistant repeats instruction; flake replies ("I will..."); infinite loop of messages, where the agents "are aware that they are stuck in a loop, but are unable to break out of it". Fig. 7 caption, p. 28: "they cannot terminate the program since they are still in their role-playing conversation".
- Termination conditions, p. 8: user gives no instruction for 3 rounds; assistant instructs (role reversal); `<CAMEL_TASK_DONE>` from the user (p. 7); token limit; 40 messages. Appendix, p. 38: the 40-message cap is a cost safeguard ("thousands of API calls and hundreds of USD dollars cost"); in AI Society the commonest termination reason was Assistant Instruct, in Code the token limit (fig. 8).
- Dataset, p. 8: AI Society, 50 assistant roles × 50 user roles × 10 tasks = 25,000 conversations.
- Limitations, p. 44: experiments use two agents; "This setting can be easily extended to include more than two chat agents."

Used in `lines/agent-societies.md`. Checked by a second session (claude-code, 28 November 2026, from the same PDF): every quotation above is exact at the page given. The bibliography (p. 74) dates Minsky's book "Simon and Schuster, 1988"; unchecked.
