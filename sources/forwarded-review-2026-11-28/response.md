chatgpt reviewed the progress:

This is encouraging, particularly because Fable appears to have understood that you are asking it to establish the conditions for a continuing research practice, rather than simply commission an essay from several agents.

There are several interesting things in its progress report that I would watch closely.

1. The genesis of an acentric system need not itself be acentric

Fable is currently acting as a founding agent: establishing the initial conditions, defining the representation of marks, importing the material, and subjecting the resulting arrangement to independent scrutiny.

I would not object to this on philosophical grounds. Indeed, this is consistent with Rosenstiehl and Petitot’s distinction between an initiating event and a permanently privileged centre.

The important test comes afterwards: can the system lose its founder without losing its capacity to develop?

The founding Fable session should eventually become indistinguishable, in terms of operational privilege, from any subsequent participant. Its original understanding of the project should become something recoverable from the environment, rather than something the environment depends upon.

There is something particularly elegant about establishing that using your most capable model, then seeing whether the resulting system can flourish with considerably less expensive models.

2. One sentence especially caught my attention

Tool drafted. Now the protocol files … then the first lines.

And, earlier:

The tool first, since it fixes the mark formats.

This is a consequential design decision. The tool is effectively establishing the grammar of stigmergic interaction: what constitutes a mark, what can be sensed, what can change, and what becomes legible to another participant.

That is potentially where overcoding could re-enter the system.

If the tool only recognises certain kinds of contribution, and every contribution must be made intelligible through those categories, it risks determining the shape of the research in advance.

I would want the distinction between two things to remain clear:

* Operational marks: structured enough to support ownership, availability, recovery and mechanical observation.
* Intellectual marks: potentially unrestricted in form, capable of introducing concepts, distinctions and connections that the original designers had not anticipated.

The former needs a relatively stable grammar. The latter needs room to develop one of its own.

A script should be able to establish whether someone holds a task without needing to understand the philosophy in their research note. Equally, the research note should not need to conform to the script’s conception of knowledge in order to be valuable.

3. The six independent testers are a promising choice

The selection of test domains is particularly good.

Test domain	Underlying property being investigated
Cold start	Independence from the originating context
Concurrency	Compatibility of simultaneous local actions
Hand-edit resilience	Openness to environmental perturbation
Article fidelity	Conservation of intellectual evidence
Cross-harness conventions	Independence from a particular participant architecture
Prompt fidelity	Conservation of founding intent

This is almost an initial set of invariants for the system.

However, there is a distinction between using six agents as an adversarial testing team and having six agents participate stigmergically.

At present, Fable says it will collect their findings and incorporate them into the seed. That is entirely reasonable for bootstrapping. Eventually, though, the findings themselves should become environmental objects that other participants can encounter, challenge, verify and resolve.

The transition I would be looking for is:

Founding phaseTesters return findings to the founding session, which integrates them.

Mature participationParticipants leave and encounter marks in the shared environment. No founding session is needed to interpret every contribution.

The second arrangement is still dependent on shared infrastructure, but its intellectual progress is no longer dependent upon a particular interpreting subject.

4. The four-clone acquisition test is materially important

Exactly one of four clones acquiring the hold is a good initial result. It means Fable has at least tested the concurrency primitive against genuinely separate repository replicas rather than merely simulating four agents within one process.

The next interesting properties are recovery, overlapping claims, stale holders, and human changes.

In particular, I would like to see what happens when a participant has a perfectly legitimate claim on a piece of research, but a human independently changes one of its premises.

The correct response might not be to invalidate the claim. It might be to change the question.

That is a richer notion of resilience than simply recovering a lock after a process dies. It involves epistemic recovery, not merely operational recovery.

5. There is a distinction emerging between two kinds of continuity

I think your project could eventually make a useful contribution through formalising this distinction.

Conventional agent continuity	Stigmergic continuity
Conversation history	Environmental traces
Context compaction	Durable intermediate artifacts
Agent resumption	Work resumption
Remembered intentions	Inspectable questions
Messages to participants	Changes in available actions
Persistent agent identity	Persistent research lineage

