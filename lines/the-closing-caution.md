---
title: The closing caution: what is left when the article takes half of it back
status: open
priority: 1
anchors: p61..p62, fn-21, fn-22, p45
needs: web
needs_owner: 
---

## Question

The conclusion withdraws part of what the article seemed to claim: in the abstract systems, the same local
operations "could also have been brought together in a monstrous centralising automaton", so that centred
against acentric was "merely an opposition between modes of computation" (p62). What, then, is left of the
argument? And what do "logistical level", "digitisation", "cannot be recapitulated" and "file on persons" mean
here?

## Why it matters

This page is the article's own guard against misuse, and the part its best-known readers quote least. Anyone
who uses the article to justify a way of organising work owes it this page. That includes this repository,
whose README makes a narrow claim on the strength of it.

## Leads

Not yet checked against a source: verify each or strike it.

- fn-22 asks how global forms arise from "elementary erratic events". The opening session recalled this as Thom's question, and later Petitot's. Nobody has yet looked for the place in Thom's book, or in anything Petitot published, where it is put in these words.
- The claim that some knowledge cannot be gathered at a centre has well-known parallels (Hayek, 1945; Polanyi). They are parallels to test, not sources of the article.
- In older French usage «&nbsp;la logistique&nbsp;» was also a name for symbolic logic (recalled, unchecked). If the authors heard that sense as well as the military one, "the logistical level" (p61) would mean both "supply and transmission" and "what can be put in a calculus".
- Philippe Boucher's article in *Le Monde* of 21 March 1974 is said to be about the Ministry of the Interior's wish to link police files through the SAFARI identifier. That would fit "police files on persons" (p45) closely, but the article itself could not be reached ([Boucher 1974](../sources/boucher-1974.md)).

## Where it stands

One pass (28 November 2026), not yet given a cold reading.

- **The conclusion makes two claims that do not depend on each other**, and the caution exists to keep them apart. The theorems show that a centre is *unnecessary* where everything is a list of numbered states (p61). The sentence about files on persons says a centre is *impossible* where the activity is "qualitative" (p62). The first is proved; the second is asserted, with "as is often said" as its only support. The caution forbids carrying the second claim into the first by way of the word "acentric".
- **What survives the caution** is the theorem itself, undiminished: it refutes the belief that coordination needs a centre. What the caution concedes is only that a centre would *also* have worked. Our reading adds that the concession is true network by network and false of the theorem's actual content, which is one finite automaton for every size and shape of network (p52, p56); no single centralising automaton of fixed size does that.
- **Chauvin's paper (fn-21) has been read.** It supplies the sponge, the smoothing and "no plan", as cited. It also describes the anthill as a machine made of simple automata and uses von Neumann's majority organ to do so. It therefore supports "nobody holds the plan" and gives no support to "qualitative, hence not recapitulable".
- **The event behind "police files on persons" is not pinned down.** The issue cannot have appeared before June 1974, so the SAFARI affair of March 1974 falls between the invitation to the authors (June 1973) and publication. Whether p45 was written after it is not known, and p62 speaks of "various political societies", not of France.
- **Applied to this repository:** everything here is digitised, so by the article's own test the swarm is an abstract acentric system and its layout is a mode of computation. The README's use of the "file on persons" sentence is an analogy, and it breaks at exactly the line the article draws.

## Threads

