---
title: The Asocial Automaton and Acentric Systems
date: Nov 2026
desc: Pierre Rosenstiehl and Jean Petitot (1974), in English
order: 2
---

> English translation of «&nbsp;Automate asocial et systèmes acentrés&nbsp;», *Communications*, no. 22, «&nbsp;La nature de la société&nbsp;», 1974, pp. 45–62 ([doi:10.3406/comm.1974.1337](https://doi.org/10.3406/comm.1974.1337)). The [original French text](automate-asocial-original) is reproduced alongside. Page numbers of the printed edition are given in the margin; footnotes, numbered by page in the original, are numbered continuously here. The figures are the original artwork, with French labels; translated captions are given beneath them.

## Introduction

<a class="folio" id="p45" href="#p45" title="p. 45">45</a>The authors make a case for the language of acentrism.

It would be simplistic to think that the hierarchical concepts imposed by those who exercise power genuinely correspond to the nature of things. Biological organisms, animal “societies”, as they are called, and human “hordes” of every kind reveal, on closer inspection, centres more or less everywhere, or, in the limiting case, an absence of any centre. The history of artificial organisms is revealing too. Driven by the prevailing myth of hierarchy, the first architects of electronic machines conferred all power on a single central organ. Ironically, however, this central organ very quickly became congested, and one began to dream of an acentric computing factory, rather like the brain, which would perform numerous operations in parallel, spread over a vast terrain, on the basis of local initiatives whose coordination would remain to be devised. Equally symptomatic is the present confrontation of our technological society with hypercentralised automatic information systems: when these are introduced into increasingly deep levels of social life, as in police files on persons, the social body rejects them as asocial intruders.

To assist in conceptualising *acentric systems*, the authors turn to a notion from the theory of algorithms: *networks of finite automata*. Since the aim of this article is to unsettle the imagery of command trees, the mathematical discussion into which we venture here will make no great technical claims, but will serve rather as a hygienic metaphor, the limits of which will, moreover, be discussed in conclusion.

## 1. Two theorems of dictatorship

Let us begin with the antithesis, by setting out two famous problems whose solutions may seem rather disappointing.

### <a class="folio" id="p46" href="#p46" title="p. 46">46</a>a. *The friendship theorem (Erdős, Rényi, Sós)*<sup class="fn"><a href="#fn-1" id="fnref-1">1</a></sup>.

A society consists of a set of individuals $`a`$, $`b`$, $`c`$, ..., on which a relation of friendship is defined, obeying only the following axioms:

I.
:   If $`a`$ is a friend of $`b`$, $`b`$ is a friend of $`a`$ ($`a`$ and $`b`$ are thus either friends of one another or not friends).

II.
:   Any two individuals (whether friends or not) have *exactly* one friend in common.

We ask under what conditions such a society exists, and what form its friendship network takes.

We can proceed by trial and error. Consider an individual $`a`$. This individual has a certain number of friends $`b`$, $`c`$, $`d`$, $`e`$, ... Let $`b`$ be one of these; by (II), $`a`$ and $`b`$ have a common friend, $`c`$ for example; similarly, $`d`$ and $`a`$ have a common friend, distinct from $`b`$ and $`c`$ by (II), $`e`$ for example, and so on. It follows that the friends of $`a`$ are even in number and organised in pairs of friends $`(b, c)`$, $`(d, e)`$, ... Let us, for instance, give $`a`$ four pairs of friends, as shown in figure 1, and we already have an example of a society satisfying the axioms.

But can $`b`$, $`c`$, $`d`$, $`e`$, ..., in turn, like $`a`$, have more than two friends? This is what we attempt to sketch in figure 2. For example, $`b`$ would have as friends $`a`$, $`c`$, $`i`$, $`j`$, ..., which leads us to add further individuals (in addition to those shown in the figure): the common friends of $`d`$ and $`i`$, $`d`$ and $`j`$, $`e`$ and $`i`$, $`e`$ and $`j`$, ...; let $`l`$, for example, be the common friend of $`d`$ and $`i`$; $`l`$ and $`c`$ have a common friend who is neither $`a`$ nor $`b`$; $`l`$ is therefore itself surrounded, like $`b`$ and $`a`$, by more than two friends. Ultimately, it appears that each individual to be added to figure 2 would have to be connected to a friend of $`a`$, $`b`$ and $`c`$ respectively, all three distinct from these, and that these added individuals would also have to be suitably connected to one another. Can this be done? Here intuition fails us; with a little mathematics<sup class="fn"><a href="#fn-2" id="fnref-2">2</a></sup> one proves that it will not be possible to construct such a society. Hence the *friendship theorem:*

*If in a society any two individuals have exactly one friend in common, then there exists an individual who is a friend of all the others.*

In other words, the friendship graph is necessarily of the type shown in figure 1, and not of a uniform type, as we were attempting to conceive in the reasoning based on figure 2.

Let us leave it to sociologists to find a label for the universal friend of this society of pairs: master, confessor, physician ... ideas strangely far removed from the initial axioms.

### b. *The theorem of collective indecision (Arrow)*<sup class="fn"><a href="#fn-3" id="fnref-3">3</a></sup>.

A society sets out to make collective choices reflecting the preferences of all its individuals. More precisely, it is a question of ranking a finite number of proposals, say A, B, C, ..., which the individuals have already ranked, each according to their own individual preference; the set of these individual opinions constitutes <a class="folio" id="p47" href="#p47" title="p. 47">47</a>

<figure class="plate">
<img src="../images/automate-asocial/p47-fig1-reseau-amitie.png" alt="Fig. 1. A friendship network.">
<figcaption>Fig. 1. <em>A friendship network.</em></figcaption>
</figure>

<figure class="plate">
<img src="../images/automate-asocial/p47-fig2-reseau-amitie-impossible.png" alt="Fig. 2. An impossible part of a friendship network.">
<figcaption>Fig. 2. <em>An impossible part of a friendship network.</em></figcaption>
</figure>

<a class="folio" id="p48" href="#p48" title="p. 48">48</a>what is called a state of opinion. The collective choice must be derived from the state of opinion according to a rule established *once and for all*. Naturally, the rule is expected to reflect<sup class="fn"><a href="#fn-4" id="fnref-4">4</a></sup> the state of opinion; more precisely, it is required to satisfy two axioms:

I.
:   axiom of collective sovereignty: the rule excludes no collective choice *a priori*,

II.
:   axiom of fairness towards individuals: if, for a given state of opinion, the rule concludes that A is collectively preferred to B (to take an example), then for any change in the state of opinion in which those who individually preferred A to B continue to do so, A must remain collectively preferred to B.

Consider a rule obeying both axioms. We call a *decisive group for the preference of A over B* (we say for the ordered pair (A, B)) a non-empty set of individuals which is the set of individuals who prefer A to B individually, in a state of opinion for which the rule concludes that A is collectively preferred to B.

It is then proved that:

*a*)
:   The collectivity is a decisive group for every pair of proposals (unanimity),

*b*)
:   any decisive group for one pair of proposals is decisive for every other pair and therefore constitutes a dictatorial core,