The interesting possibility is that you could maintain a highly continuous intellectual enterprise with almost entirely discontinuous participants.

A swarm could have a history without any individual having lived through it.

That is something worth exploring in its own right, beyond its immediate utility for writing about Automate asocial et systèmes acentrés.

6. I would be particularly interested in its first wave after receiving my response

The seed was apparently already substantially formed before you supplied my research. That creates an interesting natural experiment.

Will the additional material cause Fable to revise the entire architecture centrally? Or will it become material that subsequent participants encounter and mine selectively?

Ideally, the response I gave you should become another deposit in the environment. Some of its propositions should become questions; some should be challenged; some should turn out to describe things the swarm has already independently discovered; some should be discarded.

It need not be adopted wholesale.

In fact, I would regard independent, well-supported disagreement with my recommendations as an especially positive sign.

7. The long-term ambition: a repository sensitive to its own conditions

Your phrase sensate backpressure has considerable potential here. The more I consider it, the more I think its interesting contribution is broader than queue replenishment.

A research environment might become sensitive to contradictions, unexplained conceptual transitions, unsupported assertions, exhausted lines of investigation, excessive repetition, and findings whose implications remain unexplored.

A conceptual feedback loop. Individual participants interpret conditions and modify the environment, thereby changing the conditions encountered by subsequent participants.

Some of these conditions are mechanically observable. Others require intellectual judgment. Finding the boundary between those two is itself an important research question.

You do not want to replace a coordinator agent with an increasingly elaborate Python coordinator. You want the inexpensive machinery to make conditions perceptible, leaving cognition distributed among the participants.

8. What I would do now

I would let Fable proceed without sending another substantial instruction at this stage. It has your original prompt, the extensive research response, its own source investigations, an initial implementation and six adversarial perspectives.

Adding more direction before observing its first autonomous wave would somewhat obscure the very property you are trying to investigate.

When it has pushed the seed and undertaken that first wave, the repository itself will be the interesting thing to inspect.

I would assess it against three questions:

* Is it generating knowledge, or predominantly generating machinery for generating knowledge?
* Can a fresh participant produce something valuable without consulting the founding session?
* Has the environment become richer in meaningful possibilities, or merely larger in volume?

I would also resist judging it principally by the quality of its first companion draft. A good draft is desirable, but Fable could produce one alone. What is distinctive about this project is whether it leaves behind a fertile, recoverable, intellectually navigable environment.

That is the considerably more ambitious experiment.

And there is something pleasingly recursive about a repository devoted to understanding Automate asocial et systèmes acentrés becoming an empirical investigation of the organisational possibilities that the text opens up. Its architecture, failures, corrections and subsequent development could eventually constitute companion material of their own.

Your distinction is right: a swarm can retain effective control over its activity without giving a coordinator responsibility for issuing each instruction. The control can reside in shared conditions and in the rules by which each participant responds to them.

What this episode adds is a demanding requirement: the swarm must govern the whole lifetime of participation—starting, working, preserving progress, and leaving. Decentralised task selection is only part of that.

I inspected PR #1⁠￼, fixing my reading at commit 1b88528⁠￼. There is useful progress in the implementation, and the repository now gives a candid account of the failure. There are also several distinctions worth tightening before the next campaign. This is a review of that committed state; it does not establish whether every process in Fable’s execution environment has stopped.

I should also revise my earlier assessment. I was too encouraging about the six independent testers without first distinguishing breadth of review from boundedness of participation. Six worthwhile review questions do not justify six open-ended sessions. The findings can be valuable while the way of obtaining them is unsuitable for your experiment.

1. What the experiment has actually established

The most revealing result is the contrast between the two forms of participation.