- [x] The conclusion's three moves in plain order: what was proved; why natural systems differ; the caution.
- [ ] The event behind "fichiers policiers des personnes": the dates are now bracketed, but Boucher's article of 21 March 1974 has not been read, and nothing yet shows when p45 was written. A library copy of *Le Monde*, or the printed colophon of *Communications* 22 (its *achevé d'imprimer*), would settle it.
- [x] What "non récapitulable" claims, and whether the article argues it or asserts it. (Asserted; see the pass.)
- [ ] Apply the caution to this repository: a first application is in the pass. What remains is to say, for each row of the README's table, which measurable property of a mode of computation it claims (time, congestion, tolerance of change, independence of the number of participants), and to reword the first row, which now leans on the sentence the caution was written to fence off.
- [ ] fn-22: find where Thom, and Petitot after him, put the question of global forms arising from erratic elementary events, and whether either answers it.
- [ ] "Whose size would have been of the same order as that of the network itself" (p62): our reading counts memory cells, not states. Check it against Rosenstiehl's 1966 paper (fn-15) or "Intelligent graphs" (fn-18) if either says how the comparison with a single machine is meant.
- [ ] The translation gives "cannot be recapitulated by an ant" for «&nbsp;n'est pas récapitulable pour une fourmi&nbsp;» (p61). "For an ant" would keep the difference from «&nbsp;par une mémoire centrale&nbsp;» on p62. Carry this to `lines/translation-notes.md`.
- [ ] Test the Hayek and Polanyi parallels: are they the same claim as "non récapitulable", or a neighbouring one?

## Passes

### 2026-11-28 | claude-code | pass

This pass reads the conclusion (p61–p62) sentence by sentence in the French, follows its one citation (fn-21) to Chauvin's paper, dates the issue as far as its own pages allow, and then turns the caution on the theorems and on this repository. Four kinds of statement are kept apart and labelled: what a text says, **our reading**, a **hypothesis**, and something **observed** (a count or a comparison made in this session).

#### 1. The three moves, in order

**First move: what was proved, and at what price (p61, first two paragraphs).** The authors place their own constructions at «&nbsp;le niveau *logistique* des organisations&nbsp;: "problèmes de communication de masse"&nbsp;». They then name the price: «&nbsp;Nous avons résolu des problèmes de coordination entre cellules sans coordinateurs en nous octroyant l'hypothèse forte de la calculabilité, c'est-à-dire de la *digitalisation* de l'information.&nbsp;» The next sentence says what that hypothesis is: «&nbsp;la nature des cellules, et les problèmes à résoudre ont toujours été réduits à des listes d'états susceptibles d'être représentés par des numéros *(digits)* et à des règles de changement d'état également digitalisables.&nbsp;» Within it they claim a proof, against a named belief: «&nbsp;contrairement à la croyance selon laquelle le nombre engendre soit le désordre soit l'uniformité, […] une coordination efficace peut s'installer au sein d'une collectivité acentrée d'individus de mémoire limitée, et pourtant arbitrairement nombreux.&nbsp;»

So "digitisation" is defined in the text and needs no outside gloss: it is the assumption that an individual *is* a finite list of numbered states and that what it does *is* a table of transitions between them. It is called "strong" twice («&nbsp;l'hypothèse forte&nbsp;», «&nbsp;ce cadre d'hypothèses fortes&nbsp;»).

**Second move: natural systems (p61, third paragraph, to p62).** «&nbsp;Mais le dessein de notre propos […] ne s'arrête pas là.&nbsp;» The anthill and the termite mound are «&nbsp;sans aucun doute des manifestations de systèmes acentrés&nbsp;»; «&nbsp;il n'existe aucune fourmi possédant les "plans" de la fourmilière&nbsp;»; «&nbsp;La fourmilière est un chantier sans architecte.&nbsp;» Then the step that carries the weight: «&nbsp;Mais si la fourmilière n'est pas récapitulable pour une fourmi, elle ne l'est pas d'avantage pour un automate fini, aussi complexe soit-il.&nbsp;» The next paragraph generalises and gives a reason in four words: the activities carried out locally by individuals «&nbsp;(mots, fourmis, hommes en foule) sont non récapitulables par une mémoire centrale, parce que qualitatives comme on le dit souvent.&nbsp;» Two consequences are drawn. One is general: «&nbsp;quelles que soient les tentatives de hiérarchisation opérées sur un système naturellement acentré, la "qualité" reste toujours dispersée, locale.&nbsp;» The other is the file on persons: its only possible place «&nbsp;c'est chez les personnes elles-mêmes, seules capables de porter leur description et de la tenir à jour&nbsp;: la société est le seul fichier possible des personnes.&nbsp;» The paragraph ends on the only sentence of the conclusion printed in italics: «&nbsp;*Une société acentrée naturelle rejette comme intrus asocial l'automate centralisateur.*&nbsp;»