*c*)
:   for every partition of a dictatorial core, and of the collectivity in particular, into two groups, one of the groups is a dictatorial core.

It follows that there is a dictatorial core consisting of a single individual. Hence the *dictatorship theorem*:

*A society which imposes the axioms of collective sovereignty and of fairness towards individuals on its rule of collective decision is a society under a dictatorial regime, that is, one which identifies every collective choice with the individual preference of one of its members, chosen once and for all.*

## 2. Fluidity and acentrism

The two theorems above show that certain problems of organisation, whose formulation is entirely non-hierarchical, admit as their sole solution an entirely hierarchical one.

Their social significance must not be exaggerated, still less, obviously, should they be invoked to vindicate a natural centralisation. On the one hand, they proceed from rather rigid axioms (the uniqueness of the common friend and the uniqueness of the rule for every state of opinion<sup class="fn"><a href="#fn-5" id="fnref-5">5</a></sup>), which poorly reflect real situations. On the other hand, it is easy to exhibit theorems of “perfect democracy” as well. We shall come to these in the next section.

It is undeniable, however, that the customary practice is to regard the notion of centralisation as a kind of necessary correlate of the notion of system or organisation, <a class="folio" id="p49" href="#p49" title="p. 49">49</a>and this practice no doubt stems from the difficulty we have in conceiving of the *regulation* that ensures the coherence and stability of a social form. To accept the primacy of hierarchical structures is to privilege arborescent structures, to consider that the circulation of information must unfold like a river (against the current in the case of directive information).

The arborescent form can be made explicit topologically. As R. Thom indeed notes, strict centralism (that of “military societies” in which a single leader commands subordinates who are all equivalent) is the simplest solution to the problem of the stability of societies considered as “metabolic” forms (endowed with regulation). It can be described as follows: “Each individual occupies a determinate position within it and regulates their movement so that the overall form of the society is preserved, as is their position in the whole. It is clear that the global invariance of the spatial body requires permanent interaction between each individual and the individuals surrounding them. Since the circulation of information, considered as a fluid, must be structurally stable, the simplest way to achieve this is to make it a *gradient* flow; a positive function $`u`$, authority, will be defined on the social body, vanishing at the boundary, and each individual will be required to regulate their movement according to the nearest individual situated on the trajectory of the gradient of $`u`$, for higher values of $`u`$<sup class="fn"><a href="#fn-6" id="fnref-6">6</a></sup>. The function $`u`$ must have at least one maximum<sup class="fn"><a href="#fn-7" id="fnref-7">7</a></sup>; the individual situated at this point is the leader, because they can take directives only from themselves. Since delays in the transmission of directives can have a disastrous effect on global stability, the function $`u`$ cannot admit any critical point other than the maximum personified by the leader. It follows that the social body is a ball<sup class="fn"><a href="#fn-8" id="fnref-8">8</a></sup>, subject to monarchical direction<sup class="fn"><a href="#fn-9" id="fnref-9">9</a></sup>.” If the flow is a gradient flow, with a trajectory proceeding in the direction of decreasing potentials, there can be no *closed* trajectories.

If we pass from the continuous representation evoked here to a discrete representation, this property becomes characteristic of arborescent structures, since, by definition, a tree is a (connected) graph without cycles.

The following observations can be made about the arborescent model:

I.
:   In any system an individual regulates their movement only in relation to their active “neighbours”, that is, those liable to transmit directives to them; yet in a hierarchical system the individual admits only one active neighbour, their hierarchical superior. In their behaviour, therefore, an individual disregards any alter ego on the same level.

II.
:   In a hierarchical system the channels of transmission are pre-established: the tree precedes the individual, who is incorporated into it at a precise position, a functional position.

III.
:   <a class="folio" id="p50" href="#p50" title="p. 50">50</a>The only individuals who are interchangeable are those on the same level and, dually, the channels of transmission connect individuals whose functions are *discernible*.

At the opposite extreme from military societies are the so-called “fluid” societies, the simplest example of which is a cloud of mosquitoes: “Each individual in the group moves randomly until it sees all its fellows in the same half-space; it then hastens to alter its movement so as to re-enter the group. Here, stability is ensured ‘catastrophically’ by a barrier that ensures a discontinuity in behaviour<sup class="fn"><a href="#fn-10" id="fnref-10">10</a></sup>.” Note that in such a cloud:

I.
:   Each individual regulates its movement in relation to numerous occasional “neighbours”, all of whom are its alter egos.

II.
:   The neighbourhood relation is fluid, and no network pre-exists the individuals.

III.
:   All individuals are interchangeable.

IV.
:   The regulation ensuring the stability of the system requires a certain statistical density of individuals.

A *hierarchically organised human society* is obviously neither fluid nor military. It is intermediate and admits both types of regulation. All the individuals hierarchically dependent on the same decision-making centre form (together with that centre) a “ball subject to monarchical direction”, and together (excluding the centre) they form a “cloud”. To guarantee the overall stability of the system, that is, to exclude any possibility of a cycle, each cloud must therefore be separated by a kind of shock wave both from the other clouds and from the other levels. The discontinuities in behaviour which “catastrophically” ensure the stability of the various clouds are produced by ideology and maintained by repression. This means that hierarchical societies are, so to speak, *locally fluid*<sup class="fn"><a href="#fn-11" id="fnref-11">11</a></sup>.

Having briefly described the general morphology of a hierarchical society, we must now study its performances. A performance is a regulated set of operations carried out in response to the circulation of information. In a locally fluid society the situation can (ideally) be described as follows. Given a cloud, each of its individuals operates on the basis of a distribution of tasks originating from the associated decision-making body, which gathers together and totalises the partial results. These results are produced independently of one another.

*The theory of acentric systems* (networks of finite automata) aims to provide models of abstract organisations more subtle than locally fluid organisations, by making explicit the extent to which global results can be achieved *without recourse to any centre* by a cloud, *provided that it has a minimum of organisation (as a connected network)*. The individuals no longer operate independently of one another, but regulate their movement according to the information they receive from their “neighbours”.

In an acentric system the circulation of information is defined by a graph and differs from hierarchical circulation in two respects:

- the graph has no reason to be a tree; indeed, it may be arbitrary;

