---
title: A society of words: why the mathematics ends with a memory
status: open
priority: 1
anchors: p57..p61, fn-19, fn-20
needs: web, math
needs_owner: 
---

## Question

Why does the article end its mathematics with a model of memory? What is Fiksel's network doing when it answers
"does a robin have wings?", and what are the terminal, the extra limb, the states k₁, k₂ and k₁₂, and the
"productions" for?

## Why it matters

The section looks like a detour, and the authors expect that ("may have seemed rather remote", p61). Its point
is that a store of knowledge can answer a question about itself without anything outside it listing its
contents: the same claim, in small, as the conclusion's "society is the only possible file on persons" (p62).
It also carries the densest notation in the article.

## Leads

Recollections of the session that opened this line. None has been checked against a source: verify each or strike it.

- The terminal "is a special organ, it knows how to count arbitrarily far" (p60): it is the one part that is neither finite nor local.
- Collins and Loftus (spreading activation) as the neighbouring model of the period: not cited in Fiksel's report, whose references include Quillian (1966, 1970) and Collins and Quillian (1969); Collins and Loftus is recalled as 1975 (unchecked).

From a second model's advice on the setup prompt, forwarded by the owner ([record](../sources/forwarded-advice-2026-11-28.md)). Unchecked, like the rest:

- Reported of Fiksel's report: the terminal can freeze and reset the network. (The freeze is in the article, p58; a reset is not, and has not been looked for in the report.)

## Where it stands

The first pass (28 November) walked the article's rules through its own examples, by hand and with a small simulator (`a-society-of-words/fiksel_net.py`), and checked them against Fiksel's report, which is now read for the search theorem and the robin example. Established: the search is two fronts, one from each end of the question, that advance one relation per unit of time, so that the answer comes from the word in the middle of the path, not from either end: for "does a robin have wings?" it is *bird* that answers. Condition 4(a) is the meeting at a word (n even), 4(b) the crossing on a connection (n odd); Fiksel's p. 18 says so, and his own proof (p. 22) has the two the wrong way round. The question (robin, H, wings) fails as asked, because the arc is not recorded, and succeeds only as (robin, EH, wings) through the production EH → H, as in the report (pp. 51–52). The states k₁₂ resolve two fronts writing the same limb at once; in the article's own figure (p59) they arise only at the instant the answer is already given, while in a walk that retraces an arc they are necessary, and without them the answer is lost. Open: what the terminal is (the threads below), how productions are searched locally, and the step back to society.

## Threads