**Third move: the caution (p62, last paragraph).** «&nbsp;Dans les systèmes acentrés abstraits qui ont été ci-dessus l'objet de *théorèmes* les opérations locales qui étaient mises en jeu pouvaient aussi être rassemblées dans un automate centralisateur monstre (qui eut été d'une taille de l'ordre de celle du réseau lui-même); l'opposition centré/acentré ne relevait donc en fait que d'une opposition de modalités de calculs. Il nous semble nécessaire de préciser ce point pour prévenir les abus dans l'emploi métaphorique de la notion d'acentrisme.&nbsp;»

**Our reading of the order.** The first and third moves are about the same objects, the abstract systems, and they frame the second, which is about different objects. The word that joins all three is "acentric", and the last sentence says that this word is where abuse would enter. The conclusion opens by announcing exactly this subject: «&nbsp;discuter brièvement du jeu métaphorique que permet le langage des systèmes acentrés&nbsp;». It keeps a promise made on the first page, where the mathematics is given the «&nbsp;rôle de métaphore hygiénique, métaphore dont on discutera d'ailleurs pour finir les limites&nbsp;» (p45).

#### 2. Two things the wording shows

**The asocial automaton of the title is the centralising one.** *Observed:* apart from the title, the stem «&nbsp;asocia-&nbsp;» occurs twice in the body of the French text. On p45 hypercentralised information systems, «&nbsp;tels les fichiers policiers des personnes&nbsp;», are rejected by the social body «&nbsp;comme intrus asociaux&nbsp;». On p62 the natural acentric society rejects «&nbsp;comme intrus asocial l'automate centralisateur&nbsp;». The finite automata of sections 3 and 4 are never called asocial. *Our reading:* the title names two different things, the asocial automaton (the central machine set over a society) and acentric systems (the networks of the theorems), and a reader who takes "the asocial automaton" to be the solitary cell of the network has the title backwards. The first page and the last say the same sentence twice; the mathematics lies between them.

**"For an ant", "by a central memory".** The French changes preposition. The anthill is not recapitulable «&nbsp;*pour* une fourmi&nbsp;» nor «&nbsp;*pour* un automate fini, aussi complexe soit-il&nbsp;» (p61); local activities are not recapitulable «&nbsp;*par* une mémoire centrale&nbsp;» (p62). *Our reading:* the first sentence puts a finite automaton in the ant's place, as one individual among the others, and says that no individual, however elaborate, holds the whole. The second says that no store set over the individuals holds it either. They are different claims, and only the second is given a reason («&nbsp;parce que qualitatives&nbsp;»). The translation has "by an ant … by a finite automaton … by a central memory" for all three, which loses the difference (a thread carries this to the translation notes).

#### 3. What Chauvin's paper says, and what the article takes from it

Note 21 gives no page. The paper is in the same issue, pp. 63–71, immediately after the article ([Chauvin 1974](../sources/chauvin-1974.md)). It was read in full in Persée's transcription.

*What the source says, where the article cites it.*