- <a class="folio" id="p51" href="#p51" title="p. 51">51</a>each line of information is bidirectional;

- the individuals are *all* interchangeable.

We see, then, that the primary difference between a centred and an acentric system arises from the fact that graphs other than trees are permitted. The system will be completely acentric if the vertices of the associated graph are indiscernible.

<figure class="plate">
<div class="plate-row">
<figure><img src="../images/automate-asocial/p51-systeme-totalement-centre.png" alt="completely centred system"><figcaption>completely centred system</figcaption></figure>
<figure><img src="../images/automate-asocial/p51-systeme-totalement-acentre.png" alt="completely acentric system"><figcaption>completely acentric system</figcaption></figure>
</div>
</figure>

## 3. The *Firing Squad* theorem

We shall explain the operation of networks of finite automata by starting from the famous *Firing Squad* problem, whose mathematical history has had many twists and turns, culminating in a definitive victory of acentrism over hierarchy.

Consider $`n`$ individuals (soldiers) arranged in a line, whom we wish to bring *all together* (at the same unit of time) into the “fire” position (we shall call it the “fire” state), a position *new to all* (none must have assumed it during any earlier unit of time). The obvious solution suggested by the title of the problem is to introduce a general, a decision-making centre external to the line, giving a common order as shown in figure 3. This situation has been sufficiently discussed above.

<figure class="plate">
<img src="../images/automate-asocial/p51-fig3-firing-squad.png" alt="Fig. 3. Firing Squad. (Labels: Général = general; soldats = soldiers; feu = fire.)">
<figcaption>Fig. 3. <em>Firing Squad.</em> (Labels: <em>Général</em> = general; <em>soldats</em> = soldiers; <em>feu</em> = fire.)</figcaption>
</figure>

<a class="folio" id="p52" href="#p52" title="p. 52">52</a>In 1964 E. F. Moore<sup class="fn"><a href="#fn-12" id="fnref-12">12</a></sup> proposed placing the general at the end of the line, with each soldier communicating only with their neighbours in the line, and only one of them communicating with the general. Each soldier (identical to every other soldier) would choose, at each unit of time, a state from a finite set of states; this choice would be made according to a systematic rule (transition rule), taking into account only the present state of the soldier and of their neighbours (or of their single neighbour, for the soldier at the end of the line). Mathematically, the soldier has become a finite automaton. At time 0 the soldier is asleep. Only the general awakens and initiates communicative activity among the soldiers (in a state other than the “fire” state, moreover, since the general, too, will have to enter that state only once). The conjecture, then, was whether, as the number $`n`$ of soldiers increased, the problem would remain solvable with a *constant* number of states, that is, with an individual of fixed intelligence (independent of $`n`$)<sup class="fn"><a href="#fn-13" id="fnref-13">13</a></sup>.

In 1966 a very complex but finite solution to this problem was proposed; in 1967 R. M. Balzer<sup class="fn"><a href="#fn-14" id="fnref-14">14</a></sup> proposed a solution with only eight states, which, to our knowledge, was never proved to be minimal; and in 1966 one of the authors<sup class="fn"><a href="#fn-15" id="fnref-15">15</a></sup> proved that the problem could dispense with a general at the end of the line, and even with the arrangement in a line: in any connected network organisation, in which any automaton can serve as initiator, the synchronisation problem remains solvable by a very elementary finite automaton.

Let us make two observations about the acentric Firing Squad problem:

I.
:   The graph governing the circulation of information is in a sense the opposite of the hierarchical graph (see figure 4). At every time $`t`$, an automaton reads the state of its neighbours.

<figure class="plate">
<div class="plate-row">
<figure><img src="../images/automate-asocial/p52-fig4a-graphe-hierarchique.png" alt="Hierarchical graph"><figcaption>Hierarchical graph</figcaption></figure>
<figure><img src="../images/automate-asocial/p52-fig4b-firing-squad-moore.png" alt="E. F. Moore’s Firing Squad"><figcaption>E. F. Moore’s <em>Firing Squad</em></figcaption></figure>
<figure><img src="../images/automate-asocial/p53-fig4c-firing-squad-reseau.png" alt="General Firing Squad on a network"><figcaption>General <em>Firing Squad</em> on a network</figcaption></figure>
</div>
<figcaption>Fig. 4: The three formulations of the <em>Firing Squad</em> problem</figcaption>
</figure>

II.
:   <a class="folio" id="p53" href="#p53" title="p. 53">53</a>The fact that an automaton at the initial time takes the initiative in activating the collectivity in no way implies the reintroduction of a hierarchy. On the one hand, the problem is indeed solvable for any graph and any initiator; on the other hand, an acentric network can be conceived so as to solve several problems at once, starting from different initiators.

III.
:   Time is discrete: if an automaton is the initiator at time $`t = 0`$, another automaton $`x`$ is asleep until time $`d(x)`$, where $`d(x)`$ is the length of the shortest path from $`x`$ to the initiator; the total computation time is a function of the number of automata in the network, and is obviously at least $`n`$ for a line of $`n`$ automata.

Let us work out a solution for a line of $`n`$ automata. The principle is to “mark” the one or two automata at the midpoint of the line, then to do the same on each of the two half-lines, and so on, until all the automata are simultaneously, for the first time, marked and surrounded by neighbours which are all marked. They then enter the “fire” state.

To construct marks, let us imagine the concept of a signal propagating at speed $`m`$ ($`m`$ an integer) along a path: an automaton on the path is in state $`\mathrm{S}_1`$, which becomes $`\mathrm{S}_2`$ at the next time, then $`\mathrm{S}_3`$, ..., and finally $`\mathrm{S}_m`$. It then imposes state $`\mathrm{S}_1`$ on the next automaton along the path, and so on. It is quite clear that finite automata can transmit signals at every speed $`m`$. It is easy to construct transition functions having this property. Note the obvious property: if a signal of speed 1, starting at one end of the line and bouncing back from the other end, is followed at the starting point by a signal of speed 3, the two signals meet at the midpoint of the line.

We suppose that each automaton on the line is capable, once suitably excited, of emitting signals of respective speeds 1, 3, 7, ..., $`2^k - 1`$, ... to its right and, where appropriate, to its left<sup class="fn"><a href="#fn-16" id="fnref-16">16</a></sup>. Let us then call it an “emitter”. At time $`t = 0`$ one end of the path (the general) will be an emitter. The automata will then observe the following two rules:

*a*)
:   When a signal reaches an end of the path, that end becomes an emitter.

*b*)
:   Where two signals meet, one or two emitters appear (depending on whether the crossing occurs at an automaton or between two automata).

*c*)
:   When every automaton is an emitter and has all its neighbours as emitters, the next time is that of the “fire” state.

