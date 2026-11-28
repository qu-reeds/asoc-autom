---
title: Two theorems of dictatorship: why begin with the antithesis?
status: open
priority: 1
anchors: p45..p48, fn-1..fn-5
needs: web, math
needs_owner: 
---

## Question

Why does an argument against hierarchy begin with two theorems in which hierarchy is forced? What exactly do the
friendship theorem and Arrow's theorem say, which hypotheses carry the conclusion, and what does the article's
own wording ("theorem of dictatorship", "collective indecision", "dictatorial core") add or bend?

## Why it matters

"Let us begin with the antithesis" (p45) is easy to read past. The section is a warning about axioms:
requirements that sound egalitarian (any two people share exactly one friend; one rule serves every state of
opinion) can only be met by a centre. The authors then say the axioms are "rather rigid" (p48). That is a
lesson for anyone designing rules for a collective, and the companion needs it said plainly.

## Leads

Recollections, none checked against a source: verify each or strike it. (The six leads the line opened with are carried, confirmed or answered, by the pass of 2026-11-28.)

- Wilf's proof (fn-1) is the spectral one that fn-2 describes. Later proofs avoid eigenvalues (Longyear and Parsons, 1972; Huneke, 2002).
- Guilbaud (1952) is where the argument by decisive groups, and the French vocabulary Kreweras uses, come from.
- If the collective result need only be free of cycles, or only have a transitive strict part, the dictator weakens to a group with a veto, or to an oligarchy (Gibbard; Brown; Nakamura).
- In the second edition (1963, chapter VIII) Arrow replaces Conditions 2 and 4 by a condition of unanimity; Kreweras's form follows the first edition.
- Wilson (1972, *Journal of Economic Theory*): without the Pareto condition, independence and non-imposition leave only a dictator, an inverse dictator, or the rule that ties everything. If so, Condition 2 removes the inverse dictator and Condition 4 the null rule, which agrees with the table of the second pass.
- The phantom-voter correspondence of the second pass is probably known in the social-choice literature, as the passage from "strict" to "weak" simple games.
- If individuals may be their own friends, societies obeying axiom II without a universal friend may exist (Hammersley, "the love problem").

## Where it stands

After one pass and one cold reading (2026-11-28). The reading confirmed every quotation it checked (Erdős–Rényi–Sós pp. 215, 234–235; Kreweras pp. 25–33; Arrow pp. 27, 29–30) and recounted every number independently. It corrected one attribution: the 1966 proof, as printed, omits the symmetry that Baer's theorem needs, and the pass's seven-point example refutes the printed sentence.

*Established from the sources.* The friendship theorem is Theorem 6 of Erdős, Rényi and Sós (1966, p. 234), a side result in a paper on networks of bounded diameter; it is stated for finite graphs without loops, concludes that the society is k couples around one individual, and is proved there through finite projective planes, not spectra. The article's Arrow is Kreweras's "simplified form" (1963, pp. 29–31) almost word for word: strict rankings, at least three proposals ("hypothèse essentielle", omitted by the article), sovereignty meaning that every ranking is attainable, and "loyauté", which fuses Arrow's Conditions 2 and 3. Transitivity is in the word "ranking"; Arrow's Condition 1 is what the article calls "the uniqueness of the rule for every state of opinion".

*Established by enumeration here* (scripts in `lines/two-theorems-of-dictatorship/`). Up to eight individuals, the only societies obeying the two axioms of friendship are the couples around one individual, in odd sizes only. With three proposals and up to four voters, the rules obeying both of the article's axioms are exactly the dictatorships, one per voter; without sovereignty the only other rules fix one proposal's place in advance and allow a free vote on the remaining pair.

*Which hypotheses carry the conclusions.* For friendship: "exactly one", but also reciprocity (axiom I) and finiteness; each relaxed alone admits a society in which all are alike. For collective choice: the third proposal, the unrestricted state of opinion, sovereignty, finiteness, and the demand that the result be a ranking. The article names one in each theorem.

*With ties* (second pass, 2026-11-28; strict individuals, up to three voters, computed). Letting the collective result be a complete preorder changes nothing: the rules that are fair and sovereign, in either of the two satisfiable readings, are still exactly the v dictatorships, and none ever returns a tie. Read as "every preorder attainable", sovereignty has no model at all. The rules with ties on v voters correspond one to one with strict rules on v + 1 voters through a phantom voter (observed for v ≤ 3, not proved); the phantom's dictatorship is the rule that ties everything, which offers a candidate reading of "collective indecision".

*Not settled.* Wilf (fn-1) and Monjardet 1971 (fn-5) were not reached. The image files of figures 1 and 2 are the wrong way round relative to their captions; whether the print was is unknown.