- The sponge. Under the heading «&nbsp;Le jeu du hasard chez les termites&nbsp;», Chauvin reports Grassé's account of termites beginning a nest, «&nbsp;sous le nom de "stigmergie"&nbsp;: ce vocable désigne la propriété qu'a l'œuvre d'exciter l'ouvrier&nbsp;» (p. 67). Pellets dropped at random become little columns, then arches, and «&nbsp;l'ensemble de l'édifice ne tarde pas à prendre la structure d'une éponge&nbsp;» (p. 67). This is the article's «&nbsp;édifice en forme d'éponge&nbsp;».
- The smoothing. Under «&nbsp;Les constructions des fourmis&nbsp;» (pp. 67–68): a hollow half a centimetre deep in the dome is filled, a protrusion removed, and unequal deliveries of twigs are corrected by the ants' «&nbsp;horreur des creux&nbsp;», so that «&nbsp;les irrégularités sont aplanies très vite&nbsp;» (p. 68). The article's word «&nbsp;lissage&nbsp;» is not Chauvin's; the thing is.
- No plan. «&nbsp;Il n'y a pas de plan déterminé et l'incoordination des gestes individuels est presque complète. Par contre, il existe, pourrait-on dire, une coordination externe&nbsp;» (p. 68). And in his conclusion: «&nbsp;Personne ne décide quoi que ce soit ni n'a l'idée d'aucun plan&nbsp;» (p. 71).

*What the source says, where the article is silent.*

- Chauvin limits stigmergy himself. Grassé's theory explains «&nbsp;les débuts de la construction sociale chez les termites […] mais les débuts seulement. Une différenciation apparaît ensuite qui peut difficilement s'expliquer par la stigmergie. Il faut donc invoquer d'autres facteurs, d'ailleurs inconnus&nbsp;» (p. 67).
- He models the ants as automata. A section is headed «&nbsp;L'ordre sorti du hasard et les calculs de Von Neumann&nbsp;» (p. 69). It takes from von Neumann the question of how to build a reliable automaton from unreliable parts, describes the majority organ, and replaces the fixed connections by the sensory impulses each ant receives from the others. It quotes a collaborator, Meyer, to the effect that the result improves as the individuals become more numerous (pp. 69–70).
- He draws an engineering conclusion: «&nbsp;une machine ainsi constituée de petits automates en grande partie indépendants, mais dont chacun est d'une construction et d'un fonctionnement très simple, cette machine ne peut tomber en panne&nbsp;», and he says he is working with a computer scientist on the rules of a future «&nbsp;sociologie des robots&nbsp;» (p. 70).
- He ends by doubting that the individuals are alike: some facts «&nbsp;semblent bien indiquer que chez les fourmis les individus ne sont pas rigoureusement interchangeables&nbsp;» (p. 71).

*Our reading.* The article's sentence about the anthill has two halves, and Chauvin stands behind only one. He supports "no ant has the plans" in almost those words. He does not support "nor is it recapitulable for a finite automaton", and he does not say that what ants do is qualitative. On the contrary, the stimuli are «&nbsp;relativement très simples&nbsp;» (p. 71), the ant's programme has «&nbsp;qu'une instruction&nbsp;: transporter ce qui est transportable&nbsp;» (pp. 68–69), and the whole is presented as a machine made of small automata. In the article's own vocabulary, Chauvin digitises the ant. There is no contradiction with the article's first half-sentence if «&nbsp;pour un automate fini&nbsp;» is read as in section 2 above: one automaton in the ant's place holds no plan, and Chauvin's automata hold none either. But the reason given on p62, that local activity is qualitative, cannot be drawn from the source the article cites. Note 22 is attached at exactly this point, and it does not defend the assertion; it says that behind it lies a question, «&nbsp;comment des morphologies naturelles globales peuvent-elles se constituer comme agrégat d'événements erratiques élémentaires&nbsp;». *Our reading:* the note concedes that the sentence it hangs from is the statement of a problem, and the heading Chauvin gives his own answer, "order out of chance", is the same problem seen from the side of someone who thinks automata will do.

One further difference, noted here and opened as its own line ([`unreliable-ants.md`](unreliable-ants.md)): Chauvin's automata are unreliable and the collective is robust because of their number; the article's automata never err, and its individuals «&nbsp;sont *tous* interchangeables&nbsp;» (p51), which Chauvin's last page doubts for real ants.