It is then observed that the “fire” state appears at time $`2n - 2`$.

<a class="folio" id="p54" href="#p54" title="p. 54">54</a>In figure 5 we represent the case of a line of five automata.

<figure class="plate">
<img src="../images/automate-asocial/p54-fig5-firing-squad-ligne.png" alt="Fig. 5: Solution of the Firing Squad problem for five automata in a line in eight units of time">
<figcaption>Fig. 5: Solution of the <em>Firing Squad</em> problem for five automata in a line in eight units of time</figcaption>
</figure>

Let us now work out a solution of the *Firing Squad problem for a circle of $`n`$ automata*, say eight, using only the two signals $`\mathrm{S}_1`$ and $`\mathrm{S}_3`$, of respective speeds $`m = 1`$ and $`m = 3`$.

The automata (still capable of becoming emitters) will observe the following rules:

*a′*)
:   Where two identical signals meet, one or two emitters appear, sending the same signal back in both directions.

*b′*)
:   Where two different signals meet, one or two emitters appear, sending both types of signal back in both directions.

*c′*)
:   When every automaton is an emitter and has its two neighbours as emitters, the next time is that of the “fire” state.

Then, as can be seen in figure 6, at times<br>
$`t = 0`$: 1 is an emitter,<br>
$`t = 4`$: 5 becomes an emitter,<br>
$`t = 6`$: 3 and 7 become emitters through the crossing of distinct signals,<br>
$`t = 9`$: 2, 4, 6 and 8 become emitters,<br>
$`t = 10`$: “fire” state.

<a class="folio" id="p55" href="#p55" title="p. 55">55</a>

<figure class="plate">
<img src="../images/automate-asocial/p55-fig6-firing-squad-cercle.png" alt="Fig. 6: Signals emitted at times 6 to 10 for the solution of the circular Firing Squad problem (n = 8)">
<figcaption>Fig. 6: Signals emitted at times 6 to 10 for the solution of the circular <em>Firing Squad</em> problem (<em>n</em> = 8)</figcaption>
</figure>

Let us formulate, on the basis of the examples above, some *characteristics of networks of finite automata:*

I.
:   The network as a whole is the site of an autonomous computation, neither programmed nor directed by a central body. The computation is performed “in parallel” by the automata. Of course, all the intelligence is pre-established in the standard automaton, but its reduced form may suggest certain spontaneous psychological processes.

II.
:   The elementary intelligence is standard and depends not on the network itself but on the problem to be solved. We can imagine automata with $`\nu`$ limbs (automata of degree $`\nu`$) released into the universe, connecting their limbs at random to other automata of the same type to constitute a network. We say that an automaton “reads”, through one limb, the state of the limb to which it may be connected.

III.
:   The number of vertices and edges in the network is not limited; only the maximum degree $`\nu`$ of each vertex is part of the structure of the automaton. Any removal or addition of automata or connections is possible. Automata which, for a given problem, can tolerate a modification of the network during computation are particularly interesting.

<a class="folio" id="p56" href="#p56" title="p. 56">56</a>An automaton $`\mathcal{A}`$ is defined by: $`\nu`$ limbs numbered from 1 to $`\nu`$, a set of states identical for each limb, and a *transition function* $`\Phi`$ *which defines, for every state at time* $`t`$ *of the limbs of* $`\mathcal{A}`$ *and of the limbs* (belonging to other automata, for example) *connected to them, the state of the limbs of* $`\mathcal{A}`$ *at time* $`t + 1`$.

A family of $`n`$ automata of type $`\mathcal{A}`$ constitutes a network R if the limbs of the automata are connected in pairs or remain dead; the network is then either connected or not, and of degree at most $`\nu`$. Let G be the graph thus constituted.

It is legitimate to ask whether a graph problem<sup class="fn"><a href="#fn-17" id="fnref-17">17</a></sup> (finding a spanning tree, the centres, a diameter, a Hamiltonian cycle, etc.) can be solved by an algorithm carried out by standard elementary intelligences placed at the vertices of G, operating in parallel and displaying the result in the very place where it is found, the memory of the computations being embedded in the structure which is itself the object of the computation.

*A problem will be called “solvable by a network of finite automata”*<sup class="fn"><a href="#fn-18" id="fnref-18">18</a></sup> *if there exists a finite automaton* $`\mathcal{A}`$ *such that the assembly of an arbitrary number of copies of* $`\mathcal{A}`$ *into an arbitrary network, placed in the initial state of sleep with the exception of one of them chosen arbitrarily as initiator, evolves towards a stationary state which displays the solution of the problem.*

The identification of problems solvable by a network of finite automata is an open problem, currently the subject of various conjectures.

The following result can be established easily: *the construction of a spanning tree of a connected graph is solvable by a network of finite automata with five states per limb.* In a connected graph there are generally several spanning trees; the arbitrary selection of one of them is accomplished by means of the arbitrary numbering of the limbs of each automaton.

<figure class="plate">
<img src="../images/automate-asocial/p56-fig7-arbre-maximal.png" alt="Fig. 7. Selection of a spanning tree and an associated circular walk.">
<figcaption>Fig. 7. Selection of a spanning tree and an associated circular walk.</figcaption>
</figure>

<a class="folio" id="p57" href="#p57" title="p. 57">57</a>Once the spanning tree problem is solved, little needs to be added to the automaton that solves it in order for it to establish a circular walk around this tree, as shown in figure 7.

We finally arrive at one of the results sought: we know how to associate with any graph a circular walk passing at least once through every vertex. Now the Firing Squad problem was solved above for a circular walk with an arbitrary initiator; it is therefore solved for an arbitrary graph with an arbitrary initiator.

A more complete description of the solution would lead us to “stack” automata having the various required functions, transmitting their states to one another with appropriate time offsets. Parallelism then governs the computation entirely, since *the stacked automata simultaneously work out the construction of the tree, of the circular walk, and of the Firing Squad signals $`\mathrm{S}_1`$ and $`\mathrm{S}_3`$ along the circular walk.*

## 4. Acentric organisation of a society of words

Networks of automata deal essentially with the logistical aspect of organisations. They make it possible to solve apparently very complex problems of autonomy of communication by “localising” algorithms from graph theory. This is why they play a role in the study of artificial intelligences and pattern recognition.

We shall present a recent study in semantics by J. Fiksel<sup class="fn"><a href="#fn-19" id="fnref-19">19</a></sup>. The question is as follows: to find a plausible model of the psychological activity ensuring a yes or no answer to a question (of predicative structure). To this end, we posit a memory in which information is recorded and a “control terminal” which poses the question, *i.e.* which gives a search command and answers on the basis of the work carried out in the memory. We shall see that what is involved is in fact the acentric organisation of a certain society of words.

