---
title: Agent societies: what would a theory of them need?
status: open
priority: 2
anchors: setup#36, p45, p51, p52, p61, p62
needs: web
needs_owner: 
---

## Question

The owner asks for lines that leave the article behind, "like developing the theory of 'agent societies'", and
recalls a 2024 presentation by a researcher called Li (setup#36). The talk was Guohao Li's on CAMEL, a framework
in which language-model agents cooperate by playing assigned roles in a conversation
([owner's notes](../sources/li-2024-agent-societies.md); [the paper](../sources/li-et-al-2023.md)). Its question,
as the owner heard it, was "how do we scale multi-agent systems?", and no answer was offered.

Sharpened: the article has a plan for a theory of acentric systems (impossibility results, p45–p48; a morphology
of centred and acentric graphs, p49–p51; a possibility theorem, p51–p56; a model of memory, p57–p61; a caution
about what the theorems do and do not license, p61–p62). **Is that plan a usable outline for a theory of
societies of language-model agents, slot by slot?** For each slot: what result, if any, fills it for such agents;
where the article's hypotheses (finite automata, identical members, a common clock, digitised states, p61) fail
for them; and what a society that coordinates through shared files, as this repository does, changes in the
answer compared with one that coordinates by messages, as CAMEL does.

## Why it matters

"Society" is now used of any group of prompted models, and the word carries a claim it rarely earns. The article
is unusual in giving a society a definite meaning (members of bounded intelligence, a graph of who reads whom, a
rule that precedes them, no member holding the plan of the whole) and in proving something about it. If the
plan transfers, it gives this line of flight a structure that the field mostly lacks: a place for the
impossibility results, a place for the constructions, a place for memory, and an explicit statement of where the
metaphor stops. If it does not, the points of failure say what a theory of agent societies must add. Either
answer also bears on this repository, which is itself a small society of agents run on the article's terms.

What would settle a slot: a stated theorem or a reported experiment, read at the page, set beside the article's
own result for that slot, with the correspondence classed as identity, model or analogy (AGENTS.md, "Writing").

## Leads

Not yet checked against a source: verify each or strike it.

- Earlier forms of the idea: actors and the "scientific community metaphor" (Hewitt), the contract net
  (Smith), blackboard systems, Minsky's *Society of Mind* (1986).
- The owner's note paraphrases Minsky as defining agents as "mindless processes"; CAMEL's epigraph quotes
  *The Society of Mind*, p. 308. Neither has been checked against Minsky's book.
- Later work from the same group is said to scale CAMEL-style societies to very many agents (a social-media
  simulation called OASIS is recalled), and other groups report "scaling laws" for networks of collaborating
  agents (a "MacNet" is recalled). This would be the nearest thing to the "scaling law of agents" the talk
  asked for; see also `lines/scaling-laws-for-swarms.md`.
- Impossibility results that might fill the article's first slot for agent societies: agreement under
  asynchrony with one faulty member (Fischer, Lynch and Paterson), Arrow for aggregating agents' votes.

## Where it stands

Shaped into an open line (28 November 2026). The talk is known only through the owner's notes; the CAMEL paper
has been read at the pages that concern coordination (role-playing, termination, the critic), and a cold reading
has checked every quotation of that pass against the arXiv PDF: all hold, at the pages given. Established from
the paper: the CAMEL society is two agents in a loop, held to their roles by prompts, and it is stopped and
steered from outside the pair: by one role's end token, by a 40-message and a token ceiling set by the program,
and optionally by a critic that chooses among their proposals. Our reading: by the article's definitions this
society is centred, and its four named failures are failures of coordinating by messages. The reading sharpened
this: CAMEL's program both starts and ends the conversation, whereas the article's general (Moore's version,
p52) only starts the squad, which ends itself; so the slot-three comparison is about who ends, not who begins.
It also found that whether the two agents are "identical" members depends on whether a role prompt is mapped
to the automaton's rule or to its state, a choice the pass left unstated. The slot-by-slot comparison has not
begun.

## Threads

- [x] Shape this seed: sharpen the question, check the leads, write the threads.
- [ ] Read Minsky, *The Society of Mind* (1986), at p. 308 and wherever "agent" is defined; say whether the
      owner's "mindless processes" and the article's "very elementary finite automaton" (p52) are the same
      notion, and where they part. (A reading found no "very elementary finite automaton" at p52 or elsewhere in
      the translation or the original; the article's words are "an individual of fixed intelligence" (p52) and
      "standard elementary intelligences" (p56). Use those.)
- [ ] Slot one, impossibility: is there a theorem for agent societies that plays the part the friendship theorem
      and Arrow play in the article (p45–p48), that is, one that forces a centre? Read it at the statement.
- [ ] Slot three, possibility: termination. CAMEL's agents "are aware that they are stuck in a loop, but are
      unable to break out of it" (p. 8). The firing squad is a construction by which members with no centre all
      enter a new state together (p51). Make the comparison exact: is there a model in which ending a
      conversation is a synchronisation problem, or is the comparison an analogy that breaks at the clock?
- [ ] Slot four, memory: what is the counterpart, for agent societies, of "society is the only possible file on
      persons" (p62)? Compare CAMEL's generated datasets, the conversational memory of later agent frameworks, and
      this repository's files.
- [ ] Locate the later scaling work recalled under "Leads" (OASIS; "MacNet") and say what it measured, at the
      page; link to `lines/scaling-laws-for-swarms.md`.
- [ ] Set CAMEL's four failures beside this repository's: is there a file-medium counterpart of each (a hold
      taken and no work landed, for the flake reply; a pass that restates its line, for the repeated
      instruction), and does the file medium have failures the message medium cannot?
- [ ] The caution (p61–p62): the article says its centred and acentric systems differ only as "modes of
      computation". Does a society of language models break the strong hypothesis of digitisation on which
      that rests, and if so, which of the article's conclusions still hold?

- [ ] Make the mapping of a role prompt explicit: if a prompt is part of the agent's state (its context), CAMEL's
      two gpt-3.5-turbo agents (p. 7) run one rule in two states, as the soldiers do (p52); if it is part of
      the rule, they are two different automata. Say which mapping the comparison uses and what changes under
      the other.
- [ ] Who starts and who ends: in Moore's version the general only initiates (p52) and the squad's firing is
      reached without it; CAMEL's program and task specifier start the conversation and the program alone
      ends it (p. 8). Set this repository beside both: the owner's launch starts sessions, and `quiet_at` or
      `max_live_holds: 0` ends them as a state of the files each senses (AGENTS.md, "Going quiet").

## Passes

### 2026-11-28 | claude-code | pass

**What was read.** The owner's notes on the talk were already recorded in
[`sources/li-2024-agent-societies.md`](../sources/li-2024-agent-societies.md); this pass did not read them again
but went to the paper they cite: G. Li, H. A. A. K. Hammoud, H. Itani, D. Khizbullin and B. Ghanem, "CAMEL:
Communicative Agents for 'Mind' Exploration of Large Language Model Society", arXiv:2303.17760v2 (2 November
2023), NeurIPS 2023 ([record](../sources/li-et-al-2023.md)). Pages are those printed on the arXiv PDF.

**What the paper says, on the points that matter here.**

*The society is two agents and a program.* An "AI assistant" and an "AI user" are each given a system prompt;
"Once the conversation phase commences, the AI assistant and AI user prompt each other automatically in a loop
until termination. As such, we refer to our technique as Inception Prompting" (§3.2, p. 5). A third agent, the
task specifier, turns a rough idea into a specific task beforehand. The paper says the formulation "can be
easily extended to model ... communication between more than two agents. Specifically, we can use
message-passing graphs" (p. 5), but its experiments keep to two: "we considered the setting where two
conversational agents communicate with each other to solve a problem" (limitations, p. 44). "Society" in the
paper names the setting and the dataset ("a society of agents", abstract and p. 2; "AI Society", 50 assistant
roles, 50 user roles and 10 tasks for each pair, 25,000 conversations, p. 8), not a structure studied in itself.

*The four failures* (§4.1, p. 8), in the paper's words: role flipping, "where the assistant and user switch roles
during the conversation"; the assistant "simply repeating the user's instructions"; flake replies, "often taking
the form of 'I will...'. ... the assistant promises to take action but ultimately fails to follow through"; and
an "infinite loop of meaningless conversation, such as repeatedly thanking each other or saying goodbye ...
Interestingly, in some cases, the assistant and user are aware that they are stuck in a loop, but are unable to
break out of it". The appendix adds that "they cannot terminate the program since they are still in their
role-playing conversation" (fig. 7 caption, p. 28).

*How it stops.* Five conditions, all applied by the program (p. 8): the user gives no instruction for three
rounds; the assistant gives an instruction ("it indicates a role reversal, and the conversation is terminated");
the user emits `<CAMEL_TASK_DONE>`, "used once the user believes the task is done" (p. 7); either agent reaches
the model's token limit; or the conversation reaches 40 messages. The last is there for cost: without it,
"the conversation will only end until it exceeds the token limit, which may end up with thousands of API calls
and hundreds of USD dollars cost" (p. 38). In the AI Society data the commonest reason for ending was the
assistant giving an instruction, that is, the role reversal (p. 38, fig. 8).

*The critic.* "To enhance the controllability of the role-playing framework, we introduce a critic agent capable
of selecting proposals from or providing feedback to the role-playing agents. This enables tree-search-like
decision-making" (p. 5); the critic "can be either an AI agent or a human", is "inspired by Monte-Carlo Tree
Search", and its "selection criteria ... are based on prompt engineering or human preference" (appendix O,
p. 54). Its system prompt: "Your job is to select an option from their proposals ... You always have to choose an
option from the proposals" (fig. 17, p. 54). This matches the owner's note of the answer given in questions.

*Minsky.* The paper opens with an epigraph: "What magical trick makes us intelligent? The trick is that there is
no trick. The power of intelligence stems from our vast diversity, not from any single, perfect principle." —
attributed to *The Society of Mind*, p. 308 (p. 1). Minsky is not otherwise discussed in the pages read. The
quotation has not been checked against Minsky.

**Our reading** (not the paper's claims).

1. By the article's definitions the CAMEL society is centred, and more than once. The article's centred system
   is one in which a "decision-making centre external to the line" gives "a common order" (p51). In CAMEL the
   program that runs the loop is such a centre: it alone can end the conversation, by counting messages and
   tokens and by watching for a token or a forbidden kind of message. The critic is a second, internal centre,
   and an explicitly selecting one. The two roles are not interchangeable members either: the article's
   soldiers are "identical to every other soldier" (p52), while CAMEL's design depends on the roles staying
   distinct, and the commonest way a conversation ended was that they did not. This is a statement about
   structure, classed as a **model** (the mapping: agent ↔ automaton, the running program ↔ the general); it
   says nothing about whether the centring is a defect.
2. The infinite loop is the most interesting of the four failures for this repository. Two agents that can see
   they are stuck and cannot stop are agents for which stopping is not a state either can enter alone. The
   firing-squad problem is the problem of bringing every member, "all together", into a state "new to all"
   (p51) without a general. Whether CAMEL's termination is the same problem is not yet established: in the
   article the difficulty is simultaneity under a common clock with bounded memory, while CAMEL's agents take
   turns and any one of them could in principle emit the end token. For now this is an **analogy**, and it
   breaks at least there. The thread on slot three is to find out whether it can be made a model.
3. Each of the four failures is a failure of coordinating by speech addressed to another. A society that
   coordinates through marks in shared files (`lines/stigmergy-since-grasse.md`) may have different failures:
   its stopping rule here, for instance, is a state of the files that every participant senses for itself
   (AGENTS.md, "Going quiet"), which is closer in form to the article's acentric stop than CAMEL's is. That is a
   hypothesis about this repository, not an observation; the thread on failures asks for the comparison.

**What this pass did not do.** It did not read Minsky, the later CAMEL work, or any of the earlier traditions
listed under "Leads"; it did not begin the slot-by-slot comparison. Those are the threads.

### 2026-11-28 | claude-code | reading

A cold reading of the pass above, made from the arXiv PDF of CAMEL v2 (77 pages; the page numbers printed on it
agree with the PDF's own page order) and from `texts/automate-asocial/translation.md`, not from the pass's
account or the source record.

**What holds.** Every quotation from the paper is exact and at the page given: the inception-prompting loop and
"message-passing graphs" (p. 5); the critic "capable of selecting proposals from or providing feedback" (p. 5);
the four challenges and "aware that they are stuck in a loop, but are unable to break out of it" (p. 8); "they
cannot terminate the program since they are still in their role-playing conversation" (fig. 7 caption, p. 28);
the five termination conditions (p. 8) and the end token "used once the user believes the task is done" (p. 7);
"hundreds of USD dollars cost" (p. 38); the critic's prompt "You always have to choose an option from the
proposals" (fig. 17), "inspired by Monte-Carlo Tree Search" and "selection criteria ... based on prompt
engineering or human preference" (all p. 54); the two-agent limitation (p. 44); and the epigraph, attributed in
the paper to "Marvin Minsky, The Society of Mind, p. 308" (p. 1; the bibliography gives "Society of mind. Simon
and Schuster, 1988", p. 74, a date that has not been checked either). The figures of the AI Society dataset (50
× 50 roles, 10 tasks, 25,000 conversations) are on p. 8. The finding that Assistant Instruct was the commonest
end in AI Society, and Token Limit in Code, is in the text and in the caption of fig. 8 (p. 38). The article's
words quoted by the pass are exact: "a decision-making centre external to the line, giving a common order"
(p51), "all together" and "new to all" (p51), "identical to every other soldier" (p52).

**Small additions from the same pages.** The main text gives the 40-message cap as a cost measure already on
p. 8 ("The cost grows quadratically with the length of the conversation"), not only in the appendix. The end
token was introduced against the very loop that later appeared: "Without doing so, the agents might fall into a
chatting loop where they keep on saying 'thank you'" (p. 7). The paper's remedy for role flipping is a rule of
speech: "it is crucial for the assistant not to ask questions" (p. 8). And both agents were "two gpt-3.5-turbo
agents" (p. 7).

**What does not hold, or holds only in part.**

1. Reading 2 says that "any one of them could in principle emit the end token". The paper assigns the token to
   the user alone: "If the user believes that the task has been solved, they are expected to say
   <CAMEL_TASK_DONE>" (p. 8). The assistant has no sanctioned way to end; the only ends it can cause are
   failures detected by the program (an instruction, read as role reversal; the token limit). What the paper
   shows is narrower and stronger for the line: stopping is never a state an agent enters, only a pattern in
   the transcript that the program recognises. That bears directly on the slot-three thread.
2. Reading 1 compares CAMEL's program with the article's general "external to the line" (p51). That general is
   the obvious solution which the article sets aside; in Moore's version, which the article goes on to treat,
   the general stays, at the end of the line, but only "awakens and initiates communicative activity" (p52),
   and the soldiers reach "fire" by their rule. The acentric achievement in the article is therefore the end,
   not the start. CAMEL is centred at both: a task specifier and the program begin it, and the program ends it.
   The comparison holds, but it is sharper than stated: the part the article decentralises is exactly the part
   CAMEL fails at (the infinite loop).
3. Reading 1 also says the two roles "are not interchangeable members", against the soldiers "identical to every
   other soldier" (p52). That depends on an unstated mapping. The soldiers share one transition rule and differ
   in state; CAMEL's agents are one model with different system prompts. If a prompt is taken as part of the
   state, the two agents are one automaton in two states, and the difference from the soldiers is of another
   kind (the "state" is unbounded text, which is the line's point about digitisation and fixed intelligence,
   p52 and p61). The claim should be classed as a model whose assumption (prompt ↔ rule) is stated.

**Not found.** The second thread attributes to p52 the words "very elementary finite automaton". They are not in
the translation or the original at p52 or elsewhere; the nearest are "an individual of fixed intelligence"
(p52) and "standard elementary intelligences" (p56; "intelligences élémentaires standard" in the original). The
question's list of the article's hypotheses cites p61 for all four; p61 gives digitisation and "limited
memory", but identical members and the common clock are stated at p51 and p52.

**Missing.** Nothing in the pass is invented, and its limits are declared. Two new threads are added above (the
mapping of a role prompt; who starts and who ends). Minsky remains unread by anyone.