*After the cold reading of the second pass* (2026-11-28). Its quotations of Kreweras p. 29 and Arrow p. 28 hold against the scans, and its table reruns exactly. The phantom-voter correspondence is now proved for every number of voters and proposals (tie-breaking by the phantom's ranking); it is an identity, not a model. The survival of the theorem under ties, and the emptiness of the "all 13 preorders" reading, extend to every v by the strict-domain form of Arrow's theorem, which was cited, not checked.

*After the third pass* (2026-11-28, on "not imposed"). Under the phantom identity, F is not imposed exactly when, in the strict rule G on v + 1 voters, the real voters together beat the phantom on every pair; Kreweras's surjectivity for G is exactly "unanimity never reversed" for F. Kreweras's printed theorem (pp. 29–31, any v ⩾ 2, strict orders throughout) applied to G then gives point 1 for every v, so the strict-domain form of Arrow's theorem is no longer needed. Among rules that never reverse unanimity, exactly v + 1 remain: the v dictatorships and the rule that ties everything (proved; computed for v ⩽ 3 by `imposed.py`). Kreweras's count of conceivable rules is printed as (ω!)^((ω!)^v), with 6^36, a number of 29 digits, for ω = 3, v = 2; this checks.

## Threads

- [x] Exact statements of both theorems, with the hypotheses the article leaves implicit.
- [x] For each theorem, the single hypothesis which, relaxed, lets the centre disappear. (There are several; each is exhibited.)
- [ ] Read Monjardet's note of 1971 (fn-5): what does "uniqueness of the rule" mean there, and what has a Galois correspondence to do with it? Not reached online; needs `library` or Gallica.
- [ ] Read Wilf (fn-1), pp. 307–309: is the spectral proof his, and does he state finiteness?
- [x] A cold reading of the pass of 2026-11-28: check its quotations against Erdős–Rényi–Sós, Kreweras and Arrow, and rerun the two scripts.
- [ ] Read Baer (1946), "Polarities in finite projective planes": confirm that it is about polarities with no absolute points, i.e. the symmetric mapping that the 1966 proof needs but does not name.
- [ ] Read Arrow chapter VII on restricting admissible orderings (p. 29 points there), against the article's "uniqueness of the rule".
- [x] Check Kreweras's count of conceivable rules, (ω!)^((ω!)^v), presumably 6^36 for ω = 3, v = 2 (p. 29), against the page image. (As printed; 6^36 has 29 digits, as Kreweras says.)
- [ ] Settle the order of figures 1 and 2 against the Persée scan of page 47, and carry the result to `translation-notes`.
- [x] Enumerate rules whose collective result may contain ties (Arrow's own setting), to see whether the two readings of sovereignty still agree. (Strict individuals, up to three voters: they agree; the third reading, every preorder attainable, is unsatisfiable.)
- [x] Prove or refute, for every v, that fair rules with ties on v voters correspond one to one with fair strict rules on v + 1 voters. (Proved in the reading of 2026-11-28, for any number of proposals; `phantom_check.py`.)
- [ ] Admit individual ties too (Arrow's full setting) and rerun `ties.py`; the reduction to one set per pair must be replaced.
- [x] A cold reading of the second pass of 2026-11-28 (ties): rerun `ties.py 3`, check the readings of axiom II and of Arrow's Definition 5 against the scans.
- [ ] Check whether Arrow's printed proof (first edition, chapter V) uses only strict individual profiles. (No longer load-bearing: the third pass derives the general-v result from Kreweras's printed proof. Still of interest for how Arrow's and Kreweras's settings differ.)
- [x] Under the phantom identity, what is Arrow's "not imposed" for F on the strict side? Characterise it as a condition on G, and see whether Kreweras's theorem on v + 1 voters then yields point 1 directly, without the strict-domain step. (Third pass: the phantom is decisive for nothing; yes.)
- [ ] A cold reading of the third pass of 2026-11-28: check the characterisation's three steps, the use of Kreweras's steps (A)–(D) against pp. 29–31, and rerun `imposed.py 3`.
- [ ] Is the classification "unanimity never reversed under axiom II leaves the v dictatorships and the rule that ties everything" in the literature (weak Pareto with monotone independence over strict profiles)? Compare with the Wilson lead; it is not the same statement.
- [ ] Section 4 of the pass gives three design readings (identity, model, analogy). Test the "model" one: is any field or step in this repository a collective ranking in disguise?
- [ ] Where does the heading's phrase «&nbsp;indécision collective&nbsp;» come from? It is not in Kreweras or in the pages of Arrow read.

## Passes

### 2026-11-28 | claude-code | pass

This pass goes to the works behind section 1 and reads them: the paper of Erdős, Rényi and Sós that the friendship theorem comes from, the article by Kreweras that note 3 cites, the five conditions in Arrow's own book, and two later papers that say what happens when one hypothesis is removed. It then tests, by exhaustive enumeration on small societies, which hypothesis carries each conclusion. Two scripts are in [`two-theorems-of-dictatorship/`](two-theorems-of-dictatorship/); every number below marked *computed* comes from running them, and the commands are given.

Four kinds of statement are kept apart: what a source says (quoted, with its page), what was computed here, an argument written out here (marked "our argument"), and our reading.

#### 1. The friendship theorem

**What the article says (p46).** A society with a relation of friendship "obeying only the following axioms": I, friendship is mutual; II, "Any two individuals (whether friends or not) have *exactly* one friend in common." By trial and error it finds that the friends of an individual `a` "are even in number and organised in pairs of friends", draws the society in which `a` has four such pairs (figure 1), tries to give the others more than two friends as well (figure 2), and stops: "Here intuition fails us; with a little mathematics one proves that it will not be possible to construct such a society." The theorem: "*If in a society any two individuals have exactly one friend in common, then there exists an individual who is a friend of all the others.*" Note 2 says only that the mathematics is "the spectral analysis of the friendship matrix"; note 1 cites Wilf, not the three authors named in the heading.

**What Erdős, Rényi and Sós printed.** [Their paper of 1966](../sources/erdos-renyi-sos-1966.md) is not about friendship, and the word does not occur in it. It is about a network of airports: "suppose we want to plan a network of direct flights between these airports so that the maximal number of airports to which a given airport can be connected by a direct flight should be equal to k … further it should be possible to fly from every airport to any other by changing the plane at most d−1 times; what is the minimal number of flights by which such a plan can be realized?" (p. 215). The theorem the article uses is the last one of the paper, offered as a side result on graphs without a cycle of length four:

> "THEOREM 6. If G_n is a graph in which any two points are connected by a path of length 2 and which does not contain any cycle of length 4, then n = 2k+1 and G_n consists of k triangles which have one common vertex" (p. 234).

The graphs are finite and "without parallel edges and slings" (p. 215): nobody is their own friend, and there are n individuals. "A path of length 2 between any two points, and no cycle of length 4" is the article's axiom II: at least one common friend, and never two. The conclusion is stronger than the article's: not only is there a universal friend, the whole society is determined (k couples around one individual), and its size is odd.

Their proof is not spectral. It runs (pp. 234–235): take a point of largest valency; if it is joined to all the others, these "have to be connected by pairs" and the graph is the one described; if not, a counting argument shows that every point has the same valency k, "Thus the graph G_n is regular". Then the sets S_i of friends of each individual behave as the lines of a geometry: "if we define the sets of points S_i as lines we obtain a finite plane geometry, with k = P+1 points on a line, and thus having n = P²+P+1 points. But then in this geometry there would exist a one-to-one mapping between points and lines such that no line contains the point corresponding to it, and such a mapping is known [5] to be impossible" (p. 235). Reference [5] is Baer, "Polarities in finite projective planes" (1946), which was not read here. So in the original proof a society with no universal friend would be a finite projective plane in which each individual is matched to the "line" of its own friends, symmetrically, and is not on that line; it is a theorem about such planes that forbids it.

The spectral proof of note 2 is therefore someone else's, and the citation of [Wilf](../sources/wilf-1971.md) in note 1 suggests whose. Wilf's three pages could not be found online and were not read; that the spectral proof is his is a lead, not a finding.

**The spectral argument, written out (our argument).** It can be reconstructed from note 2 and the regularity step above. Suppose a finite society obeys I and II and has no universal friend; by the step quoted, everyone has the same number k of friends. Count the friends of friends of one individual: each of the other n−1 individuals is reached exactly once, so n − 1 = k(k−1). Let A be the friendship matrix (1 where two individuals are friends, 0 elsewhere and on the diagonal). Axiom II and regularity say A² = J + (k−1)·I, where J is the matrix of ones. A² then has the eigenvalue k² once (on the vector of ones) and k−1 on everything orthogonal to it, so A has the eigenvalue k once and otherwise only ±√(k−1), say r times with the plus sign and s times with the minus. The trace of A is zero, so k + (r − s)·√(k−1) = 0. Since k is not zero, r ≠ s, so √(k−1) is rational, hence a whole number h, and h divides k = h² + 1, so h = 1 and k = 2. A society in which everyone has two friends and n = 3 is the triangle, where everyone is a universal friend: a contradiction. The step from "no universal friend" to "regular" is the one that needs care, and it is taken here from the 1966 paper, not rederived.

**Computed.** `python3 lines/two-theorems-of-dictatorship/friendship.py 8` builds every society of n individuals obeying axioms I and II, for n from 1 to 8, with no theorem assumed:

| individuals | societies obeying I and II (labelled) | of which have a universal friend | friends per individual |
|---|---|---|---|
| 1 | 1 | 1 | 0 |
| 3 | 1 | 1 | 2, 2, 2 |
| 5 | 15 | 15 | 2, 2, 2, 2, 4 |
| 7 | 105 | 105 | 2 six times, 6 |
| 2, 4, 6, 8 | 0 | – | – |

This agrees with Theorem 6 as far as it goes. It also shows three things the article's statement passes over. A society of even size cannot obey the axioms at all (the article asks "under what conditions such a society exists" and does not answer; the answer is: only in odd numbers). With three individuals the axioms hold and *everyone* is the universal friend, so the theorem's "there exists" does not mean "exactly one": the first society with a single distinguished individual has five members. And the centre the theorem forces is of depth one: everyone else has exactly two friends, the centre and one partner. The friendship graph is a star of couples, not a tree of command; "entirely hierarchical" (p48) fits it only in the sense that one individual is singled out.

**Which hypothesis carries the conclusion.** Each hypothesis was relaxed alone, and a society without any universal friend exhibited and checked by the same script (part 2 of its output). In every case below all individuals have the same number of friends.

| hypothesis relaxed | society with no universal friend | checked |
|---|---|---|
| "exactly one" common friend becomes "exactly two" | 16 individuals on a 4 × 4 board, friends when in the same row or column: 6 friends each, any two have exactly 2 in common | computed |
| "exactly one" becomes "at most one" | five in a ring: neighbours have none in common, the others one | computed |
| "exactly one" becomes "at least one" | six individuals, each a friend of all but one (the octahedron): any two have 2 or 4 in common | computed |
| "any two" becomes "any two who are not friends" (the article stresses "whether friends or not") | the Petersen graph: 10 individuals with 3 friends each; non-friends share exactly one, friends none | computed |
| axiom I dropped: friendship need not be returned | seven individuals in a circle, each naming as friends those 1, 2 and 4 places on: each names three and is named by three, any two name exactly one person in common, and no naming is returned | computed |
| the society may be infinite | start from five in a ring and, for every two individuals with no common friend, add a newcomer who is a friend of both; repeat for ever | the first three rounds computed (5 → 10 → 20 → 100 individuals; never two common friends; every earlier pair served); the limit is the construction of [Chvátal, Kotzig, Rosenberg and Davies](../sources/chvatal-kotzig-rosenberg-davies-1976.md) |

On the last row the source is explicit: "Finite friendship graphs were characterized by Erdős, Rényi, and Sós … Thus finite friendship graphs are rather rare. In contrast, we shall show that there are as many nonisomorphic friendship graphs of given infinite cardinal as there are nonisomorphic graphs of that cardinal altogether" (p. 431); and their Lemma 1: "If G contains no cycle of length 4 then ext G is a friendship graph" (p. 431). The paper was received in September 1974, after the article; a 1974 preprint by Chvátal and Kotzig on the countable case is cited in it and was not read.

The article names one rigid axiom, "the uniqueness of the common friend" (p48). The table bears that out and adds to it. Uniqueness is necessary for the result: with "exactly two" the uniform society the authors "were attempting to conceive" in figure 2 exists. But it is not the only load-bearing hypothesis. Finiteness is one, and so is axiom I, the one the article introduces as if it were only a definition ("a and b are thus either friends of one another or not friends"). The fifth row is the 1966 proof read backwards: the seven individuals are the points of the smallest projective plane, and each one's three friends form a line not through that individual. Baer's theorem, as the 1966 paper uses it, says such an arrangement cannot be *symmetric*. So reciprocity is what closes the trap. (Our reading of "common friend" in that row: someone whom both count as a friend. With another reading the example changes.)

**The two figures are exchanged in the files.** *Observed:* the image under the caption "Fig. 1. A friendship network" (`p47-fig1-reseau-amitie.png`) shows three hubs `a`, `b`, `c` with pairs around each and dotted continuations, with the labels `i`, `j` of the second argument; the image under "Fig. 2. An impossible part of a friendship network" (`p47-fig2-reseau-amitie-impossible.png`) shows `a` with four couples, labelled `b, c` and `d, e`. The text needs them the other way round: "Let us, for instance, give *a* four pairs of friends, as shown in figure 1". Whether the 1974 print already had the plates under the wrong captions, or the files were misnamed when cut from the scan, could not be settled: Persée refused the request for the scan (HTTP 403). This belongs to [translation-notes](translation-notes.md), which this session does not hold; it is recorded here and in the journal for whoever takes that line.

#### 2. The theorem "of collective indecision"

**The article's text is Kreweras's, compressed.** Note 3 cites [Kreweras](../sources/kreweras-decisions-collectives.md) before Arrow, and page 48 follows Kreweras's section III, "Le théorème d'Arrow (forme simplifiée)", almost phrase for phrase. Kreweras's axioms (p. 29):

> "I. – Souveraineté de la collectivité : la règle ne doit exclure a priori aucun ordre de préférence collectif; en d'autres termes l'application cherchée doit être surjective."
>
> "II. – Loyauté vis-à-vis des individus : si le jeu de la règle à partir d'un certain état de l'opinion conduit à ce que la collectivité préfère x à y, et si dans un nouvel état tous ceux qui individuellement préféraient x à y continuent à faire de même, alors le jeu de la règle à partir de ce nouvel état doit encore conduire la collectivité à préférer x à y."

The article's "état de l'opinion", "groupement décisif pour la préférence", "noyau dictatorial" are his terms (p. 30), and its steps a, b, c are his (A), (B) and (C)–(D), the last two merged. So the lead that asked where the article's two axioms came from has a plain answer: from a teaching article of 1963 in *Mathématiques et sciences humaines*, written to bring Arrow to French readers in the human sciences.

**What the article left out of Kreweras.** Five things, each of which matters to the statement:

1. *At least three proposals.* Kreweras: "nous supposerons (hypothèse essentielle) que ω ≥ 3, et aussi que v ≥ 2 (sans quoi il n'y aurait pas de problème)" (p. 29). The article says "a finite number of proposals, say A, B, C, ..." and never states the bound. With two proposals the theorem is false (below).
2. *Strict rankings.* Kreweras restricts himself to strict orders, individual and collective ("il ne sera pratiquement plus question que des ordres stricts", p. 27). The article's "ranking" leaves ties unmentioned.
3. *What sovereignty means.* Kreweras makes it exact: the rule, as a map from states of opinion to rankings, is onto. The article keeps only "the rule excludes no collective choice *a priori*".
4. *The count.* Kreweras: the rules satisfying both axioms are those "(il y en a exactement v)" that follow one individual (p. 29). The article's conclusion says the same in words ("one of its members, chosen once and for all").
5. *Kreweras's own caveat.* "Le théorème démontré par Arrow porte en réalité non sur les ordres stricts mais sur les préordres complets, ses hypothèses et ses conclusions sont un peu plus complexes que celles indiquées ci-dessus" (p. 31). The article presents the simplified form as Arrow's theorem without this sentence.

**Against Arrow's own five conditions.** [Arrow's book](../sources/arrow-social-choice.md) (second edition, 1963, chapter III) has five, and they map onto the article as follows.

| Arrow (page) | in the article |
|---|---|
| Condition 1 (p. 24): the rule is defined for every logically possible set of individual orderings of some three alternatives | "a rule established *once and for all*" from "the state of opinion", and, in section 2, "the uniqueness of the rule for every state of opinion" (p48) |
| Condition 2 (p. 26), positive association: if x rises or stays in every individual ordering and nothing else changes, x does not fall socially | inside axiom II |
| Condition 3 (p. 27), independence of irrelevant alternatives | inside axiom II |
| Condition 4 (p. 29): "The social welfare function is not to be imposed", where imposed means that for some pair x, y society ranks x at least as high as y whatever anyone thinks (Definition 5, p. 28) | axiom I |
| Condition 5 (p. 30): "The social welfare function is not to be dictatorial" | not an axiom: it is the conclusion, negated |
| the social result is an ordering: connected and transitive (Axioms I and II, p. 13) | the single word "ranking" («&nbsp;ordonner&nbsp;») |

So the lead that asked "where have transitivity and independence gone?" is answered: transitivity is carried by the verb "to rank", and independence is folded into the axiom of fairness. Axiom II says that whether A is collectively preferred to B depends only on *who* prefers A to B, and is not lost when that group grows. The first half is Arrow's Condition 3 for pairs; the second is his Condition 2. (Our argument, for strict rankings: given independence, a state in which a larger group prefers A to B can be replaced by one obtained from the old state by raising A in the rankings of the newcomers, which is the change Condition 2 speaks of. So II is equivalent to Conditions 2 and 3 together.) The names are Arrow's too, rearranged: he writes that "Conditions 2 and 4 together correspond to the usual concept of consumer's sovereignty … we might refer to them as expressing the idea of citizens' sovereignty" (p. 30). Kreweras kept "sovereignty" for Condition 4 alone and gave 2 and 3 a new name, «&nbsp;loyauté&nbsp;».

Kreweras's axiom I is stronger than Arrow's Condition 4: every *ranking* must be attainable, not merely every preference between two proposals. The article's wording fits either. The enumeration below shows that, with three proposals and up to four voters, the difference changes nothing.

**Where each hypothesis is used in the proof** (Kreweras, pp. 30–31; the labels are his):

- (A) *Unanimity decides.* If everyone prefers a to b and the rule still puts b first, then by II it puts b before a in every state, "incompatible avec l'axiome I". Uses I and II, nothing else.
- (B) *A group decisive for one pair is decisive for all.* A state is built in which the group D ranks a, b, x, and the rest b, x, a; D carries a over b, unanimity carries b over x, "Donc aRx, puisque R est une relation d'ordre". Uses a third proposal and transitivity.
- (C) *Of two groups that divide the collectivity, one is a dictatorial core.* The collective ranking puts either a before b or b before a. Uses strictness.
- (D) *Of two groups that divide a dictatorial core, one is a dictatorial core.* "puisque R est un ordre et que aRb, on doit nécessairement avoir aRc ou cRb". Uses a third proposal and the fact that the result is a ranking.
- *The descent.* A core "peut être amenuisé progressivement jusqu'à ne plus pouvoir être partitionné en deux". Uses finiteness of the society.

[Monjardet's proof of 1978](../sources/monjardet-1978.md) states the structure behind this: the proofs of the theorem "reposent sur deux faits fondamentaux : 1° « neutralité » de la fonction d'agrégation et donc unicité de la famille […] des « ensembles décisifs » […]; 2° la famille […] des ensembles décisifs est un ultrafiltre" (p. 291; the omissions are a symbol and reference numbers), and "pour V ensemble fini, un ultrafiltre est la famille des parties de V contenant un élément i particulier de V" (p. 293). Steps (A) and (B) are the first fact; (C) and (D) are the second; the descent is the remark about finite sets. For both facts Monjardet cites, among others, Guilbaud's article of 1952, which is also in Kreweras's bibliography; it was not read here.

**Computed.** By axiom II a rule is fixed by saying, for each ordered pair of proposals, which groups carry it; `python3 lines/two-theorems-of-dictatorship/arrow.py 4` enumerates every such rule on three proposals for one to four voters and keeps those whose result is a ranking in every state of opinion. (The script's docstring gives the reduction.)

| voters | rules obeying II that always give a ranking | never give more than one ranking | give exactly two | give all six | of those, dictatorships |
|---|---|---|---|---|---|
| 1 | 13 | 6 | 6 | 1 | 1 |
| 2 | 32 | 6 | 24 | 2 | 2 |
| 3 | 117 | 6 | 108 | 3 | 3 |
| 4 | 1006 | 6 | 996 | 4 | 4 |

Four things follow, for these sizes.

1. Kreweras's count is right: the rules obeying I and II number exactly v, and each is a dictatorship.
2. The two readings of axiom I (every ranking attainable; no pair settled in advance) select the same rules.
3. *What fairness alone allows.* Without axiom I there are many more rules, and they are of two kinds only. Six ignore everyone and return a fixed ranking. The rest (996 with four voters) return exactly two rankings (checked rule by rule): the place of one proposal is fixed in advance, at the top or the bottom, and the order of the other two is settled by any vote that respects axiom II, simple majority included. 996 is 6 × 166: six ways of fixing one proposal's place, times the 166 fair and sovereign ways for four voters to decide between two proposals (next point). No rule returns three, four or five rankings. So axiom I is not a formality. Its work is to forbid the arrangement in which a collectivity votes freely on one question because the others are closed to it. Arrow says of his own Definition 5 that "it is at least a model of external control, such as obtains in a colony or an occupied country" (p. 29).
4. *Two proposals.* With only A and B, axioms I and II are satisfied by 4 rules for two voters, 18 for three and 166 for four, of which only v are dictatorships; simple majority among three is one of them. The "essential hypothesis" the article omits is the one without which there is no theorem.

**Which hypothesis, relaxed, lets the dictator disappear.**

| hypothesis relaxed | what then exists | status |
|---|---|---|
| three proposals become two | majority rule, and 165 others for four voters | computed |
| the rule must answer "every state of opinion" becomes: only states of an admissible kind | under Black's condition, majority rule among an odd number gives a ranking, and an admissible one, in every state | computed for 3, 4, 5 proposals with 3 voters and 3, 4 with 5 voters; stated by Kreweras, p. 33 |
| axiom I dropped | a free vote on one question, the rest imposed | computed |
| the society may be infinite | the family of decisive groups is still an ultrafilter, but "un tel ultrafiltre n'est plus nécessairement de la forme" of the groups containing one individual; Monjardet refers to Kirman and Sondermann, "Arrow's Theorem, Many Agents, and Invisible Dictators" (1972) | Monjardet 1978, p. 295; the 1972 paper not read |
| the collective result need not be a ranking | majority rule (odd numbers) with its cycles: "Plus rien n'interdit alors la démocratie majoritaire … mais pour obtenir que le verbe « choisir » garde le même sens pour les individus et pour la collectivité, on l'a pour ainsi dire vidé de toute espèce de sens" | Kreweras, p. 32 |

The second row is the one the article itself points to. Its phrase for the rigid axiom, "the uniqueness of the rule for every state of opinion" (p48), is Arrow's Condition 1, and Arrow introduces that condition as the one he expects to see weakened: "we may feel on some sort of a priori grounds that certain types of individual orderings need not be admissible" (p. 24). Kreweras's section IV does it. Suppose the proposals lie along an order everyone recognises (a budget, a rate, left to right) and each individual's ranking falls away on both sides of a favourite; then "par composition majoritaire de v ordres blackiens (v étant impair), on trouve bien un ordre, et cet ordre est également blackien" (p. 33). The price is stated on the same page: of the ω! rankings only 2^(ω−1) are admissible, and "La restriction devient rapidement sévère quand [ω] augmente" (the symbol is lost in the text layer of the scan). Majority there is fair, sovereign over the admissible rankings (computed: all are returned) and treats voters alike.

Note 5 attaches the phrase to [Monjardet's note of 1971](../sources/monjardet-1971.md). That note was not reached: a search found only a citation of it (*C. R. Acad. Sci. Paris*, série A, 272, pp. 1522–1525, with "procédure de vote" in the singular), which has not been verified against the volume. What the note says about the uniqueness of the rule remains unknown here.

**The article's words.**

- *"Theorem of collective indecision"* (the heading) is not Kreweras's name, whose heading is "Le théorème d'Arrow (forme simplifiée)", nor Arrow's. *Our reading:* indecision describes Condorcet's effect (note 4: majority "leads to circular preferences") better than Arrow's result, in which the collectivity decides every time, as one of its members would. The body of the article calls the same result "the *dictatorship theorem*". The heading names the disease and the body the cure. Where the heading's phrase comes from was not found.
- *Note 4* is Kreweras's section II. He adds a measure the article omits: with three proposals the proportion of states of opinion in which majority gives a cycle "ne dépasse jamais 8,8 %" as the number of voters grows, but tends to 100 % as the number of proposals grows (p. 28). Computed here: 12 of 216 states for three voters (5.56 %), 540 of 7,776 for five (6.94 %).
- *"Fairness towards individuals"* translates «&nbsp;loyauté vis à vis des individus&nbsp;». Barbut's preface to Kreweras glosses the word: "une certaine forme de cohérence, ou de loyauté, vis à vis des opinions émises" (p. 25). The sense is keeping faith with what people have said, a consistency of the rule over time and across states, more than equity between persons; "fairness" suggests the second. A note for [translation-notes](translation-notes.md).
- *"A society under a dictatorial regime"* (p48). The theorem says that the collective ranking always coincides with one member's. Kreweras says such rules consist in "privilégier un individu particulier … sans tenir aucun compte des autres" (p. 29). Arrow is more careful: "it cannot be claimed that Definition 6 is a true model of actual dictatorship. There is normally an element of consent" (p. 30). "Regime" is the article's word and goes further than either source.

#### 3. Why begin with the antithesis

*What the article says.* The two results show "that certain problems of organisation, whose formulation is entirely non-hierarchical, admit as their sole solution an entirely hierarchical one"; they must not be used "to vindicate a natural centralisation", because "they proceed from rather rigid axioms (the uniqueness of the common friend and the uniqueness of the rule for every state of opinion), which poorly reflect real situations", and because "it is easy to exhibit theorems of 'perfect democracy' as well" (p48).

*Our reading, on the evidence above.* The section does one piece of work for the rest of the article: it fixes the form of argument. Local, symmetric requirements are laid down; a global form follows by proof; nobody chose it. Section 3 uses the same form with the opposite outcome. Beginning with the antithesis shows that the form is neutral: mathematics can force a centre as readily as it can dispense with one, so the acentric results that follow cannot be credited to the method.

The authors' diagnosis, that both centres come from an axiom of uniqueness, survives the checks: relax "exactly one" to "exactly two" and a uniform society exists; restrict the states of opinion and majority rule works. But in each theorem other hypotheses turn out to be just as load-bearing, and the article does not name them: for friendship, reciprocity and finiteness; for collective choice, the third proposal, sovereignty and finiteness. Two of these are the most innocent-looking sentences on their pages ("a and b are thus either friends of one another or not friends"; "A, B, C, ..."). That is a sharper form of the section's own warning: the hypothesis that forces a centre need not be the one that looks like a demand.

The two centres are also different in kind, and "two theorems of dictatorship" joins them by **analogy** only. The universal friend is a position in a network: a vertex adjacent to all others. Arrow's dictator is a property of a function: the output always equals one argument. Nothing in the second theorem is a network, and nothing in the first is a decision. What they share is the logical shape (symmetric premises, a singled-out individual in the conclusion) and one behaviour: each holds for finite societies and fails for infinite ones (sections 1 and 2). Whether that second likeness has a common cause is not established here.

#### 4. The reading for design

A requirement of uniqueness that would force a hub, with its register:

- **Identity.** If the things in a shared workspace are joined by a symmetric relation ("cites", "links to", "shares a member with") and a rule requires that any two of them be joined through *exactly one* third, then, the workspace being finite, the friendship theorem applies as it stands: one of them is joined to all the others, and the rest fall into pairs. This is a statement about a graph and nothing is being modelled. A rule such as "every two documents have exactly one common index entry, and entries are documents" is of this kind. The README's row "Nothing requires that any two things share exactly one common reference" is a correct use of the theorem; it could add that "at most one" and "at least one" are both safe (table in section 1), so the hazard is specifically the conjunction.
- **Model.** A swarm that must turn its participants' rankings of the open work into one collective ranking, by a rule fixed in advance, for any rankings whatever, with at least three items, is under Arrow's theorem if the rule is to be fair and sovereign in the article's senses. The assumptions of the model: participants have complete strict rankings; the rule sees only those; the output must be a full ranking. This repository does not meet the hypotheses, because it never forms a collective ranking: each participant takes one line, and `brief` draws at random among eligible items. That is the fifth escape in the table of section 2 (the collective result is not a ranking), and Kreweras's remark about it applies: nothing here "chooses" in the sense in which an individual does. Whether a `priority` field set by whoever edits a line is a collective ranking in disguise is a question for [medium-and-authority](medium-and-authority.md).
- **Analogy**, and where it breaks. "The shared branch is the universal friend of the swarm": every participant reads and writes it, and any two participants are related only through it. The analogy breaks at once: the branch is not an individual of the society (the theorem's centre is one of the friends), the relation is not friendship between peers, and the uniqueness is of the medium, not of a common neighbour for each pair. What the observation does establish is smaller and still worth saying: this swarm has no central *participant*, but it has a central *place*, and the friendship theorem is silent about places. The line that owns this is [contention-and-the-shared-file](contention-and-the-shared-file.md).

#### What could not be done

- Wilf's paper (note 1) was not found online: *not reached*. Whether its proof is the spectral one is unverified.
- Monjardet's note of 1971 (note 5): *not reached*; a citation with pages was found by search and is unverified.
- The Persée scan of page 47: *refused* (HTTP 403), so the order of the plates in print is unknown.
- Baer (1946), Guilbaud (1952), Kirman and Sondermann (1972): cited by the works read, not read themselves.
- Arrow's chapter VIII (added in 1963), where the conditions are restated, was not read; only pp. 11–15 and 24–30.
- The enumeration covers three proposals and at most four voters, with strict rankings. Rules whose collective result may contain ties were not enumerated.
- A run of `friendship.py 9` (the size of the article's figure 1) was started and had not finished when this was written; the table stops at 8.

### 2026-11-28 | claude-code | reading

A cold reading of the pass above. I went to the article (p45..p48, fn-1..fn-5), to the scan of Erdős, Rényi and Sós at the address in its source record, to Numdam's PDF of Kreweras, and to the page images of Arrow's pp. 27, 29 and 30 in the Cowles scan. I recounted every number with a script written without opening the pass's two scripts ([`independent_check.py`](two-theorems-of-dictatorship/independent_check.py)), then reran those scripts as well.

**What holds.**

- *Erdős, Rényi and Sós.* Theorem 6 is printed on p. 234 word for word as the pass quotes it. The proof on pp. 234–235 contains "Thus the graph G_n is regular", the "finite plane geometry, with k = P+1 points on a line", and the closing appeal to [5]. The text layer has no "friend". The airport framing is on p. 215, and so is "slings".
- *Kreweras.* Every quotation checked against the text layer (the PDF's page n is the journal's page n+23): "il ne sera pratiquement plus question que des ordres stricts" (p. 27); "ne dépasse jamais 8,8 %" (p. 28); "hypothèse essentielle", axioms I and II, "(il y en a exactement v)", "privilégier un individu particulier … sans tenir aucun compte des autres" (p. 29); the plan (A)–(D) and "amenuisé progressivement" (p. 30); "Donc aRx, puisque R est une relation d'ordre", "aRc ou cRb" and the caveat about "préordres complets" (p. 31); "vidé de toute espèce de sens" (p. 32); 2^(ω−1) and "ordres blackiens" (p. 33). The article's a, b, c are his (A), (B), (C)+(D), as the pass says: the article's c covers "a dictatorial core, and the collectivity in particular" in one breath.
- *Arrow.* Condition 3 is on p. 27. Definition 5's gloss "a model of external control, such as obtains in a colony or an occupied country" and Condition 4 are on p. 29; "Conditions 2 and 4 together correspond to the usual concept of consumer's sovereignty … citizens' sovereignty", Condition 5 and "There is normally an element of consent" are on p. 30. All as quoted.
- *Computed, and recomputed independently.* Friendship societies for n ≤ 7: 1, 0, 1, 0, 15, 0, 105, each with a universal friend. These are also the counts the theorem predicts: n choices of centre times the (n−2)!! ways of pairing the rest. On that formula the article's own figure 1 (n = 9) belongs to a family of 945 labelled societies (not computed). The extension from a ring of five runs 5 → 10 → 20 → 100, never giving two common friends. Arrow with three proposals: 13, 32, 117 and 1006 rules for one to four voters, split by the number of rankings returned exactly as in the pass's table, with v sovereign rules, all dictatorships. Two proposals: 1, 4, 18 and 166 sovereign fair rules. These are Dedekind's numbers 3, 6, 20 and 168 less the two constant rules, which is an outside check on the method. Condorcet cycles: 12 of 216 and 540 of 7,776. Black's condition gives transitive majorities in every case tried. The pass's two scripts, rerun, print the same tables.
- *The spectral argument* (the pass's own) is correct as written. The eigenvalue of A² on the vector of ones is n + k − 1 = k², since n = k² − k + 1.
- *The argument that axiom II is Conditions 2 and 3 together* holds for strict rankings. One direction is immediate. For the other: raise x just above y for each newcomer to the group preferring x to y; Condition 2 keeps x ahead, and Condition 3 carries the verdict to any state with the same pattern on that pair.
- *The figures.* Observed: `p47-fig1-reseau-amitie.png` shows a, b and c as mutual friends, each with further couples and dotted continuations, which is the argument of figure 2. `p47-fig2-reseau-amitie-impossible.png` shows a alone with four couples, labelled b, c and d, e, which is figure 1. The files are exchanged relative to their captions and the text. Whether the print had them so is still unsettled.

**What does not hold as stated.**

1. *The 1966 proof, as printed, says too much, and the pass softens this without saying so.* Erdős, Rényi and Sós write that "there would exist a one-to-one mapping between points and lines such that no line contains the point corresponding to it, and such a mapping is known [5] to be impossible" (p. 235). Read literally, that is false. The pass's own fifth example is a counter-example: in the plane of seven points, send i to the line {i+1, i+2, i+4}. The difference set {1, 2, 4} makes these seven sets the lines, and no line contains its own point (computed in both scripts). What their argument really produces is a mapping that is also *symmetric*: P_j lies on the line of P_i exactly when P_i lies on the line of P_j, because friendship is mutual. That is a polarity, and it is a polarity without absolute points that Baer's paper is about (title: "Polarities in finite projective planes"; the paper itself not read). The pass writes "Baer's theorem, as the 1966 paper uses it, says such an arrangement cannot be *symmetric*". The substance is right, but the word "symmetric" is the pass's repair; the paper does not have it. This strengthens the pass's point about axiom I: the printed proof leaves reciprocity tacit at the very step where it is needed.
2. *"Condition 4 ↔ axiom I" needs Arrow's own qualification.* On p. 29, straight after Condition 4, Arrow writes: "Condition 4 is stronger than need be for the present argument. … All that is required really is that there be a set S of three alternatives such that the choice between any pair is not constrained in advance". The pass's enumerated finding, that the two readings of sovereignty select the same rules, is in effect this remark, and the remark should be cited for it. The same page also says that when individual orderings are known in advance to conform to "socio-ethical norms", "this requirement may involve a weakening of Condition 1", which is discussed in chapter VII. That is a second place, besides p. 24, where Arrow himself proposes weakening the article's "uniqueness of the rule for every state of opinion". Chapter VII was not read.

**What is missing.**

- Kreweras gives the size of the search space, which the pass omits: "a priori (ω!)^((ω!)^v) règles possibles" and, for ω = 3, v = 2, "636 règles concevables" (p. 29). The text layer garbles the exponent; it is presumably 6^36, and needs checking against the page image. Axiom II alone cuts these to 32 rankings-valued rules (computed), and the two axioms to 2. That is a measure of how much work the axioms do.
- Barbut's preface says no rule satisfies both requirements, "y compris celle qui consiste à ne pas avoir de règle" (p. 25). That is the nearest thing in the sources read to "indecision", but it is not the phrase. Where the heading's «&nbsp;indécision collective&nbsp;» comes from is still not found.
- *Not reached*, again: Wilf (fn-1); Monjardet 1971 (fn-5). A web search on title, journal and year returned only Monjardet's other papers (the 1967 colloquium paper, the 1978 proof). Baer 1946 was not read.

**Verdict.** Every quotation checked is exact, and every number reproduces under an independent method. One sentence attributes to the 1966 paper a qualification it lacks; the paper's sentence, as printed, is refuted by an example in the pass itself. One mapping wants Arrow's own remark on Condition 4 beside it. Nothing else needs correcting.

### 2026-11-28 | claude-code | pass

**Thread taken:** enumerate rules whose collective result may contain ties (Arrow's own setting), to see whether the two readings of sovereignty still agree.

**Why it matters.** Kreweras warns that Arrow's theorem "porte en réalité non sur les ordres stricts mais sur les préordres complets" (p. 31, as recorded in [the source note](../sources/kreweras-decisions-collectives.md)), and Arrow's "ordering" allows ties (Axioms I and II, p. 13, as recorded in [the source note](../sources/arrow-social-choice.md)). The article's "ranking" does not say which it means. The earlier enumeration covered strict collective results only. This pass lets the collectivity be indifferent and asks what the two axioms then force. The quotations here are taken from the source notes, which were made from the scans; this pass did not reopen the scans.

**The setting, stated exactly.** Three proposals a, b, c. Individuals rank them strictly, as in Kreweras (p. 27); individual ties are not admitted, so this is still only half of Arrow's setting. The collective result is one of the 13 complete preorders. Axiom II, as Kreweras words it, speaks only of strict collective preference ("conduit à ce que la collectivité préfère x à y", p. 29). With strict individual rankings, the state of opinion on a pair {x, y} is the set S of voters who prefer x to y, and the axiom then says: x is put strictly first exactly when S belongs to an upward-closed family P_xy; y is put strictly first exactly when the complement of S belongs to an upward-closed family P_yx; otherwise x and y are tied. A rule is three such pairs of families, kept if its result is a complete preorder in every state of opinion. Three readings of axiom I are compared: every one of the 13 preorders is returned (Kreweras's surjectivity, taken literally); every one of the 6 strict rankings is returned; and Arrow's Condition 4, that the rule is not imposed, where "imposed" means that for some pair x, y, "x R y for any set of individual orderings" (Definition 5, p. 28).

**Computed** (`python3 lines/two-theorems-of-dictatorship/ties.py 3`, about 40 seconds):

| voters | ways to settle one pair, ties allowed | rules obeying II, result always a preorder | return all 13 preorders | return all 6 strict rankings | not imposed (Arrow) | of those, dictatorships |
|---|---|---|---|---|---|---|
| 1 | 6 | 32 | 0 | 1 | 1 | 1 |
| 2 | 20 | 117 | 0 | 2 | 2 | 2 |
| 3 | 168 | 1006 | 0 | 3 | 3 | 3 |

Three things follow, for these sizes.

1. *The theorem survives ties.* Whether sovereignty is read as "every strict ranking is attainable" or as Arrow's "not imposed", the rules that remain are exactly the v dictatorships, and a dictatorship over strict individual rankings never produces a tie. Allowing the collectivity to be indifferent opens no escape: no fair, sovereign rule ever uses the indifference it is permitted.
2. *Kreweras's surjectivity, read over preorders, is unsatisfiable.* No rule obeying II returns all 13 preorders. So if the article's "ranking" admits ties and "excludes no collective choice a priori" means every preorder must be attainable, axioms I and II have no common model at all, dictatorships included (a dictator over strict voters never returns a tie). The reading of sovereignty that makes the article's theorem true is therefore one of the other two; Kreweras avoids the question by keeping everything strict.
3. *An unexpected count.* The numbers 32, 117 and 1006 are, exactly, the numbers of strict rules found by `arrow.py` for 2, 3 and 4 voters (the table of the first pass). The same holds one row up: the 6, 20 and 168 ways of settling one pair with ties are the numbers of upward-closed families on 2, 3 and 4 voters, which is a known identity (a monotone map from the subsets of v voters to the three values "against, tie, for" is a pair of nested monotone maps to two values, which is one monotone map on v + 1 voters). The script tests whether the correspondence carries over to whole rules. Add a phantom voter p, and let "x before y" be carried by S together with p when the tied rule gives x at least a tie, and by S alone when it gives x strictly first. For v = 1, 2, 3 every rule with ties is sent to a different strict rule on v + 1 voters, and every strict rule is reached. *Observed for these sizes:* a fair rule with ties on v voters is the same thing as a fair strict rule on v + 1 voters, one of whom is a phantom. *Hypothesis:* this holds for every v. It was not proved here; the step that would need proving is that "transitive with ties, for every strict state of v voters" coincides with "acyclic for every strict state of v + 1 voters".

**Our reading of point 3.** Under the correspondence, each of the v + 1 dictatorships on the larger society has a counterpart. Those of real voters are the v dictatorships of the table. The phantom's dictatorship is the rule that ties everything, in every state of opinion: the collectivity is never moved by anyone. It obeys axiom II trivially and is excluded only by sovereignty (in Arrow's terms it is imposed, since x R y always holds). So the indifference that ties make available is, in this precise sense, a dictatorship of nobody. That gives a reading of the heading's phrase which the first pass did not have: «&nbsp;théorème de l'indécision collective&nbsp;» names the third outcome which the axioms leave once sovereignty is dropped, a collectivity which decides nothing, beside the collectivity which decides as one of its members. This is our reading, offered as a candidate; it is not evidence of where the phrase came from, which is still not found.

**Correspondence, with its register.** The phantom voter is a **model**: a bijection between two finite sets of rules, observed for three sizes, with its assumptions stated (three proposals, strict individuals, axiom II as above). It is not shown to be an identity in general. Applying it to this repository ("a participant who abstains is a phantom dictator") would be **analogy** only: nothing here forms a collective preorder.

**What could not be done.**

- Four voters with ties were not enumerated: the pair-rules number 7,581 (the Dedekind number for five), and the loop as written would take hours in Python.
- Individual ties (the other half of Arrow's setting) were not admitted. With them the state of opinion on a pair is no longer one set S but two, and the reduction above does not apply as it stands.
- Wilson's theorem of 1972 on rules without the Pareto condition, which is the known general statement in this neighbourhood, is a lead from memory and was not read (see "Leads").

### 2026-11-28 | claude-code | reading

**Of the second pass of 2026-11-28 (ties).** A cold reading: the sources were reopened, not the source notes, and the script was rerun; a second script with its own encoding was written to test the one claim the pass left open.

**What holds.**

- *Kreweras's axiom II.* The wording the pass encodes is on p. 29 of the Numdam scan (text layer, re-extracted for this reading): «&nbsp;si le jeu de la règle à partir d'un certain état de l'opinion conduit à ce que la collectivité préfère x à y, et si dans un nouvel état tous ceux qui individuellement préféraient x à y continuent à faire de même, alors le jeu de la règle à partir de ce nouvel état doit encore conduire la collectivité à préférer x à y&nbsp;». It speaks only of strict collective preference, as the pass says. The encoding is right, and it is slightly stronger than the pass claims for it. Applied with a state whose coalition on {x, y} is the same as before, the axiom makes "x strictly before y" depend on that coalition alone; applied with x and y exchanged, so does "y strictly before x"; so the tie, being neither, depends on it alone too. Independence for the whole three-way outcome therefore follows from Kreweras's single axiom and need not be assumed beside it.
- *Arrow's Definition 5*, read from the page image of p. 28 (Cowles scan, second edition): "A social welfare function will be said to be imposed if, for some pair of distinct alternatives x and y, x R y for any set of individual orderings R₁, …, Rₙ, where R is the social ordering corresponding to R₁, …, Rₙ." Arrow adds on the same page that x R y always "is equivalent to asserting that y P x never holds". The script's test (one pair-rule never negative, or never positive) is that definition, restricted to strict individual orderings, a restriction the pass states.
- *The numbers.* `python3 lines/two-theorems-of-dictatorship/ties.py 3` was rerun (90 seconds here) and printed the pass's table exactly: 6/20/168 pair-rules, 32/117/1006 rules, none returning all 13 preorders, 1/2/3 returning all six strict rankings and the same 1/2/3 not imposed, all dictatorships; and for v = 1, 2, 3 the phantom images are distinct and exhaust the strict rules on v + 1 voters. 6, 20, 168 and 7,581 are the Dedekind numbers for 2 to 5, as the pass says.
- *Independent check* (`python3 lines/two-theorems-of-dictatorship/phantom_check.py 2`, about one second). Rules are evaluated on whole profiles, with no code shared with `ties.py` or `arrow.py`. For v = 1 and 2 it finds 32 and 117 rules with ties and 32 and 117 strict rules on one voter more, and confirms that the two maps below are inverse bijections between them.

**What the pass left open, now closed: the phantom voter holds for every v.** *Our argument*, written out here; the script above checks it for v ≤ 2 and `ties.py` for v ≤ 3.

Let F be a rule with ties on v voters, obeying axiom II, whose result is a complete preorder in every state of strict opinion. Let G be the rule on v + 1 voters which takes F's preorder of the v real voters and breaks each of its ties by the phantom's ranking. That is the pass's map, put another way: with the phantom on x's side, x goes first when F gives x at least a tie; with the phantom on y's side, x goes first only when F puts x strictly first. A complete preorder whose ties are broken lexicographically by a strict ranking is a strict ranking, so G returns a strict ranking in every state of v + 1 voters. G obeys axiom II: it is monotone in the real voters because F is, and in the phantom because "x strictly first" implies "x at least tied".

Conversely, let G be a strict rule on v + 1 voters obeying axiom II, with a strict ranking always as result. Read F back: x strictly before y when G puts x first even with the phantom against it; y strictly before x symmetrically; a tie when G simply follows the phantom. Monotonicity in the phantom makes these three cases exclusive and exhaustive. Write x R y for "G puts x first when the phantom is on x's side". If x R y and y R z, give the phantom the ranking x, y, z: on {x, y} and on {y, z} it is on the side of the first, so G puts x before y and y before z, hence x before z by transitivity, with the phantom on x's side: x R z. So F's result is a complete preorder in every state of v voters. The two constructions undo each other, because a pair-rule of G depends only on the real coalition and the phantom's side.

The step the pass named as the one needing proof ("transitive with ties … coincides with acyclic for v + 1") is therefore crossed by lexicographic tie-breaking, not by a counting argument. Nothing in it uses the number three: the correspondence holds for any finite number of proposals, any v, and strict individual rankings. Its register changes from **model observed for three sizes** to **identity** under the stated assumptions (strict individuals, axiom II as Kreweras words it, transitivity of the result). The pass's reading of the rule that ties everything as the phantom's dictatorship is now exact: it is the image of the strict rule in which only the phantom counts.

**What the pass understated: points 1 and 2 are not confined to small sizes.** *Our argument*, resting on one step not checked here against a printed page. A rule that is not imposed in Arrow's sense, and obeys axiom II, satisfies the Pareto condition on strict profiles: for each x, y there is a state with x strictly first, and by axiom II raising every voter to x over y keeps it so. Arrow's theorem in its strict-domain form (Pareto and independence on all strict profiles of at least three proposals force a dictator) then gives a voter i whose every strict preference society follows; with strict individuals that fixes the whole collective result, which is therefore never a tie. So point 1 (the dictatorships are all that remain) holds for every v, and point 2 follows from it for every v: a rule returning all 13 preorders returns all six strict rankings, so it is not imposed, so it is a dictatorship, so it never returns a tie. The pass presented these as observations for v ≤ 3 and the second as independent of the first. The step taken on trust is the strict-domain form of Arrow's theorem: Arrow's own Condition 1 (as recorded in the source note) admits individual ties, so his printed proof does not apply word for word; whether it uses only strict profiles was not checked.

**What is missing.** The reading of "imposed" as the third interpretation of sovereignty is Arrow's; the article's «&nbsp;n'exclure a priori aucun ordre de préférence collectif&nbsp;» is Kreweras's surjectivity (p. 29, confirmed), so of the pass's three readings the article's own words fit "all 13" when ties are allowed, the reading that has no model. That sharpens the pass's point 2 into a remark about the article: if its "ranking" admits ties, the two axioms have no model, the dictatorships included, and the count "exactly v" fails; only Kreweras's restriction to strict orders, which the article does not mention, makes the "exactly v" true.

**Register.** Proof of the correspondence: our argument, checked by two programs. Points 1 and 2 for every v: our argument, conditional on a standard theorem cited from memory. Reading of the phrase «&nbsp;indécision collective&nbsp;»: still a candidate, not evidence of origin.

### 2026-11-28 | claude-code | pass

**Thread taken:** under the phantom identity, what is Arrow's "not imposed" for a rule F with ties, read as a condition on the strict rule G on v + 1 voters; and does Kreweras's theorem on v + 1 voters then give point 1 of the second pass directly, without the strict-domain form of Arrow's theorem that the last reading took on trust? A second, smaller thread was closed on the way: Kreweras's count of conceivable rules.

**Sources reopened.** Kreweras 1963, from the Numdam PDF (`MSH_1963__2__25_0.pdf`): p. 29 read from the page image, pp. 30–31 from the text layer. Arrow's Definition 5 (p. 28) is used as quoted from the page image in the reading of 2026-11-28; it was not reopened here.

**Kreweras's count, as printed** (p. 29, page image): «&nbsp;Notons en passant qu'il y a a priori (ω!)^((ω!)^v) règles possibles. Comme nous supposerons (hypothèse essentielle) que ω ⩾ 3, et aussi que v ⩾ 2 (sans quoi il n'y aurait pas de problème), il nous faut chercher f, dans le plus simple possible de tous les cas, parmi 6^36 règles concevables (6^36 = nombre de 29 chiffres)&nbsp;». So the thread's presumption holds: ω = 3, v = 2 gives (3!)^((3!)^2) = 6^36, and 6^36 = 10,314,424,798,490,535,546,171,949,056, which has 29 digits, as printed. (The text layer of the scan renders the exponent as "(00 ! ) v" and "636"; only the image is legible.)

**What Kreweras's proof assumes** (pp. 29–31). The statement is for any v ⩾ 2 and ω ⩾ 3, strict individual orders and a strict collective order, axioms I (surjectivity) and II. The proof has four steps: (A) unanimity is decisive for every preference, using axiom I alone through the surjectivity of f; (B) a group decisive for one preference is decisive for all, a «&nbsp;noyau dictatorial&nbsp;»; (C) of any partition of V into two groups, one is a dictatorial core; (D) any dictatorial core not reduced to one individual splits into two groups one of which is again a core, «&nbsp;et l'on conclut ainsi de proche en proche à l'existence d'un dictateur individuel&nbsp;» (p. 31). Every state of opinion the proof constructs is a profile of strict orders, and nothing in it depends on the size of v beyond finiteness. So Kreweras's theorem, as printed, applies to any strict rule on any finite number of at least two voters.

**The characterisation** (*our argument*; checked for v ⩽ 3 by `imposed.py`). Let F be a rule with ties on v voters, obeying axiom II and always returning a complete preorder, and G its image under the phantom (F's preorder, ties broken by the phantom's ranking). Write N for the set of all v real voters and p for the phantom.

1. *F is not imposed exactly when unanimity is strictly obeyed.* If F is not imposed, then for each ordered pair x, y there is a state with x strictly before y (otherwise y R x always, which is Arrow's "imposed"); moving every voter to prefer x to y keeps it so, by axiom II. Hence in the unanimous state on {x, y}, F puts x strictly first. Conversely, if unanimity is strictly obeyed in both directions of every pair, neither x R y nor y R x holds always. This is the Pareto step of the last reading, now an equivalence.
2. *Read on the side of G*, "F puts x strictly first when all of N prefer x" is, by the construction, "G puts x first when all of N prefer x and the phantom prefers y". So: **F is not imposed exactly when, in G, the real voters together beat the phantom on every pair; equivalently, the phantom alone is decisive (in Kreweras's sense, p. 30) for no preference.**
3. The weaker condition, that unanimity is never reversed (F gives x at least a tie when all of N prefer x), reads on G's side as "G puts x first when all v + 1 voters prefer x", which is step (A) for G. Under axiom II it is equivalent to G's surjectivity onto the strict rankings (a unanimous profile on any ranking returns that ranking; conversely, surjectivity and axiom II give step (A), as Kreweras shows). So **Kreweras's sovereignty for G is exactly weak unanimity for F.**

**Point 1 for every v, from Kreweras alone.** Suppose F is not imposed. By 2, G puts x first whenever the real voters prefer x, whatever the phantom does, so in particular when all v + 1 voters do: G is surjective (3). G obeys axiom II and returns a strict ranking always (reading of 2026-11-28). Kreweras's theorem on v + 1 ⩾ 2 voters, ω ⩾ 3, makes G the dictatorship of one voter d. If d were the phantom, then in the state where the phantom prefers y and all real voters prefer x, G would put y first, contradicting 2. So d is a real voter, and reading F back (x strictly first when G puts x first even with the phantom against it; a tie when G follows the phantom), F puts x strictly before y exactly when d prefers x, and never returns a tie. **The rules with ties that obey axiom II and are not imposed are exactly the v dictatorships, for every v ⩾ 1 and every finite number of at least three proposals.** Point 2 follows as the last reading said: a rule returning all 13 preorders returns all six strict rankings, hence is not imposed, hence is a dictatorship, hence never ties, a contradiction.

So the step the last reading took on trust, the strict-domain form of Arrow's theorem, is not needed: the whole result rests on Kreweras's printed proof (pp. 30–31) and on the phantom identity, proved in that reading. The case v = 1 is covered too, since G then has two voters, which is Kreweras's v ⩾ 2.

**A classification that falls out.** By 3, the rules F with ties that obey axiom II and in which unanimity is never reversed correspond to the surjective strict rules G on v + 1 voters, which by Kreweras are the v + 1 dictatorships. Their images are the v dictatorships of real voters and, for the phantom's dictatorship, the rule that ties everything. *Our argument, for every v; computed for v ⩽ 3:*

`python3 lines/two-theorems-of-dictatorship/imposed.py 3` (about 40 seconds):

| voters | rules (axiom II, preorder) | not imposed ⇔ unanimity strictly obeyed | all six strict rankings ⇔ not imposed | not imposed | unanimity never reversed |
|---|---|---|---|---|---|
| 1 | 32 | holds for every rule | holds for every rule | 1, a dictatorship | 2 = 1 dictatorship + tie-everything |
| 2 | 117 | holds | holds | 2, dictatorships | 3 = 2 + tie-everything |
| 3 | 1006 | holds | holds | 3, dictatorships | 4 = 3 + tie-everything |

**Our reading.** Under the identity, Arrow's two forms of sovereignty sort the phantom out cleanly. Kreweras's surjectivity, carried to G, still admits the phantom as a dictator, and its image is a collectivity that is never moved by anyone. Arrow's "not imposed" is precisely the clause that dethrones the phantom: it says that the real voters, all together, outweigh the one voter who is not there. This sharpens the candidate reading of «&nbsp;théorème de l'indécision collective&nbsp;» given in the second pass: among the rules that never reverse a unanimous opinion, the axioms leave exactly one alternative to dictatorship by a member, and it is the collectivity that never decides. It remains a reading, with no evidence that the article meant it.

**Correspondence, with its register.** The characterisation (1–3) and the classification are **identities** between finite sets of rules, under stated assumptions: strict individual orders, axiom II as Kreweras words it, a complete preorder as result, Arrow's Definition 5 for "imposed". The use of Kreweras's theorem is from the printed proof, read here; the phantom identity is the reading's proof, not reread from scratch. "The phantom is the participant who is not there", applied to this repository, would be **analogy** and nothing more.

**Leads touched.** The lead on Wilson (1972) says that without the Pareto condition, independence and non-imposition leave a dictator, an inverse dictator or the null rule. The classification above is a different statement (weak unanimity in place of non-imposition, monotone independence in place of independence) and neither confirms nor refutes the lead, which stays.

**What could not be done.** Four voters (7,581 pair-rules) were not enumerated. Individual ties are still not admitted.