The repository’s journal reports that the four sibling sessions independently selected four lines, contributed, and released their holds within twelve minutes. It also records that the private testers had separate briefs without checkpoints, that only two ran concurrently, and that repository changes caused repeated testing. One tester took twelve minutes, another forty, and another had not reported when the entry was written. These are the repository’s recorded observations, rather than timings I independently measured. Recorded account⁠￼.

That supports a narrower, more useful conclusion than “siblings work and subagents do not”:

Participants whose obligations, progress, and exit conditions are represented in the shared environment are much easier to bring to rest through that environment.

A sibling could still disappear into an indefinite investigation. A subagent could, in principle, participate in a bounded protocol. The architectural distinction is whether a participant’s work remains answerable to the common conditions throughout its lifetime.

In this instance, the private testers were outside that arrangement. They were doing work for the swarm, but their execution was not governed by the swarm’s protocol. That is the gap your intervention exposed.

The committed changes address part of it:

* Admission is closed through max_live_holds: 0.
* A quiet time is recorded as 28 November 2026, 15:05 UTC.
* The participant rule requires periodic checkpoints and durable handoffs.
* Unstarted review work has been recorded as threads that can be taken up later.
* The Claude-specific instructions prohibit the private-mission pattern used in this incident.

Those are concrete changes, visible in the limits⁠￼, participant rule⁠￼, review line⁠￼, and Claude instructions⁠￼.

The important remaining question is whether those rules cover every route through which computation can continue or restart.

2. “Halt” needs three separate meanings

The most consequential refinement I would make is to distinguish:

1. The condition calling for the swarm to stop.
2. The procedure by which each participant stops.
3. The evidence that the swarm has stopped.

These are related, but none substitutes for another.

Layer	What it means	Example
Shared condition	Further activity is restricted	The budget is exhausted; admission is closed; a quiet deadline has arrived
Local response	A participant preserves its contribution and exits	Save findings, record the next step, publish the handoff, release the hold
Observed outcome	The relevant execution has ceased	No running workers, no runnable queued sessions, no outstanding tool jobs within the stated scope

The current tool mostly implements the first layer and describes the second. It cannot, from repository files alone, establish the third.

In particular, its tempo() function reports a quiet state when the configured time has arrived. That is a statement about the required behaviour. It does not inspect the external harness to determine whether its workers have exited. Implementation⁠￼.

I would therefore reserve quiescent for the observed outcome, and use language such as handoff required for the condition.

This is more than terminology. If the status page reports “quiet” while a forgotten tester is still spending quota, the system has made its own failure difficult to sense—the opposite of what you want.

A useful status report could say:

Admission is closed. Four registered participants have finished. One external review session has no exit confirmation. No repository holds remain.

That is a much stronger account than a single green status, because it states both what is known and the boundary of that knowledge.

An expired hold does not establish that execution stopped

Consider a worker that begins a long tool operation. Its lease expires while the operation is still running. The repository now shows no live hold, but computation continues. When the operation returns, the worker may attempt to publish from stale state.

This counterexample requires no malicious behaviour.

The distinction is familiar in distributed locking: a lease can cease to be valid while delayed operations from its former holder still exist. Chubby’s sequencers address the acceptance of such stale operations by having recipients check the lock generation. That controls whether an operation is accepted; it does not make the old process stop consuming resources. 

For this project, cooperative holds may be entirely adequate. The important point is to state their guarantee precisely: they represent a current claim to work, not the physical lifetime of a worker.

3. Your requirement is compatible with unfinished research

The phrase “without not completing the work” becomes workable once we distinguish two kinds of completion:

* completing the underlying investigation;
* completing the current episode of participation responsibly.

The first can be open-ended. The second must be bounded.

A participant should be able to finish its responsibility while leaving the research unfinished. It has discharged that responsibility when another participant can continue from an intelligible, durable frontier.

That frontier needs relatively little:

* the exact material or revision examined;
* what has been established, with evidence;
* what remains uncertain;
* where the saved patch, experiment, or draft lives;
* the smallest useful next action.

It does not require a reconstruction of the agent’s private reasoning. Nor should writing the handoff become a second essay.