The memory is described as a labelled directed graph $`\mathrm{G} = (\mathrm{X}, \mathrm{E})`$, where the vertices (X) are labelled with terms of the language and the arcs (E) with relations (belongs to, has as a part, etc.). We suppose that, in the set T of these relations, each element $`u`$ admits a formal inverse $`u^{-1}`$. To take up Fiksel’s example, we can consider the “zoological” memory in figure 8, where E, C, H are the relations $`\mathrm{E} \equiv`$ element of, $`\mathrm{C} \equiv`$ subset of, $`\mathrm{H} \equiv`$ has as a part.

Note that not all the possible relations between terms are recorded (the relation “robin $`\xrightarrow{\mathrm{H}}`$ wings”, for example, is missing).

We can transform G into a network of automata as follows. If $`\nu`$ is the degree of G, we place at each vertex of G a copy of an automaton with $`\nu`$ limbs (some of which may be dead). If the limb $`(x, r)`$ of vertex $`x`$ and the limb $`(y, s)`$ of vertex $`y`$ are connected, and if the associated directed arc $`(x, y)`$ is labelled with $`u \in \mathrm{T}`$, we label $`(x, r)`$ with $`u`$ and $`(y, s)`$ with $`u^{-1}`$. We thereby define for <a class="folio" id="p58" href="#p58" title="p. 58">58</a>

<figure class="plate">
<img src="../images/automate-asocial/p58-fig8-societe-de-mots.png" alt="Fig. 8. A society of words whose connections are labelled with types of relations. (Labels: animal; estomac = stomach; oiseau = bird; mammifère = mammal; créature mythique = mythical creature; ailes = wings; rouge-gorge = robin; lapin = rabbit; élan = moose; diable = devil; oreilles = ears; cornes = horns.)">
<figcaption>Fig. 8. A society of words whose connections are labelled with types of relations. (Labels: <em>animal</em>; <em>estomac</em> = stomach; <em>oiseau</em> = bird; <em>mammifère</em> = mammal; <em>créature mythique</em> = mythical creature; <em>ailes</em> = wings; <em>rouge-gorge</em> = robin; <em>lapin</em> = rabbit; <em>élan</em> = moose; <em>diable</em> = devil; <em>oreilles</em> = ears; <em>cornes</em> = horns.)</figcaption>
</figure>

<figure class="plate">
<svg class="fig-redraw" viewBox="0 0 740 320" role="img" aria-label="Fig. 8 redrawn with English labels: Bird and Mammal are subsets (C) of Animal; Animal has as part (H) Stomach; Robin is an element (E) of Bird, which has as part Wings; Rabbit and Moose are elements of Mammal and have Ears; Moose has Horns; Devil is an element of Mythical creature and has Horns." xmlns="http://www.w3.org/2000/svg" font-family="Georgia, 'Times New Roman', serif">
<defs><marker id="ah" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse"><path d="M0,0 L10,5 L0,10 z" fill="currentColor"/></marker></defs>
<g fill="none" stroke="currentColor" stroke-width="1.4">
<line x1="189" y1="103" x2="241" y2="67" marker-end="url(#ah)"/>
<line x1="337" y1="103" x2="288" y2="67" marker-end="url(#ah)"/>
<line x1="304" y1="50" x2="516" y2="50" marker-end="url(#ah)"/>
<line x1="154" y1="137" x2="111" y2="208" marker-end="url(#ah)"/>
<line x1="215" y1="208" x2="175" y2="137" marker-end="url(#ah)"/>
<line x1="343" y1="208" x2="357" y2="137" marker-end="url(#ah)"/>
<line x1="440" y1="208" x2="375" y2="137" marker-end="url(#ah)"/>
<line x1="640" y1="208" x2="640" y2="151" marker-end="url(#ah)"/>
<line x1="354" y1="242" x2="381" y2="273" marker-end="url(#ah)"/>
<line x1="439" y1="242" x2="411" y2="273" marker-end="url(#ah)"/>
<line x1="482" y1="242" x2="533" y2="273" marker-end="url(#ah)"/>
<line x1="619" y1="242" x2="581" y2="273" marker-end="url(#ah)"/>
<rect x="228" y="36" width="73" height="28"/>
<rect x="519" y="36" width="82" height="28"/>
<rect x="137" y="106" width="56" height="28"/>
<rect x="324" y="106" width="73" height="28"/>
<rect x="595" y="102" width="90" height="46"/>
<rect x="68" y="211" width="64" height="28"/>
<rect x="193" y="211" width="64" height="28"/>
<rect x="304" y="211" width="73" height="28"/>
<rect x="423" y="211" width="64" height="28"/>
<rect x="608" y="211" width="64" height="28"/>
<rect x="367" y="276" width="56" height="28"/>
<rect x="528" y="276" width="64" height="28"/>
</g><g fill="currentColor" font-size="15" text-anchor="middle">
<text x="221" y="99" font-family="sans-serif" font-size="13">C</text>
<text x="319" y="81" font-family="sans-serif" font-size="13">C</text>
<text x="410" y="66" font-family="sans-serif" font-size="13">H</text>
<text x="123" y="172" font-family="sans-serif" font-size="13">H</text>
<text x="205" y="172" font-family="sans-serif" font-size="13">E</text>
<text x="361" y="180" font-family="sans-serif" font-size="13">E</text>
<text x="416" y="170" font-family="sans-serif" font-size="13">E</text>
<text x="651" y="184" font-family="sans-serif" font-size="13">E</text>
<text x="359" y="270" font-family="sans-serif" font-size="13">H</text>
<text x="417" y="255" font-family="sans-serif" font-size="13">H</text>
<text x="502" y="272" font-family="sans-serif" font-size="13">H</text>
<text x="593" y="254" font-family="sans-serif" font-size="13">H</text>
<text x="265" y="55" font-style="italic">Animal</text>
<text x="560" y="55" font-style="italic">Stomach</text>
<text x="165" y="125" font-style="italic">Bird</text>
<text x="360" y="125" font-style="italic">Mammal</text>
<text x="640" y="121" font-style="italic">Mythical</text>
<text x="640" y="139" font-style="italic">creature</text>
<text x="100" y="230" font-style="italic">Wings</text>
<text x="225" y="230" font-style="italic">Robin</text>
<text x="340" y="230" font-style="italic">Rabbit</text>
<text x="455" y="230" font-style="italic">Moose</text>
<text x="640" y="230" font-style="italic">Devil</text>
<text x="395" y="295" font-style="italic">Ears</text>
<text x="560" y="295" font-style="italic">Horns</text>
</g></svg>
<figcaption>Fig. 8 redrawn with English labels (after Fiksel 1973, fig. 9). E: element of; C: subset of; H: has as a part.</figcaption>
</figure>