- [x] Walk the robin example through the rules, including why the answer needs a production.
- [ ] What the terminal is, and whether it is a centre: it is wired to every automaton, it asks, and it decides "NO" by running out of time. Start from the echo of fn-13: the terminal "knows how to count arbitrarily far" (p60), the very power fn-13 denies the soldiers of the firing squad ("les soldats pouvant compter arbitrairement loin"), and see `two-theorems-of-dictatorship.md` and `the-congested-central-organ.md`.
- [x] Why searching from both ends halves the time, and what the k₁₂ states prevent.
- [ ] "Rétrocession" (p59): the article says the k₁₂ states exist "d'éviter que … il y ait rétrocession"; Fiksel says they prevent "interference" (p. 23). Decide what rétrocession names (a signal sent back along the path? a lost front?) and whether "backtracking" in the translation is the best word; if not, a note in `translation-notes.md`.
- [ ] How the production-sensitive search runs locally: Fiksel's §2.3, Theorem 2, the "associative" set of productions (EC → E, EH → H, and the third, CH → H, that associativity requires, p. 52), rule 2(d), and the article's "time l/2" (p61). Extend the simulator if it helps.
- [ ] Fiksel's rule 3 has a sentence the article omits: "Rule 2 may supersede this rule, in the event that automaton z must transmit two signals along limb (z, r) at two consecutive instants of time" (report p. 17). Say whether the omission changes anything.
- [ ] Theorem 1 claims all paths of form q answer "at the same instant" (p60): the simulator stops at the first event. Run it to the end on a graph with several solution paths (Fiksel's figures 4 and 5) and check the claim and the four cases of the proof (pp. 21–23).
- [ ] Fiksel on asynchrony: "Even in an asynchronous network, the length of time required to find a path is roughly proportional to the length of that path" (p. 52). The article's theorems are all synchronous; see whether this is shown or only asserted.
- [ ] The step from a society of words back to society (p61): what is carried over, and in which register.

## Passes


### 2026-11-28 | claude-code | pass

Read for this pass: the article, p57–p61 in both languages, with figure 8 and the figure on p59 as printed; Fiksel's report (Technical Report no. 218, IMSSS, Stanford, 31 October 1973) at the pages named below, from the PDF in the Suppes corpus (`sources/fiksel-1973.md`), reading the scan where the extracted text was doubtful. The rules were also run, as the article prints them, in `a-society-of-words/fiksel_net.py`; what that shows is marked *observed*, and it shows only what our conventions make of the rules. The conventions follow Fiksel's Lemma (L) (p. 18): the terminal excites x and y at t = 0, the first limbs are set at t = 1, a word "receives" a signal when the limb joined to one of its own is in that state, and a limb returns to idle the step after it signals.

**What the rules do.** The memory is a graph whose words are automata and whose relations label the limbs: an arc x → y labelled u gives x a limb u and y a limb u⁻¹ (p57). A question (x, q, y), with q = A₁ … Aₙ, starts two fronts. The terminal excites x, which sets every limb labelled A₁ to 1₁ (rule 1a), and y, which sets every limb labelled Aₙ⁻¹ to 1₂ (rule 1b). A word that receives k₁ sets its limbs labelled Aₖ₊₁ to (k+1)₁, and one that receives k₂ sets those labelled Aₙ₋ₖ⁻¹ to (k+1)₂ (rule 2). Fiksel's lemma makes the fronts march in step: "At any time t, where t = 1, …, (α/2), the only limb states present in the network are ω, I, t₁, t₂, and t₁₂" (p. 18). Every signal alive at a given instant carries the same number. That is why the states need go no higher than α/2, and why a word never has to compare two different k (our reading).

**Where the answer comes from.** Condition 4 is met where the fronts meet, which is half-way. By 4(a) a word receives k₁ and (n−k)₂ together; since both numbers equal the time, k = n − k and n is even: the fronts meet at a word. By 4(b) a word receives k₁ along a limb on which it is itself sending (n−k+1)₂; then k = n − k + 1 and n is odd: the fronts cross on a connection. Fiksel says exactly this: "Condition 4(a) will occur if the path-length of q, namely n, is even, meaning that the type 1 and type 2 signals intersect at a single automaton. Condition 4(b) covers the case where n is odd" (p. 18). His proof of the simplest case says the opposite: "if n is odd, then automaton z₍ₙ₊₁₎/₂ at time (n+1)/2 will satisfy condition 4(a); whereas if n is even, then automaton z₍ₙ/₂₊₁₎ at time n/2 + 1 will satisfy condition 4(b)" (p. 22, checked on the scan, not only the extracted text). The rules and p. 18 agree; p. 22 is a slip of the report, and the article, which does not reproduce the proof, does not inherit it. The time θ = n/2 + 1 (p60) is the instant at which the terminal reads YES for n even; for n odd the word meeting 4(b) does so at (n+1)/2 and the terminal reads YES one step later, at ⌈n/2⌉ + 1 (*observed*, n = 3 in two cases below). So "after time θ … it answers NO" (p60) is right if "after" is strict and time is counted in whole steps (our reading). Halving is the whole gain of searching from both ends: each front travels half the path.

**The robin, walked.** Figure 8 records robin −E→ bird and bird −H→ wings, and not robin −H→ wings, as the article says (p57). Asked as written, (robin, H, wings) has n = 1. Robin has no limb labelled H, so the forward front never starts; wings sets its limb H⁻¹ (towards bird) to 1₂, bird receives it with k = 1 = n, and rule 2(b) would ask for the limb labelled A₀⁻¹, which does not exist, so the front dies. Nothing meets anything; the terminal waits out its limit and says NO (*observed*). The rules are silent on what happens when k reaches n; the simulator stops a front there, which is the only reading under which rule 2 stays defined. The production EH → H (p60) licenses the path EH instead: (robin, EH, wings), n = 2. At t = 1 robin sets its limb E to 1₁ and wings its limb H⁻¹ to 1₂; both limbs end at bird, which receives 1₁ and 1₂ = (n−1)₂ at once, meets 4(a), and at t = 2 the terminal reads YES (*observed*, and θ = 2/2 + 1 = 2). So the word that answers "does a robin have wings?" is *bird*: neither the word asked about nor the word asked for, but the class through which the inheritance runs. That is our reading of an observed run, and it is the cleanest small instance of the article's claim that the answer is found "within" the collectivity (p61). Fiksel gives the same example: "Using a production-sensitive transition function ψ_q for the path q = H, the network of automata will display the path EH as a solution using the production θ₂ EH → H" (pp. 51–52). He gives a second, "Does a rabbit have a stomach?", whose only solution path is ECH, reduced to H by two productions (p. 52). As a plain question (rabbit, ECH, stomach) has n = 3; the fronts cross on the connection mammal–animal and *animal* meets 4(b) at t = 2, YES at t = 3 (*observed*). A fourth question, (moose, H H⁻¹ E, mythical creature) ("does the moose share a part with something mythical?"), finds moose → horns ← devil → mythical creature, crossing on horns–devil, YES at t = 3 (*observed*). It shows the fronts using an inverse relation and also spreading, harmlessly, back along it (horns → moose, ears → rabbit): the search is over walks of form q, not paths that avoid repetition.

**What the k₁₂ states are for.** Rule 2(c): when a word receives k₁ and k₂ together and Aₖ₊₁ = Aₙ₋ₖ⁻¹, it puts the limbs with that label in state (k+1)₁₂ (p59). Because a limb holds one state, two fronts that need the same limb at the same instant would otherwise overwrite each other; by the lemma they always carry the same k, so a conflict is always of this one kind, and a single combined state resolves it. Fiksel: rule 2(c) "prevents interference by sending a k₁₂ signal …; this signal acts like the conjunction of k₁ and k₂ signals" (p. 23). Two observations. First, in the article's own example (p59: n = 4, A₃ = A₂⁻¹), z₂ receives 2₁ from z₁ and 2₂ from z₃ at the same instant, and since n − 2 = 2 that is already condition 4(a): the answer is given at the very step at which the state 3₁₂ is needed, so in that figure it plays no part in the answer (this follows from the text; the simulator agrees, with 3₁₂ appearing at t = 3 on both of z₂'s limbs while the terminal reads YES). Second, the state is necessary when a walk retraces an arc. In a graph x −A→ z −B→ w, z −C→ y, the question (x, A B B⁻¹ C, y) has the answer x, z, w, z, y. Both fronts reach z at t = 1 and both want the limb z → w (A₂ = B = A₃⁻¹); with rule 2(c) it carries 2₁₂, and w meets 4(a) at t = 2. With rule 2(c) removed, so that the second write simply replaces the first, the forward front is lost and no answer comes (*observed*, the last run in the script). What "rétrocession" names in the article's gloss is left as a thread.

**The leads.** Confirmed and folded in: the source is Fiksel's report no. 218 (title page, and the robin figure is his figure 9, discussed from p. 48); the search runs from both ends and meets in the middle, giving n/2 + 1; EH → H is inheritance through membership (θ₂, p. 52, glossed "X an element of Y, Y has-as-parts Z implies X has-as-parts Z"). Quillian is confirmed as Fiksel's point of departure: Quillian's networks and Colby's belief systems "necessarily sacrifice efficient realizability in order to suggest a plausible structure for semantic memory. By formalizing the notion of a network of automata with parallel search techniques, this paper builds upon the foundations provided by these latter papers" (pp. 2–3). So the forwarded lead that Fiksel "puts psychological plausibility before efficiency" is half right: he attributes that trade to Quillian and Colby, and offers parallel local search as a way to have both. That the transition function depends on the query and the states only on α is in the article itself (p60).