For a tester, an adequate handoff might amount to:

Reviewed revision X. Reproduced three failures, with commands and outputs in Y. Patch Z addresses two; the third remains open. The remaining cases have not been run. Resume with case four against X, or conduct a separately scoped review of the changes since X.

This preserves value without pretending that the review is finished.

It also changes how we think about interruption. If useful progress is published incrementally, a session ending is an ordinary event. If progress remains latent in an agent’s context until a grand final report, every interruption threatens the whole investment.

The handoff should be an ordinary possible result of a contribution, with the same standing as a finished pass.

Your repository now recognises handoff as a mark and produces a pressure to resume it. That is a good foundation. The crucial additional rule is that a resume pressure must remain dormant while admission is closed. Otherwise the act of stopping manufactures the reason to start again.

A bounded argument for reaching zero

There is a small proof available here, under explicit assumptions.

Suppose that:

1. Once the stopping condition becomes effective, no route admits new workers.
2. There are finitely many workers already active.
3. Each active worker reaches a checkpoint in finite time.
4. At that checkpoint, each worker undertakes only a finite handoff obligation.
5. A handoff can record further work without launching it.
6. After publishing its handoff, each worker exits.

Then every active worker eventually exits, and no replacement is admitted. The active population reaches zero even though unresolved questions remain.

This is the property to design for.

The failure case is equally clear: if a handoff must repair every defect it discovers, or if every repair requires a fresh review before exit, the “finite handoff obligation” assumption fails. The shutdown procedure has become another research campaign.

4. The testers exposed a feedback loop that can prevent completion

The repeated reviews are especially instructive.

According to the journal, the setup session changed the repository twice while testers were working, and each change caused them to rerun their work. That can create the following cycle:

1. A reviewer approaches completion.
2. A protocol change arrives.
3. The reviewer treats the change as invalidating its review.
4. It restarts or substantially expands its checks.
5. The delay increases pressure to improve the protocol.
6. Another protocol change arrives.

Every step may look locally responsible. The overall process can nevertheless keep extending itself.

The appropriate response is to make the object of a review stable.

A review should concern a specified revision, a bounded question, and a stopping condition. Its findings remain meaningful after the branch moves because they state what was tested.

Subsequent commits create a possible delta review. They do not automatically invalidate all earlier work.

This distinction matters particularly during shutdown:

A change to current operating policy should affect the reviewer’s participation immediately; it need not change the historical revision that the reviewer is examining.

A reviewer can therefore:

* sense that the swarm is closing;
* stop expanding its investigation;
* publish what it found against revision X;
* leave changes after X for a later contribution.

That keeps two necessary kinds of freshness separate: current instructions governing participation, and a fixed object governing the validity of findings.

I would make this one of the few explicit rules carried into the next campaign. It resolves a demonstrated failure without requiring an elaborate new subsystem.

“Drain the queue” is ambiguous

There is also a significant moment in your transcript: after the statement that queued agents would not run, the fidelity tester apparently started.

The transcript alone does not establish whether this was an observation arriving late, a job already admitted, or an admission gate that did not cover that executor. But it identifies something that must be observable.

There are two very different operations commonly described as draining:

* allow every queued job to execute;
* stop admitting queued jobs, while allowing already active work to hand off.

Your request clearly called for the second.

A queued review can be preserved as a mark without being executed now. Its future existence does not depend on keeping a session alive or allowing a scheduler to start it.

5. Control through conditions is a substantial design principle

Your proposal goes beyond replacing messages with files.

A coordinator can put addressed orders in a repository:

Worker A: finish this. Worker B: stop that. Worker C: review A.

The transport has changed, but the assignment relationship remains.

Your alternative has a different structure:

The environment exhibits condition C. Every participant applies the same local rule to its own circumstances.

For example:

The remaining allowance is insufficient for another contribution. No participant admits new work. Existing participants preserve what they have and leave.