each automaton $`x`$ a relational vector $`g_x = (g_x^1, \ldots, g_x^{\nu})`$. (To dead limbs we assign the empty relation $`\Omega \in \mathrm{T}`$.)

The reading of automaton $`x`$ then consists of this vector $`g_x`$ and of the states of the limbs of the neighbouring automata connected to those of $`x`$.

To connect the semantic memory to the terminal, we add to each automaton a $`(\nu + 1)^{\text{th}}`$ limb connected to the terminal, whose states and inputs are (I, 0, 1, 2): I is the idle state; the terminal sends an excitation of type 1 (or 2) to automaton $`x`$ when the reading of the $`(\nu + 1)^{\text{th}}`$ limb of $`x`$ is 1 (or 2) for one unit of time, followed by state I; state 0 is used by the terminal to “freeze” the network: when $`x`$ receives 0 from the terminal, it stops all computation until it receives I, in which case it returns to the idle state.

A “question” is then a triple $`(x, q, y)`$, where $`x, y \in \mathrm{X}`$ and $`q`$ is a relational sequence $`\mathrm{A}_1 \mathrm{A}_2 \ldots \mathrm{A}_n`$ of elements of T. We denote by $`\mathrm{Q}(\alpha, \mathrm{T})`$ the set of sequences for which $`n \leqslant \alpha`$. An “answer” is a path in G from $`x`$ to $`y`$ composing the sequence $`q`$. It is then a matter of finding an automaton which performs the search for such a path locally. The search could obviously be carried out globally by enumerating all the paths between $`x`$ and $`y`$. But this is certainly not how a real memory operates: “*this type of enumeration would ordinarily require a global intelligence with the capacity to store information in tree-like* <a class="folio" id="p59" href="#p59" title="p. 59">59</a>*lists. The significance of Theorem 1*<sup class="fn"><a href="#fn-20" id="fnref-20">20</a></sup> *is that it shows how this algorithm can be executed using far more limited computational powers; namely, by a network of finite automata in which only local interactions are permitted*”.

The local algorithm for finding an answer path in the semantic memory can then be described as follows. Let $`q \in \mathrm{Q}(\alpha, \mathrm{T})`$. The set of states of a limb is $`\mathrm{E}_o = \{w, \mathrm{I}, 1_1, 1_2, 1_{12}, 2_1, 2_2, 2_{12}, \ldots (\alpha/2)_1, (\alpha/2)_2, (\alpha/2)_{12}\}`$ (with $`\alpha`$ even), the interpretations being as follows (denoting by $`e^{t}_{z,r}`$ the state of limb $`r`$ of automaton $`z`$ at time $`t`$):

- $`w`$: dead state,

- I: idle state,

- $`e^{t}_{z,r} = k_1`$: the network has constructed a path $`\mathrm{A}_1 \ldots \mathrm{A}_k`$ starting from $`x`$, where $`\mathrm{A}_1 \ldots \mathrm{A}_k`$ are the first $`k`$ relations of $`q`$ and $`(z, r)`$ corresponds to $`\mathrm{A}_k`$,

- $`e^{t}_{z,r} = k_2`$: the network has constructed a path $`\mathrm{A}_n^{-1} \ldots \mathrm{A}_{n-k+1}^{-1}`$ starting from $`y`$, where $`\mathrm{A}_{n-k+1}, \ldots, \mathrm{A}_n`$ are the last $`k`$ relations of $`q`$ and $`(z, r)`$ corresponds to $`\mathrm{A}_{n-k+1}^{-1}`$,

- $`e^{t}_{z,r} = k_{12}`$: $`(z, r)`$ is the $`k^{\text{th}}`$ limb of two paths, one starting from $`x`$, the other from $`y`$ (which implies $`\mathrm{A}_k = \mathrm{A}_{n-k+1}^{-1}`$).

This last case is special, as we shall see.

The search for an answer path is then effected by a straightforward procedure of branching from both $`x`$ and $`y`$, according to the following transition function. (If automaton $`z`$ satisfies none of the initial conditions of the rules below, it remains in its initial state.)

1\. (*a*)
:   If automaton $`x`$ receives an excitation of type 1 (from the terminal), it places all its limbs labelled $`\mathrm{A}_1`$ in state $`1_1`$.

(*b*)
:   If automaton $`y`$ receives an excitation of type 2 (from the terminal), it places all its limbs labelled $`\mathrm{A}_n^{-1}`$ in state $`1_2`$.

2\. (*a*)
:   If automaton $`z`$ receives a $`k_1`$ signal, it places all its limbs labelled $`\mathrm{A}_{k+1}`$ in state $`(k + 1)_1`$.

(*b*)
:   If automaton $`z`$ receives a $`k_2`$ signal, it places all its limbs labelled $`\mathrm{A}_{n-k}^{-1}`$ in state $`(k + 1)_2`$.

(*c*)
:   In the special case where automaton $`z`$ simultaneously receives signals $`k_1`$ and $`k_2`$, and if $`\mathrm{A}_{k+1} = \mathrm{A}_{n-k}^{-1}`$, then $`z`$ places all its limbs labelled $`\mathrm{A}_{k+1}`$ or $`\mathrm{A}_{n-k}^{-1}`$ in state $`(k + 1)_{12}`$. The purpose of the states $`k_{12}`$ is therefore to prevent backtracking in this particular case, as in the following example, where $`\mathrm{A}_3 = \mathrm{A}_2^{-1}`$ and where $`\bullet\!\!-\!\!\!-\!\!\otimes\!\!-\!\!\!-\!\!\bullet`$ denotes a connection between limbs.

<figure class="plate">
<img src="../images/automate-asocial/p59-retrocession.png" alt="Diagram">
</figure>

<a class="folio" id="p60" href="#p60" title="p. 60">60</a>(On receiving $`\mathrm{A}_2`$ from $`z_1`$, $`z_2`$ should, according to (*a*), place its two limbs in state $`3_1`$. But since it receives $`\mathrm{A}_3^{-1} = \mathrm{A}_2`$ from $`z_3`$ at the same time, it should, according to (*b*), place its two limbs in state $`3_2`$: hence the necessity of state $`3_{12}`$.)

3\.
:   If $`e^{t}_{z,r} = k_i \; i \in \{1, 2, 12\}`$, then $`e^{t+1}_{z,r} = \mathrm{I}`$: after transmitting a signal, a limb becomes idle.

4\.
:   Conditions for an answer.

(*a*)
:   If $`z`$ simultaneously receives a $`k_1`$ signal and an $`(n - k)_2`$ signal, or

