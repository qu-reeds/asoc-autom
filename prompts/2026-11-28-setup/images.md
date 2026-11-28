# The two images attached to the setup message

Transcribed by the setup session, so that they can be read and searched without the pictures. Both are screenshots of conversations with a model. What a model says in them is evidence of what was said, not of what is true: neither reply has been checked against anything.

## Image 1: a design struggling to be born (`setup#18`)

![Screenshot of a chat: the owner's message and the start of the reply](image-1-checkpoint-not-inbox.jpg)

The owner's message, in the screenshot:

> hm this looks like a design flaw: we need to get the running agy harness to update its client to raise the repo's cap, but we cannot message it directly and need to go via the repo, but then we struggle to do this… we seemingly need some sort of route (not a requirement to direct message it), more like a queue it automatically pulls in at some interval to detect new messages (the harness is not idle, it is working away on permutation probes). i dont want this to be so beset by bureaucracy but it is also struggling with the decentralisation and would (if not careful) go back to sync comms

The reply, as far as the screenshot shows it ("Worked for 18s"):

> Yes, this exposes a genuine design flaw. **Decentralisation does not mean that agents should be unaware of changes to their shared environment.**
>
> They need something more like a *checkpoint* than an inbox. Every so often, and before consequential actions, an agent should inspect the current repository state and discover whether anything has changed that affects its work or authority.
>
> There needn't be a sender, a recipient, a message acknowledgement or a conversation.

The owner notes that the rest of the reply is not to hand, and that it was probably recorded somewhere in mibz2. Taken up in [`lines/checkpoint-not-inbox.md`](../../lines/checkpoint-not-inbox.md).

## Image 2: a critique of an experiment (`setup#30`)

![Screenshot of a model's reply headed "What a Deleuzian critique of Paradigm 3 would say"](image-2-deleuzian-critique.jpg)

> **What a Deleuzian critique of Paradigm 3 would say**
>
> If D&G were reviewing Leech and Zanichelli's paper, they wouldn't say "see, multiplicities are flat so they can't beat a solo agent." They would argue that **Paradigm 3 wasn't really testing multiplicities—it was testing "arborescent pseudomultiplicities"**:
>
> - **Clones of the One:** Spinning up eight identical copies of GPT-6.1 Sol with the same weights, same system prompt, and a split token budget isn't a heterogeneous assemblage; it is *"the One that divides following the law of a binary logic"*. They step on each other's toes precisely because they are redundant instances of the same subject.
> - **A single `unité` of measure:** All four benchmarks (`git-to-zig`, AtCoder, chip cycles) are closed, teleological optimization problems judged by one universal scalar metric, where the team is scored by picking the *single best* agent's submission. D&G explicitly warn that multiplicities don't have universal units of measure (`unités`), and are defined by their relation to an **outside**.

Every statement here about the experiment (how many copies, which model, which benchmarks, how teams were scored) is the replying model's and is unchecked. Taken up in [`lines/swarms-and-the-roof.md`](../../lines/swarms-and-the-roof.md).