#### 4. Is "non récapitulable" argued, or asserted?

Asserted. The evidence is on the page:

1. The reason is a subordinate clause that borrows its authority: «&nbsp;parce que qualitatives comme on le dit souvent&nbsp;» (p62). No one is named and nothing is cited.
2. The word «&nbsp;qualité&nbsp;» then appears in quotation marks («&nbsp;la "qualité" reste toujours dispersée, locale&nbsp;»), which marks it as a word taken from that common saying, not a term the article has defined. *Observed:* neither «&nbsp;qualitatives&nbsp;» nor «&nbsp;qualité&nbsp;» occurs anywhere else in the French text, and «&nbsp;récapitul-&nbsp;» occurs only in these two paragraphs.
3. The one footnote in the passage (fn-22) raises a question; the one source cited (fn-21) does not support the claim (section 3).
4. The theorems cannot support it either, by the article's own account: they hold only under digitisation, and the claim is about what escapes digitisation.

*Our reading of what the claim is.* "Recapitulate" is used here for holding, in one place, a description of the whole from which the whole could be read off or reproduced: the ant with the plans, the architect of the building site, the central memory. The claim contains two separable parts, and the sentence on files states both: persons are «&nbsp;seules capables de porter leur description&nbsp;» (a claim of *capacity*: the description cannot be carried elsewhere) «&nbsp;et de la tenir à jour&nbsp;» (a claim of *currency*: even if carried elsewhere it could not be kept current). The second part needs no doctrine of quality. A copy kept at a distance from a changing thing goes stale; that is true of digits too. The first part is the one that needs the unargued premise.

*A hypothesis, offered as such.* The currency half is the half that practice took up. The commission set up after the controversy of 1974 ([Tricot 1975](../sources/tricot-1975.md)) proposed a right of access whose first purpose is that it «&nbsp;permet à chaque personne de contrôler la véracité des renseignements collectés sur son compte, leur caractère complet ou incomplet&nbsp;» (p. 37), and it counts that right among the means of keeping files up to date: «&nbsp;La reconnaissance du droit d'accès sera l'un des moyens de garantir le respect de ces règles&nbsp;» (p. 49, of the rules for updating nominative data). The same report, on statistics about the work of a court, says: «&nbsp;l'informatique ne doit jamais, à elle seule, permettre le passage du quantitatif au qualitatif&nbsp;» (p. 52). This is an **analogy** with the article, not a model of it. It shows that in 1975 an official body treated the person as the one who checks their own description, and treated quality as something a count does not deliver. It breaks at the decisive point: the report takes for granted that a file on persons can exist and be made correct, which is what the article denies. Nothing found shows that the commission knew the article.

#### 5. What "logistical" and "mass communication" are doing

*What the text says:* the constructions concern «&nbsp;le niveau *logistique* des organisations&nbsp;: "problèmes de communication de masse"&nbsp;» (p61). The phrase in quotation marks is attributed to no one.

*Observed:* Persée's description of the journal says that *Communications*, founded in 1961 by Friedmann, Barthes and Morin, «&nbsp;est devenue une publication de référence sur l'étude des communications de masse&nbsp;». The issue's closing pages report the activities of the centre that publishes it ([CETSAS 1973–1974](../sources/cetsas-activites-1973-1974.md)).

*Our reading:* the quoted phrase is the name of the journal's own field, turned to a literal sense. For the journal's readers "mass communication" means press, cinema, television. Here it means communication *within a mass*: among individuals «&nbsp;arbitrairement nombreux&nbsp;». "Logistical" then says which level of an organisation the theorems reach: the level of getting signals across a large body in good order (the examples are a firing squad and a search for a path), not the level of what the organisation is for. The authors add «&nbsp;sans les minimiser&nbsp;»: this is a statement of scope, not a retraction. Whether the older sense of «&nbsp;logistique&nbsp;» is also meant is a lead, unchecked.