(*b*)
:   If $`z`$ simultaneously receives a $`k_1`$ signal and transmits an $`(n - k + 1)_2`$ signal *along the same limb*, then $`z`$ places its $`(\nu + 1)^{\text{th}}`$ limb in state 1.

The terminal, upon receiving this answer, says “YES” to the question $`(xqy)`$. Note that if $`q \in \mathrm{Q}(\alpha, \mathrm{T})`$, the set of states $`\mathrm{E}_0`$ depends only on $`\alpha`$, but that on the other hand *the transition function* $`\Phi_q`$ *depends on* $`q`$.

From this description one can then prove the following:

*Theorem 1.* Let $`\mathrm{G} = (\mathrm{X}, \mathrm{E}, \mathrm{T})`$ be a directed graph whose arcs E are labelled by T. For every question $`(xqy)`$ with $`(x, y) \in \mathrm{X}`$ and $`q \in \mathrm{Q}(\alpha, \mathrm{T})`$ (the sequences of at most $`\alpha`$ elements of T), there exists a transition function $`\Phi_q`$ such that, if $`x`$ and $`y`$ are excited by the terminal, the network associated with $`\Phi_q`$ and G can establish the existence of a path of form $`q`$ between $`x`$ and $`y`$ in time $`\theta = \dfrac{n}{2} + 1`$. (If, therefore, after time $`\theta`$ the terminal has received no answer from the network, it answers “NO”. Since the terminal is a special organ, it knows how to count arbitrarily far.)

Since there can obviously be several paths of form $`q`$ between $`x`$ and $`y`$, the delicate point of the proof is to show that when two such paths have a common part, signals can traverse these paths *without interference*. It can even be shown that *all* the paths between $`x`$ and $`y`$ are constructed and that they supply an answer to the terminal *at the same instant*.

The importance of such a result for documentary searches, for instance, is readily understood. Given a memory organised as a labelled graph (which may be extremely complex), enumerating the paths would require a considerable central memory, which would, moreover, operate in a “stupid” fashion. What is more, the acentric model is unquestionably more pertinent as a model for theoretical psychology.

This model can, moreover, be refined. On the one hand, it can be shown that by “stacking” a simple marking automaton on top of the search automata, we can not only obtain the answer to a question $`(xqy)`$, but also explicitly identify all the paths of form $`q`$ between $`x`$ and $`y`$. On the other hand, we can take into account the question of implication. This is necessary insofar as semantic memories are *incomplete*. In the example we gave, the relation “robin $`\xrightarrow{\mathrm{H}}`$ wings” was not recorded. Now, if we pose the question (robin, H, wings), it would obviously be desirable for the terminal’s answer to be “YES”. To this end we introduce the notion of a *production*.

An elementary production is an operator:<br>
$`\theta : \mathrm{B}_1 \mathrm{B}_2 \to \mathrm{B}_1 \quad \text{or} \quad \theta : \mathrm{B}_1 \mathrm{B}_2 \to \mathrm{B}_2 \quad \text{where } \mathrm{B}_1, \mathrm{B}_2 \in \mathrm{T}`$<br>
and where the arrow represents a logical implication (here $`\mathrm{E}\mathrm{H} \to \mathrm{H}`$). This makes it possible to define by generalisation the permitted productions $`p \to q`$, where $`p`$ and $`q`$ are two sequences of elements of T (*i.e.* $`\exists\, \theta_1, \ldots, \theta_m \ \textit{s.t.}\ \theta_1 \ldots \theta_m\, p = q`$). To answer a question $`(xqy)`$ is then to search for whether there exists, in the semantic memory, a path of form $`p`$ between $`x`$ and $`y`$ such that $`p \to q`$. Let $`\mathrm{P}_\theta(q)`$ be the set of these <a class="folio" id="p61" href="#p61" title="p. 61">61</a>paths. $`\mathrm{P}_\theta(q)`$ may be very large, for the $`\theta_i`$ such that $`\theta_1 \ldots \theta_m\, p = q`$ have no reason to be distinct. We shall therefore be led to search for *the shortest path* in $`\mathrm{P}_\theta(q)`$. If $`\mathrm{P}_\theta(q) = \varnothing`$, the search cannot terminate. The terminal must therefore set a limit beyond which it answers “NO” in the absence of an answer from the network.

It is then proved that the search for the shortest path in $`\mathrm{P}_\theta(q)`$ (of length $`l`$) can be computed by finite automata in a computation time of $`l/2`$.

Our excursion into a field of linguistics may have seemed rather remote from the general discussion of societies. It is not. For we have just seen how a collectivity of individuals whose connections are labelled finds, within itself, a chain of given labels if it exists, a chain which may be arbitrarily long, just as the number of individuals may be arbitrarily large.

## Conclusion

By way of conclusion, we would like briefly to discuss the metaphorical play made possible by the language of acentric systems. Without minimising the theoretical constructions proposed above, we might say that they concern the *logistical* level of organisations: “problems of mass communication”. We have solved problems of coordination between cells without coordinators by granting ourselves the strong hypothesis of computability, that is, of the *digitisation* of information. In other words, the nature of the cells and the problems to be solved have always been reduced to lists of states capable of being represented by numbers *(digits)*, and to rules of state transition that are equally amenable to digitisation.

It is within this framework of strong hypotheses that we have proved, contrary to the belief that sheer numbers breed either disorder or uniformity, that effective coordination can be established within an acentric collectivity of individuals with limited memory, whose number is nevertheless arbitrarily large. But the purpose of our discussion of the subject raised by the journal *Communications* does not end there.

Let us consider natural acentric systems, such as the anthill and the termite mound. The construction by termites of a sponge-shaped edifice, or the operations of smoothing surfaces performed by ants as described by R. Chauvin<sup class="fn"><a href="#fn-21" id="fnref-21">21</a></sup>, are without doubt manifestations of acentric systems. It is clear that there is no ant in possession of the “plans” of the anthill. The anthill is a building site without an architect. But if the anthill cannot be recapitulated by an ant, neither can it be recapitulated by a finite automaton, however complex it may be<sup class="fn"><a href="#fn-22" id="fnref-22">22</a></sup>.

And it is precisely here that the notion of an acentric system finds in reality one of its principal distinguishing features, namely that the activities performed locally by individuals (words, ants, people in a crowd) cannot be recapitulated by <a class="folio" id="p62" href="#p62" title="p. 62">62</a>a central memory, because they are qualitative, as is often said. And whatever attempts may be made to impose hierarchy upon a naturally acentric system, “quality” always remains dispersed, local. This is why the only place where a “file on persons” (of the kind some are venturing to create today in various political societies) can be constituted is in the individuals themselves, who alone are capable of carrying their own description and keeping it up to date: society is the only possible file on persons. *A natural acentric society rejects the centralising automaton as an asocial intruder.*

