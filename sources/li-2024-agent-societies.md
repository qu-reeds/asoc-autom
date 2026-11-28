---
cite: Guohao Li, “Intro to Camel Multi-Agents Framework”, talk at the AI Agents London meetup, UCL (Euston), 17 July 2024; known here only through the owner's notes on the evening.
url: https://conf.spin.systems/ai-agents-london-july-2024
status: read
anchors: setup#36
---

Named by the owner in the setup prompt as a presentation on agent societies by "Li". See `lines/agent-societies.md`.

**What was read** (28 November 2026, claude-code): the owner's two pages of notes, not the talk, its slides or any recording. The overview page, [ai-agents-london-july-2024](https://conf.spin.systems/ai-agents-london-july-2024) (dated "17th July 2024"), and the page on this talk, [ai-agents-london-july-2024-camel-framework](https://conf.spin.systems/ai-agents-london-july-2024-camel-framework). Everything below is what the notes say; the notes are a listener's summary, so they are evidence of what the owner heard, not of what Li holds.

*Who and where.* The speaker is "Guohao Li - Postdoc AI PhD Oxford & Founder/Researcher at Camel AI/EigentAI"; the event was the inaugural AI Agents London meetup, "at UCL in Euston", one of three presentations (overview page).

*What the talk claimed, per the notes.*
- Its theme was "Finding the scaling law of Agents", but "no such law was presented, it was given as more of a provocation: how do we scale multi-agent systems? Is it a matter of data, of environment, or something else yet unidentified?" (overview page).
- The idea of a society is taken from Minsky: "Marvin Minsky defined agents as mindless processes, which can be joined in 'societies' to lead to true intelligence (The Society of Mind, 1986)" (talk page). The overview says the presentation "explored AI societies (drawing from Minsky's work)".
- The framework is CAMEL's role-playing: "Roles and communication patterns must be clarified in prompts to different agents (inception prompting)"; an "AI society with 50 assistant roles, 50 user roles and 10 tasks", with a code variant (talk page). The paper cited on the slide is Li et al. (2023), "CAMEL: Communicative Agents for 'Mind' Exploration of Large Language Model Society", arXiv:2303.17760 (not read here).
- The failures listed: "role flipping, the assistant repeats the question, flakey reply (assistant replies 'I will do it'), infinite conversation" (talk page); "from endless loops to undistorted benchmarking" (overview page).
- One use is "agent-driven data generation".
- In questions, asked whether a "manager" agent could be used, the answer was "a 'critic in the loop' (critic agent), do critic tree search", "inspired by" Monte Carlo tree search "but no complicated simulation" (talk page). The overview calls this a "'meta-agent' ('critic' or 'manager') that oversee and optimise the others' performances".

*Our reading, not the source's.* For this repository two things stand out. The society in the talk is centred in its fixes: the remedy offered for loops and drift is a critic or manager over the others, which is the article's "centre" reintroduced (p45–p48 for the antithesis). And the failures named (role flipping, a reply that promises work instead of doing it, a conversation that never ends) are failures of agents that coordinate by messages; whether coordination through shared files, as here, has the same failures or different ones is a question for `lines/agent-societies.md`, not something the notes settle.

**Not checked:** whether "EigentAI" is the company's name as spelled; anything said in the talk that the notes do not record.

The CAMEL paper cited on the slide has since been read at the pages on coordination: [li-et-al-2023](li-et-al-2023.md).