#### 6. The occasion: what the dates allow

*What the sources say.*

- The editors' introduction to the issue carries a note: «&nbsp;Ce texte a été envoyé en juin 1973 aux auteurs sollicités de participer au présent numéro&nbsp;» ([Morin and Moscovici 1974](../sources/morin-moscovici-1974-introduction.md), p. 1). The article therefore answers a questionnaire, and was written after June 1973.
- The questionnaire lists among "pre-social or para-social forms": «&nbsp;bancs, nuées, groupements, "hordes", etc.&nbsp;» (p. 2), with "hordes" in quotation marks. The article's first paragraph has «&nbsp;les "hordes" humaines de toutes sortes&nbsp;» (p45), also in quotation marks. Its last heading asks about the future use of techniques «&nbsp;comme instruments socio-politiques, policiers ou militaires&nbsp;» (p. 2).
- The issue's report on its centre lists events and publications up to June 1974 (a congress in Milan in «&nbsp;juin 1974&nbsp;», p. 154; an article in *Le Monde* of «&nbsp;7 juin 1974&nbsp;», p. 155), and lists the «&nbsp;Préparation du numéro 22 de Communications&nbsp;» among the year's work (p. 155). The issue cannot have gone to press before June 1974.
- The Tricot report dates the public controversy: «&nbsp;au début de 1974, des projets tendant à développer l'emploi administratif de l'informatique dans des conditions qui pouvaient paraître dangereuses pour les libertés provoquèrent de vives réactions dans la presse et l'opinion publique. Il s'agissait non seulement du projet S.A.F.A.R.I., tendant à recourir à un identifiant unique pour l'ensemble des répertoires et fichiers publics, mais aussi de la constitution de vastes "banques de données"&nbsp;» (p. 7). The Prime Minister's circular forbidding new interconnections between ministries is dated 29 March 1974 (p. 55); the commission was established by decree on 8 November 1974 (p. 7).

*Not reached.* The article usually named as the trigger, Philippe Boucher's in *Le Monde* of 21 March 1974, could not be read: the newspaper's site refuses automated access. The French Wikipedia article on SAFARI, a tertiary source, gives its headline and subtitle, and says the project had been announced by INSEE in 1970, shown on television in July 1972 and questioned in *Le Monde* in November 1972. None of that has been checked against a primary source ([Boucher 1974](../sources/boucher-1974.md)).

*What follows, and what does not.* The lead that opened this line said p45 and p62 "point at the French controversy of 1974". The dates make that possible: the controversy broke in March 1974 and the issue appeared no earlier than June. They do not establish it. The authors could have written before March, since by the tertiary account the matter was already public in 1972, and p62 speaks of files «&nbsp;tels que certains s'aventurent à en faire aujourd'hui dans diverses sociétés politiques&nbsp;», in the plural and without naming France. The 1978 law mentioned in the lead was not examined in this pass and is not relied on. *Hypothesis:* the present tense of p45, «&nbsp;le corps social les rejette&nbsp;», reads most naturally as a report of something happening, and March 1974 is when it visibly happened; the colophon of the printed issue would show whether the text could have been revised that late.

The questionnaire also changes how the opening should be heard. *Our reading:* the article's first paragraph is a reply, point by point, to what Morin and Moscovici sent: hordes, insect societies, the vocabulary of self-organisation, and the use of technique as a police instrument. The file on persons is the authors' own example under that last heading.

#### 7. The caution turned on the theorems: what a centre could and could not have done

*What the text says.* The local operations «&nbsp;pouvaient aussi être rassemblées dans un automate centralisateur monstre (qui eut été d'une taille de l'ordre de celle du réseau lui-même)&nbsp;», hence the opposition was only one of «&nbsp;modalités de calculs&nbsp;» (p62).