In the abstract acentric systems which have been the subject of *theorems* above, the local operations involved could also have been brought together in a monstrous centralising automaton (whose size would have been of the same order as that of the network itself); the opposition between centred and acentric was therefore, in fact, merely an opposition between modes of computation. It seems necessary to us to clarify this point in order to guard against abuses in the metaphorical use of the notion of acentrism.

<p class="signature">Pierre Rosenstiehl and Jean Petitot.<br>
<span>Paris, École Pratique des Hautes Études.</span></p>

## Notes

1. <span class="fn-target" id="fn-1"></span>H. S. Wilf, “The Friendship Theorem”, in *Combinatorial Mathematics and its Applications*, D. J. A. Welsh (ed.), Academic Press, 1971, pp. 307–309. [Tr.: the original prints “J.-A. Welsh”.] <a class="fn-back" href="#fnref-1" title="↩">↩</a>
2. <span class="fn-target" id="fn-2"></span>This involves the spectral analysis of the friendship matrix. <a class="fn-back" href="#fnref-2" title="↩">↩</a>
3. <span class="fn-target" id="fn-3"></span>G. Kreweras, «&nbsp;Les Décisions collectives&nbsp;», in *Mathématiques et Sciences Humaines*, Gauthier-Villars, no. 2, pp. 25–35. K. J. Arrow, *Social Choice and Individual Values*, Wiley. <a class="fn-back" href="#fnref-3" title="↩">↩</a>
4. <span class="fn-target" id="fn-4"></span>The very tempting majority rule is insufficient, as Condorcet showed, when it leads to circular preferences (the Condorcet effect). <a class="fn-back" href="#fnref-4" title="↩">↩</a>
5. <span class="fn-target" id="fn-5"></span>B. Monjardet, «&nbsp;Correspondance de Galois et procédures de votes&nbsp;», *C.R.A.S.*, 272, 7 June 1971. <a class="fn-back" href="#fnref-5" title="↩">↩</a>
6. <span class="fn-target" id="fn-6"></span>This means that the trajectories of the flow of authority follow the lines of slope of $`u`$ and are therefore orthogonal to its level lines. We say that $`u`$ has a critical point at $`x`$ if $`\operatorname{grad} u`$ vanishes at $`x`$. This point is a point of equilibrium, stable if $`x`$ is a maximum of $`u`$. <a class="fn-back" href="#fnref-6" title="↩">↩</a>
7. <span class="fn-target" id="fn-7"></span>This is a theorem. <a class="fn-back" href="#fnref-7" title="↩">↩</a>
8. <span class="fn-target" id="fn-8"></span>This, too, is a theorem. <a class="fn-back" href="#fnref-8" title="↩">↩</a>
9. <span class="fn-target" id="fn-9"></span>R. Thom, *Stabilité structurelle et morphogenèse*, p. 319. Note that such a description presupposes the possibility of defining an underlying (and therefore unobservable) continuum on which social interactions would be inscribed, or, in other words, the possibility of “geometrising” the vague notion of “social space”. <a class="fn-back" href="#fnref-9" title="↩">↩</a>
10. <span class="fn-target" id="fn-10"></span>R. Thom, *ibid.*, p. 319. <a class="fn-back" href="#fnref-10" title="↩">↩</a>
11. <span class="fn-target" id="fn-11"></span>Hence the salience of the analogy: society = organism. <a class="fn-back" href="#fnref-11" title="↩">↩</a>
12. <span class="fn-target" id="fn-12"></span>E. F. Moore, “The Firing Squad Synchronization Problem”, in *Sequential Machines: Selected Papers*, pp. 213–214, Addison-Wesley, Reading, Mass., 1964. <a class="fn-back" href="#fnref-12" title="↩">↩</a>
13. <span class="fn-target" id="fn-13"></span>This amounts to ruling out the trivial solution in which the soldiers, being able to count arbitrarily far, and numbering themselves successively from the general and from time $`t = 0`$ by the transmission of a signal reflected from the end of the line, would have the soldier numbered $`p`$ enter the “fire” state $`p`$ units of time after the reflected signal had reached them. <a class="fn-back" href="#fnref-13" title="↩">↩</a>
14. <span class="fn-target" id="fn-14"></span>R. M. Balzer, “An 8-State Minimal Time Solution to the Firing Squad Synchronization Problem”, *Information and Control*, 10, no. 1, pp. 22–42, 1967. <a class="fn-back" href="#fnref-14" title="↩">↩</a>
15. <span class="fn-target" id="fn-15"></span>P. Rosenstiehl, «&nbsp;Existence d’automates finis capables de s’accorder bien qu’arbitrairement connectés et nombreux&nbsp;», *Intern. Comp. Centre* 5, pp. 245–261, 1966. [Tr.: the original prints “1960”; the main text gives 1966.] <a class="fn-back" href="#fnref-15" title="↩">↩</a>
16. <span class="fn-target" id="fn-16"></span>This is possible with a finite number of states *independent of* $`k`$. <a class="fn-back" href="#fnref-16" title="↩">↩</a>
17. <span class="fn-target" id="fn-17"></span>C. Berge, *Graphes et hypergraphes*, Dunod, 1974. <a class="fn-back" href="#fnref-17" title="↩">↩</a>
18. <span class="fn-target" id="fn-18"></span>P. Rosenstiehl, J. R. Fiksel and A. Holliger, “Intelligent Graphs”, in *Graph Theory and Computing*, Academic Press, 1972, pp. 219–265. <a class="fn-back" href="#fnref-18" title="↩">↩</a>
19. <span class="fn-target" id="fn-19"></span>“A Network-of-Automata Model for Question-Answering in Semantic Memory”, *Technical Report* no. 218, Institute for Mathematical Studies in the Social Sciences, Stanford University, 1973. <a class="fn-back" href="#fnref-19" title="↩">↩</a>
20. <span class="fn-target" id="fn-20"></span>See [p. 60](#p60). <a class="fn-back" href="#fnref-20" title="↩">↩</a>
21. <span class="fn-target" id="fn-21"></span>See R. Chauvin, «&nbsp;Les sociétés les plus complexes chez les insectes&nbsp;», in the same issue of *Communications*. <a class="fn-back" href="#fnref-21" title="↩">↩</a>
22. <span class="fn-target" id="fn-22"></span>Behind this assertion there looms the following general and essential question: how can global natural morphologies be constituted as an aggregate of elementary erratic events? <a class="fn-back" href="#fnref-22" title="↩">↩</a>