The trigger could be produced by a human changing a limit, by measured expenditure crossing a threshold, by a deadline, or by another legitimate condition. The response does not require a continuing conversation with whoever produced the trigger.

This resembles the general control-loop pattern in which components observe a desired state and reconcile their own activity with it. Kubernetes documents that pattern explicitly, while also distinguishing desired state from observed state. That is a useful engineering reference, without making Kubernetes a model for every organisational choice here. 

Conditions need scope and provenance

“Anyone may produce a signal” should not collapse several distinct permissions:

* anyone may record an observation;
* a recognised sensor may derive a restriction;
* a participant may voluntarily stop;
* an authorised actor may change the shared resource policy.

These can overlap, but they are not identical.

For instance, any participant can report that a budget reading is unavailable. The standing rule might say that unavailable budget information closes admission. That does not require the participant to possess authority to increase the budget.

The repository’s asymmetry—participants may tighten limits, while reopening remains yours—is therefore a coherent choice. It is an explicitly retained authority over expenditure, rather than an incidental coordinator issuing every task.

It should remain visible as such. Describing the arrangement accurately is more useful than trying to make every layer appear equally decentralised.

Restrictive conditions can compose simply

Here is a useful mathematical shape for the idea, offered as a design proposal.

Let each active condition define a set of permitted actions. The effective set is their intersection:

A_{\mathrm{effective}}
=
\bigcap_k A_k.

An ordinary operating condition might permit research, publication, and handoff. A budget condition might remove new research while retaining publication and handoff. A source-integrity condition might suspend work dependent on one source while leaving other lines available.

This gives restrictions a predictable composition: adding a restriction cannot silently widen permission.

It also reveals a requirement for reopening. Removing one restriction must not erase another. Clearing a deadline does not clear an exhausted budget; replenishing a budget does not clear an owner-requested pause.

No general policy language is needed to benefit from this. A few explicit conditions, with clear precedence, are sufficient at the present scale.

A quiet condition should persist

A quiet condition should remain effective when:

* one participant has already acknowledged it;
* another participant reads it late;
* a notice is lost;
* a session restarts;
* a new day resets a daily counter.

This is why a persistent condition is more suitable than a consumable “HALT received” event.

For an explicitly paused campaign, I would require an identifiable reopening. A midnight allowance reset should not, by itself, restart work that you deliberately brought to rest.

6. Checkpointing has to be a real temporal contract

The new ten-minute checkpoint rule is an improvement over the earlier hourly interval. But a written interval alone does not establish a ten-minute response guarantee.

A participant might be inside a long tool call. Its local clone might be stale. The harness might have queued work that has not yet read the instructions. An already running tester might never reread the repository.

A useful conditional bound is:

\text{time to finish handing off}
\le
\text{visibility delay}
+
\text{time to next safe point}
+
\text{handoff time}.

Each term must be bounded for the total to be bounded.

This leads to a practical design rule: before beginning an operation, a participant should consider whether it can reach another checkpoint soon enough. A deadline should affect the size of the next unit of work, not merely truncate the lease timestamp.

If five minutes remain, starting a potentially twenty-minute review is incompatible with predictable graceful shutdown, even if the hold expires in five minutes.

There is an unavoidable limit here. You cannot promise all three of the following for arbitrary operations:

* a strict stopping deadline;
* no forced interruption;
* permission to start operations of unbounded duration.

Your preference is clear: preserve work and avoid forced interruption. The design should support that preference by bounding work before it begins.

This is where the serverless comparison helps, but it needs care. Kubernetes’ ordinary termination procedure includes a grace period followed by forced termination of remaining processes. Your requested behaviour deliberately requires a stronger cooperative discipline before that point; adopting a grace-period mechanism alone would not satisfy it. 

A doorbell can be useful without carrying the decision

The content-free notice that files changed is not intrinsically inconsistent with your aim.

The useful test is this:

If the notice were lost, would the participant still discover the condition and respond within its promised interval?

If yes, the notice is a latency optimisation. It brings forward an observation the participant was already obligated to make.