*Our reading, as mathematics.* Take a network of $`n`$ copies of an automaton with state set $`Q`$ on a graph G (p56). One machine can replace it by holding, in $`n`$ cells, the state of every vertex, and applying the transition function to each cell in turn according to G. That machine needs $`n`$ cells of $`\lceil \log_2 |Q| \rceil`$ bits, plus a description of G, which for valence at most $`\nu`$ is of the order of $`n \nu \log_2 n`$ bits. Counted in cells, its size is indeed "of the same order as that of the network itself", up to that logarithm. Counted in states, as a finite automaton, it has $`|Q|^n`$ of them. The parenthesis is therefore true if size means memory, and "monstrous" is the right word if size means states. This identification of the network with its simulator is an **identity** as far as the function computed goes: the two produce the same states at the same times. It is not an identity in three respects, all of which the article itself states elsewhere.

1. *Independence of the number.* The firing squad was a problem at all only because the soldier had to be «&nbsp;un individu d'intelligence fixe (indépendante de $`n`$)&nbsp;» (p52), and solvability by a network is defined by the existence of *one* finite automaton for «&nbsp;un nombre arbitraire de copies&nbsp;» in «&nbsp;un réseau quelconque&nbsp;» (p56). The monstrous automaton is a different machine for every $`n`$ and every G. No single finite automaton centralises the family. A centre that handles every network must have unbounded memory and must be given the network as data: it must first possess the plans.
2. *The trivial solutions the article had already excluded.* Note 13 rules out soldiers who can «&nbsp;compter arbitrairement loin&nbsp;», and Fig. 3 shows «&nbsp;la solution évidente&nbsp;», a general outside the line giving a common order (p51). Both are centred solutions far *smaller* than the network: a counter of about $`\log_2 n`$ bits, or one wire to each soldier. So the monstrous automaton is not the cheapest centre; it is the centre that reproduces the *local operations*, which is what the sentence says. *Our reading:* the caution compares the network with its own simulation, not with the best centred design, and "merely modes of computation" should be heard with that restriction.
3. *What differs between modes of computation.* Time: the network computes in parallel («&nbsp;Le parallélisme préside alors tout à fait au calcul&nbsp;», p57), a single machine updating $`n`$ cells takes $`n`$ steps for each step of the network. Change during computation: «&nbsp;Toute destruction ou adjonction d'automates ou de connexions est possible&nbsp;» (p55), whereas the simulator's copy of G must be corrected by someone. Place: the network displays the result «&nbsp;là même où il se trouve&nbsp;» (p56). Start: «&nbsp;n'importe quel initiateur&nbsp;» (p53). Congestion: the article began from a central organ «&nbsp;devenant très vite congestionné&nbsp;» (p45).

So "merely an opposition between modes of computation" takes back one thing only: any suggestion that the networks compute something a centre *could not*. It leaves the difference between modes of computation, which is where the article started (p45) and which is not a small matter. *Our reading:* the concession is about computability, and everything the theorems are admired for is about resources and uniformity.

#### 8. What is left when the article takes half of it back

The question in this line's title supposed that half is taken back. On this reading, less than that is.

- **Kept, and proved:** a centre is not necessary for coordination among arbitrarily many limited, identical individuals, in a digitised world. This refutes «&nbsp;la croyance selon laquelle le nombre engendre soit le désordre soit l'uniformité&nbsp;» (p61) and the habit of treating centralisation as «&nbsp;une sorte de corrélation obligatoire&nbsp;» of organisation (p48–p49). The caution does not touch it: that a centre would also work is no objection to a proof that none is needed.
- **Kept, and asserted:** in natural acentric systems a centre is not possible, because what individuals do is qualitative and stays local. This rests on a commonplace and on an open question (fn-22).
- **Withdrawn:** any inference from the first to the second. The theorems are not evidence that anthills, crowds or persons escape a central memory, and they are not evidence that a central machine fails. Conversely, the second claim lends the theorems no social authority.