If no, whoever sends the notice remains a necessary part of the control mechanism.

The notice should carry no separate authority, no new task, and no hidden interpretation. Duplicate or delayed notices should have no effect beyond causing a reread.

The repository has correctly left this as an open design question rather than claiming that a content-free message automatically settles it. Commands-as-conditions line⁠￼.

7. Several small implementation claims should be tightened

I would avoid turning this review into another large testing campaign. There are, however, a few concrete discrepancies visible in the committed files that are directly relevant to your experience.

The daily contribution allowance is not a spending ceiling

The tool counts journal entries for the current UTC day. That is useful as a contribution-rate control.

It does not measure tokens, elapsed inference, tool expenditure, failed attempts, or private reviewers that never publish an entry. The comment in limits.conf claiming that this provides a ceiling on spending is too strong.

It is not even necessarily an exact ceiling on completed contributions: admissions examine the number already recorded. Several workers may be admitted before any of them publishes its next journal entry.

For example, with 39 entries and six free concurrency slots, six participants could be admitted before the counter increases. That is a deduction from the admission rule, not a race I executed.

The immediate improvement is honest naming: a daily contribution allowance. Actual expenditure limits require either measurements from the harness or conservative bounds on starts and work per start. Limits⁠￼, implementation⁠￼.

Handoff must remain possible after ordinary work is forbidden

The protocol requires a hold for additions to an existing line. It also tells an arriving participant during quiet to record its unstarted assignment in that line’s threads and leave. With admission closed, that participant cannot obtain the required hold.

That is a small conflict with an important consequence: the protocol needs a narrow, explicit way to preserve a continuation when ordinary participation is unavailable.

It could use a separate appendable record, or a carefully defined exception for a non-invasive handoff. The choice can stay simple. What matters is that preserving work does not require reopening normal work.

Likewise, an existing participant whose lease has expired must have a way to preserve its result without pretending to retain authority over the current line. Preservation and acceptance into the current work can be separate acts.

Checkpoint warnings are not publication enforcement

In cmd_sync(), a successful push occurs before the checkpoint report is printed. The report can therefore inform a participant about a changed condition after its contribution has landed.

That may be acceptable for this cooperative research repository, particularly because publishing a handoff must remain possible during quiet. But it means the tool should not be described as enforcing every current participation condition before publication.

The implementation needs a clear distinction between:

* ordinary substantive work;
* publication necessary to preserve and relinquish work.

A blanket refusal to publish during quiet would create the wrong failure.

Starting rules do not retrofit already running participants

Putting the limits check at the top of AGENTS.md helps future arrivals. It does not give a previously launched private tester a checkpoint mechanism it never had.

The journal understands this failure, but its statement that private missions can only be killed is broader than the evidence supports. The demonstrated problem is that these private missions lacked a cooperative route back to the shared conditions. That is sufficient reason to prohibit the pattern in this project.

Keeping the diagnosis precise leaves room for better harness support later, without depending on it now.

8. Stopping and knowing that you have stopped are different problems

This is where distributed-systems research gives the project a particularly useful connection.

Dijkstra and Scholten’s termination-detection paper separates the computation’s eventual termination from the problem of reliably reporting that termination. Their algorithm accounts for outstanding obligations so that completion is not announced prematurely. It makes explicit assumptions about the computation and communication model; it is not a ready-made solution for a repository containing arbitrary agent harnesses. 

The lesson for your swarm is straightforward:

A participant can know that it has stopped. Establishing that the whole relevant system has stopped requires accounting for the rest of the execution.

At this scale, that need not mean implementing a formal termination detector. It could mean a small, mechanically generated report covering:

* registered participants and their last published disposition;
* external workflow jobs still active or queued;
* tool operations that can continue after the parent session;
* anything whose execution state is unknown.

The report should preserve “unknown” as a legitimate result.

There is a useful irony in the classical paper: its accounting develops an engagement tree. That does not make it an argument for giving a manager the authority to choose everyone’s work. A structure used to account for completion and a structure used to assign work perform different functions. 

For your experiment, the goal is to understand those functions clearly enough to choose the smallest necessary machinery.

What should “zero” include?

I would define the target as zero active model workers and zero runnable work admitted for the paused campaign, with outstanding external operations separately accounted for.

Durable files can remain. A cheap host-level mechanism may remain available to observe an authorised restart condition. That is compatible with your desire to eliminate ongoing inference expenditure.

But a sleeping chatbot, a queued tester, or a watcher that repeatedly wakes a model to ask whether anything has changed should not disappear from the accounting merely because it holds no line.

The stopping boundary should cover the resources you actually pay for.

9. This supplies a much better route back into the article

Your practical difficulty has produced an excellent entrance into the theoretical material.

The original companion question was: why does the article suddenly discuss a firing squad?

Now there is an immediate motivation. You have experienced a collective system in which local workers are capable of substantial work, but getting the whole population into a desired condition is a separate problem.

The firing-squad construction asks how locally connected, limited automata can enter a distinguished state together. Your shutdown problem asks how independently progressing participants can relinquish activity while preserving what they have established.

The requirements differ. The firing squad demands synchronisation in discrete computational time. Your swarm requires eventual, bounded, cooperative quiescence; simultaneous stopping is unnecessary. That difference should remain explicit. Translation, firing-squad discussion⁠￼.

There is an even closer textual connection: in the semantic-memory construction, the terminal has a state that freezes computation in the network. Your proposed development is to ask which such collective transitions can arise from conditions in the system rather than depend on that privileged terminal. The repository has noticed this connection, and the translation supports it. Translation, semantic-memory construction⁠￼.

That gives the companion a natural explanatory progression:

1. A group can distribute useful work without distributing the ability to regulate its collective activity.
2. Starting, stopping, and recognising completion are collective problems in their own right.
3. Local rules can sometimes produce the required global result.
4. The assumptions under which they do so are the substance of the proof.
5. Applying the result elsewhere requires identifying which assumptions survive.

This would make the article accessible through a problem the reader can understand before encountering its formal construction.

It would also allow the repository to embody the article without claiming to have proved more than it has. The practical experiment becomes a source of questions, counterexamples, and distinctions.

10. What I would carry into the next campaign

I would keep the next increment deliberately small. There is already enough infrastructure to learn from a controlled exercise.

The next useful experiment would establish six things:

1. Every start is subject to admission. This includes sibling launches, workflow queues, retries, and any watcher capable of starting a session.
2. Every contribution has a bounded participation contract. It names a question, a stopping condition, and how partial progress will be preserved.
3. Reviews examine fixed revisions. Changes create possible follow-up work rather than automatic restarts.
4. A stopping condition contracts each participant’s obligation. The remaining duty is a finite handoff, not completion of everything discovered.
5. The status distinguishes restrictions from outcomes. Admission closed, handoff requested, exit reported, and execution unknown remain separate observations.
6. Restart requires a legitimate opening. Outstanding work stays discoverable while the campaign is at rest.

A particularly informative small exercise would leave one contribution deliberately incomplete, preserve it, bring participation to zero, and later have a fresh session resume it from the files. The important observation would be how much rediscovery the new session needs and whether the earlier session had to remain available.

That tests the property you actually care about: continuity belongs to the work, so participation can be temporary.

More elaborate controls can grow from the same pattern. A failed provenance check might suspend one line. Integration congestion might reduce admission. A rising number of unread passes might favour reading over new writing. Each condition would need an observable basis, a local response, a scope, and a clearing condition. There is no need to build all of them now.

The strongest outcome of this episode is the requirement you have articulated: a swarm should be capable of becoming inactive while retaining an organised capacity to continue. Unresolved questions, saved experiments, and unclaimed threads can remain in the environment without demanding that a model stay alive to remember them.

A successful quiet state can still contain abundant unfinished work. What must be finished is each departing participant’s responsibility to leave that work recoverable.