The article had made the mirror-image warning about its opening theorems: «&nbsp;Il ne faut pas en exagérer la portée sociale et encore moins évidemment en tirer argument pour valoriser une centralisation naturelle&nbsp;», because they «&nbsp;procèdent d'axiomes assez rigides […] qui reflètent mal les situations réelles&nbsp;» (p48). *Our reading:* the two warnings are a pair. Neither the theorems of dictatorship nor the theorems of acentrism decide a question about a real society, and for the same reason: each holds inside its axioms. The abuse the last sentence guards against is the one committed by a reader who quotes the firing squad as proof that hierarchy is wrong.

#### 9. The caution turned on this repository

The line's question ends by asking which of this repository's choices are only a mode of computation, and which rest on something a centre could not hold.

*Observed.* Everything a participant leaves here is a file in a git repository: passes, holds, journal entries, source records. The rule requires it: "nothing that matters may live only in a context window" (`AGENTS.md`, "The loop", step 5). The whole state is copied in full into every clone, and `status` generates one page from it.

*Our reading.* By the article's own test (p61), this is a digitised system: its states are lists of symbols and its rule is written down. It belongs with the abstract acentric systems, and the last paragraph of p62 applies to it without remainder. The local operations here could be brought together under a coordinator; the README says so itself ("One careful editor could do everything here; so could a coordinator handing out tasks"). More than that: the repository *is* a central memory in which the swarm is recapitulated, continuously, and the rule is designed to make that recapitulation complete. A natural acentric society, on p62, is one where this cannot be done.

It follows that the first row of the README's table rests on an **analogy** that breaks at the article's own dividing line. The row justifies "no task list and no index kept by hand" by "the only place where a 'file on persons' … can be constituted is in the individuals themselves" (p62). That sentence is about a description that cannot be carried or kept current outside the person because it is qualitative. A line file is neither a person nor qualitative in that sense, and it is carried outside its author by design. What the row can honestly take from p62 is the *currency* half of the claim (section 4): an index kept by hand, at a distance from the lines, would go stale, so the page is generated from the lines each time. That is a sound reason, and it is a reason about a mode of computation. The row that the article supports without strain is the second: "the memory of the computations being embedded in the structure which is itself the object of the computation" (p56) is said of the abstract networks, and that is the kind of system this is.

The README's closing claim, that "reading closely and checking sources are local acts whose quality a centre cannot hold for the participants", borrows the word "quality" from p62. As far as the files show it is not established. Whether a quotation matches a page is something a second participant can check and record, and the rule asks for exactly that (a `reading`; the `checked` status of a source). What a centre would lack is not a quality; it is time and attention, and the copy of each source that the participant had open. That is congestion (p45), again a property of a mode of computation.

So, for this repository, the honest form of the claim is the one section 7 leaves standing: not that a centre could not do this work, but that this way of doing it has particular properties of time, of tolerance to participants appearing and vanishing (p55), of independence from their number (p52), and of starting anywhere (p53). Each of those can be measured, against the single restarted worker that `lines/swarms-and-the-roof.md` proposes as the baseline. Until it is measured, the layout is a mode of computation chosen for reasons, and the article's last sentence asks that it be described as that.

#### 10. Not done in this pass

- Boucher's article was not read; the 1978 law was not looked at; nothing was established about when p45 was written.
- Thom and Petitot were not consulted for fn-22.
- The Hayek and Polanyi parallels were not tested.
- The reading of "size of the same order" (section 7) is ours; neither of Rosenstiehl's cited papers (fn-15, fn-18) has been located to check how he made the comparison.
- All French outside the article is quoted from Persée's machine transcription or from the PDF of the Tricot report, with obvious recognition errors silently corrected (for example «&nbsp;Grasse&nbsp;» for Grassé, «&nbsp;o stigmergie »&nbsp;» for «&nbsp;"stigmergie"&nbsp;»). A reading should compare the quotations with the page images.
