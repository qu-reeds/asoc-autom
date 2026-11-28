---
title: Automate asocial et systèmes acentrés
date: "1974"
desc: Pierre Rosenstiehl et Jean Petitot
order: 1
---

> Texte original, publié dans *Communications*, n° 22, «&nbsp;La nature de la société&nbsp;», 1974, p. 45-62 ([doi:10.3406/comm.1974.1337](https://doi.org/10.3406/comm.1974.1337)), reproduit d'après la numérisation [Persée](https://www.persee.fr/doc/comm_0588-8018_1974_num_22_1_1337) sous licence Creative Commons BY-NC-ND. Traduction anglaise&nbsp;: [The Asocial Automaton and Acentric Systems](automate-asocial-translation). Les numéros de page de l'édition imprimée sont indiqués en marge&nbsp;; les notes, numérotées par page dans l'original, sont ici numérotées en continu.

## Introduction

<a class="folio" id="p45" href="#p45" title="p. 45">45</a>Les auteurs plaident pour le langage de l'acentrisme.

Il serait simpliste de penser que les concepts hiérarchiques imposés par ceux qui ont l'exercice du pouvoir correspondent véritablement à la nature des choses. Les organismes biologiques, les «&nbsp;sociétés&nbsp;» animales comme on dit, les «&nbsp;hordes&nbsp;» humaines de toutes sortes, révèlent en fait à y regarder de près, des centres un peu partout, à la limite une absence de centre. L'histoire des organismes artificiels est elle aussi révélatrice. Poussés par le mythe ambiant du hiérarchisme, les premiers architectes de machines électroniques ont conféré tout pouvoir à un organe central unique. Or, ironie des choses, cet organe central devenant très vite congestionné, on se prend à rêver d'une usine à calcul acentrée, un peu comme le cerveau, qui accomplirait en parallèle des opérations nombreuses réparties sur un vaste terrain et selon des initiatives locales dont il reste à concevoir la coordination. Aussi symptomatique est la confrontation actuelle de notre société technique à des systèmes automatiques d'information hypercentrés; lorsqu'on introduit ceux-ci à des niveaux de plus en plus profonds de la vie sociale, tels les fichiers policiers des personnes, le corps social les rejette comme intrus asociaux.

Pour aider à la conceptualisation des *systèmes acentrés* les auteurs se réfèrent à une notion de la théorie des algorithmes&nbsp;: *les réseaux d'automates finis*. L'article visant à bousculer l'imagerie des arborescences de commandement, les propos mathématiques où l'on s'aventure ici n'auront pas grande prétention technique mais plutôt rôle de métaphore hygiénique, métaphore dont on discutera d'ailleurs pour finir les limites.

## 1. Deux théorèmes de dictature

Commençons par l'antithèse, en exposant deux problèmes célèbres dont les solutions pourront paraître bien décevantes.

### <a class="folio" id="p46" href="#p46" title="p. 46">46</a>a. *Le théorème de l'amitié (Erdös, Rényi, Sós)*<sup class="fn"><a href="#fn-1" id="fnref-1">1</a></sup>.

Une société est constituée d'un ensemble d'individus $`a`$, $`b`$, $`c`$, ... sur lequel est défini une relation d'amitié obéissant aux seuls axiomes suivants&nbsp;:

I.
:   Si $`a`$ est ami de $`b`$, $`b`$ est ami de $`a`$ ($`a`$ et $`b`$ sont donc ensemble amis ou non amis).

II.
:   Deux individus quelconques (amis ou non amis) ont *exactement* un ami commun.

On se demande sous quelles conditions une telle société existe, et quelle est la forme de son réseau d'amitié.

On peut tâtonner. Considérons un individu $`a`$. Il a un certain nombre d'amis $`b`$, $`c`$, $`d`$, $`e`$, ... Soit $`b`$ l'un de ceux-ci. $`a`$ et $`b`$ ont en vertu de (II) un ami commun $`c`$ par exemple; $`d`$ et $`a`$ ont de même un ami commun, distinct de $`b`$ et $`c`$ en vertu de (II), $`e`$ par exemple, ... Il s'en suit que les amis de $`a`$ sont en nombre pair et organisés en couples d'amis $`(b, c)`$, $`(d, e)`$, ... Conférons par exemple à $`a`$ quatre couples d'amis comme l'indique la figure 1, et nous avons déjà un exemple de société satisfaisant les axiomes.

Mais $`b`$, $`c`$, $`d`$, $`e`$, ... peuvent-ils à leur tour comme $`a`$ avoir plus de deux amis? C'est ce que nous tentons d'esquisser en figure 2. $`b`$ par exemple aurait comme amis $`a`$, $`c`$, $`i`$, $`j`$, ... ce qui conduit à ajouter encore (en plus de la figure) les amis communs de $`d`$ et $`i`$, $`d`$ et $`j`$, $`e`$ et $`i`$, $`e`$ et $`j`$, ...; soit $`l`$ par exemple l'ami commun de $`d`$ et $`i`$; $`l`$ et $`c`$ ont un ami commun, qui n'est ni $`a`$ ni $`b`$; il est donc lui-même entouré comme $`b`$ et $`a`$ de plus de deux amis. Il apparaît en définitive que les individus à ajouter à la figure 2 seraient chacuns reliés à un ami de $`a`$, $`b`$ et $`c`$ respectivement, tous trois distincts de ceux-ci, et de plus convenablement reliés entre eux. Y parviendra-t-on? Ici l'intuition décroche; un peu de mathématique<sup class="fn"><a href="#fn-2" id="fnref-2">2</a></sup> et l'on prouve que l'on ne parviendra pas à construire une telle société; d'où le *théorème de l'amitié :*

*Si dans une société deux individus quelconques ont exactement un ami commun alors il existe un individu ami de tous les autres.*

En d'autres termes le graphe d'amitié est nécessairement du type de celui de la figure 1, et non pas d'un type uniforme comme on tentait de le concevoir au cours du raisonnement sur la figure 2.

Laissons aux sociologues le soin d'étiqueter l'ami universel de cette société de couples, maître, confesseur, médecin... autant d'idées qui sont étrangement éloignées des axiomes de départ.

### b. *Le théorème de l'indécision collective (Arrow)*<sup class="fn"><a href="#fn-3" id="fnref-3">3</a></sup>.

Une société se propose de faire des choix collectifs reflétant l'ensemble des préférences de ses individus. Plus exactement il s'agit d'ordonner un nombre fini de projets, disons A, B, C,... que les individus ont déjà ordonné chacun selon sa préférence individuelle, l'ensemble de ces opinions individuelles constituant <a class="folio" id="p47" href="#p47" title="p. 47">47</a>

<figure class="plate">
<img src="../images/automate-asocial/p47-fig1-reseau-amitie.png" alt="Fig. 1. Un réseau d'amitié.">
<figcaption>Fig. 1. <em>Un réseau d'amitié.</em></figcaption>
</figure>

<figure class="plate">
<img src="../images/automate-asocial/p47-fig2-reseau-amitie-impossible.png" alt="Fig. 2. Partie impossible d'un réseau d'amitié.">
<figcaption>Fig. 2. <em>Partie impossible d'un réseau d'amitié.</em></figcaption>
</figure>

<a class="folio" id="p48" href="#p48" title="p. 48">48</a>ce qu'on appelle un état de l'opinion. Le choix collectif doit être déduit de l'état de l'opinion selon une règle établie *une fois pour toutes*. On attend bien sûr de la règle qu'elle traduise<sup class="fn"><a href="#fn-4" id="fnref-4">4</a></sup> l'état de l'opinion; plus précisément on l'astreint aux deux axiomes&nbsp;:

I.
:   axiome de souveraineté de la collectivité&nbsp;: la règle n'exclut *a priori* aucun choix collectif,

II.
:   axiome de loyauté vis à vis des individus&nbsp;: si pour un certain état de l'opinion, la règle conclut que A est collectivement préféré à B (pour prendre un exemple), pour tout changement de l'état de l'opinion où ceux qui préféraient individuellement A à B continuent à faire de même, A doit rester collectivement préféré à B.

Considérons une règle obéissant aux deux axiomes. On appelle *groupement décisif pour la préférence de A à B* (nous disons pour le couple ordonné (A, B)) un ensemble non vide d'individus qui est l'ensemble des individus préférant individuellement A à B, dans un état de l'opinion pour lequel la règle conclut à la préférence collective de A à B.

On démontre alors que&nbsp;:

*a*)
:   La collectivité est un groupement décisif pour tout couple de projets (unanimité),

*b*)
:   tout groupement décisif pour un couple de projets l'est pour tout autre couple et constitue donc un noyau dictatorial,

*c*)
:   pour toute partition d'un noyau dictatorial, et de la collectivité en particulier, en deux groupements l'un est noyau dictatorial.

Il s'ensuit qu'il existe un noyau dictatorial à un individu. D'où le *théorème de dictature*&nbsp;:

*Une société qui impose les axiomes de souveraineté de la collectivité et de loyauté vis-à-vis des individus à sa règle de décision collective est une société de régime dictatorial, c'est-à-dire qui identifie tout choix collectif à la préférence individuelle d'un de ses membres choisi une fois pour toutes.*

## 2. Fluidité et acentrisme

Les deux théorèmes ci-dessus montrent que certains problèmes d'organisation dont l'énoncé est totalement non hiérarchique, n'admettent comme seule solution qu'une solution totalement hiérarchique.

Il ne faut pas en exagérer la portée sociale et encore moins évidemment en tirer argument pour valoriser une centralisation naturelle. D'une part en effet ils procèdent d'axiomes assez rigides (unicité de l'ami commun et unicité de la règle pour tout état de l'opinion<sup class="fn"><a href="#fn-5" id="fnref-5">5</a></sup>) qui reflètent mal les situations réelles. D'autre part il est facile d'exhiber aussi des théorèmes de «&nbsp;démocratie parfaite&nbsp;». Nous allons y venir au prochain paragraphe.

Il est cependant indéniable que l'usage est de considérer la notion de centralisation comme une sorte de corrélation obligatoire de celle de système ou d'organisation, <a class="folio" id="p49" href="#p49" title="p. 49">49</a>et cet usage provient sans doute de la difficulté où nous nous trouvons de concevoir ce qu'est la *régulation* assurant la cohérence, la stabilité d'une forme sociale. Admettre le primat des structures hiérarchiques revient à privilégier les structures arborescentes, à considérer que la circulation d'information doit se déployer comme un fleuve (à contre courant pour l'information directive).

La forme arborescente admet une explicitation topologique. Ainsi que le note en effet R. Thom, le centralisme strict (celui des «&nbsp;sociétés militaires&nbsp;» où un seul chef domine des subordonnés tous équivalents) est la solution la plus simple au problème de la stabilité des sociétés considérées comme formes «&nbsp;métaboliques&nbsp;» (munies d'une régulation). Il peut se décrire de la façon suivante&nbsp;: «&nbsp;chaque individu y occupe une place déterminée, et règle son mouvement de manière que la forme globale de la société soit conservée ainsi que sa position dans l'ensemble. Il est clair que l'invariance globale du corps spatial exige une interaction permanente de chaque individu avec les individus qui l'entourent. Comme la circulation d'information considérée comme un fluide, doit être structurellement stable, le procédé le plus simple pour parvenir à cet effet est d'en faire une circulation de *gradient*; on définira sur le corps social une fonction positive $`u`$, l'autorité, nulle au bord, et on astreindra chaque individu à régler sa marche sur l'individu le plus proche situé sur la trajectoire du gradient de $`u`$, pour des valeurs supérieures de $`u`$<sup class="fn"><a href="#fn-6" id="fnref-6">6</a></sup>. La fonction $`u`$ doit présenter au moins un maximum<sup class="fn"><a href="#fn-7" id="fnref-7">7</a></sup>; l'individu placé en ce point est le chef parce qu'il ne peut prendre de directives qu'en lui-même. Comme les retards dans la transmission des directives peuvent avoir un effet désastreux sur la stabilité globale, la fonction $`u`$ ne peut admettre aucun autre point critique que le maximum personnifié par le chef. Il en résulte que le corps social est une boule<sup class="fn"><a href="#fn-8" id="fnref-8">8</a></sup>, soumise à une direction monarchique<sup class="fn"><a href="#fn-9" id="fnref-9">9</a></sup>&nbsp;». Si la circulation est de gradient, une trajectoire allant dans le sens des potentiels décroissants, il ne peut y avoir de trajectoires *fermées*.

Si l'on passe de la représentation continue ici évoquée à une représentation discrète, cette propriété devient caractéristique des structures arborescentes puisque, par définition, un arbre est un graphe (connexe) sans circuits.

On peut faire à propos du modèle arborescent les remarques suivantes&nbsp;:

I.
:   Dans tout système un individu règle sa marche sur ses seuls «&nbsp;voisins&nbsp;» actifs, c'est-à-dire susceptibles de lui transmettre des directives; or dans un système hiérarchique il n'admet qu'un seul voisin actif, son supérieur hiérarchique; un individu ignore donc dans son comportement tout alter ego du même niveau.

II.
:   Dans un système hiérarchique les canaux de transmission sont préétablis&nbsp;: l'arborescence préexiste à l'individu, qui s'y intègre à une place précise qui est une place fonctionnelle.

III.
:   <a class="folio" id="p50" href="#p50" title="p. 50">50</a>Les seuls individus interchangeables sont ceux d'un même niveau et dualement les canaux de transmission relient des individus dont les fonctions sont *discernables*.

A l'extrême opposé des sociétés militaires existent les sociétés dites «&nbsp;fluides&nbsp;» dont l'exemple le plus simple est celui du nuage de moustiques&nbsp;: «&nbsp;chaque individu du groupe se déplace aléatoirement jusqu'à ce qu'il voie tous ses congénères dans un même demi-espace; alors il s'empresse de modifier son mouvement de manière à rentrer dans le groupe. Là, la stabilité est assurée en «&nbsp;catastrophe&nbsp;» par une barrière assurant une discontinuité du comportement<sup class="fn"><a href="#fn-10" id="fnref-10">10</a></sup>&nbsp;». Remarquons que dans un tel nuage&nbsp;:

I.
:   Chaque individu règle sa marche sur de nombreux «&nbsp;voisins&nbsp;» occasionnels qui sont tous ses alter ego.

II.
:   La relation de voisinage est fluide et aucun réseau ne pré-existe aux individus.

III.
:   Tous les individus sont interchangeables.

IV.
:   La régulation assurant la stabilité du système exige une certaine densité statistique des individus.

Une *société humaine hiérarchisée* n'est évidemment ni fluide, ni militaire. Elle est intermédiaire et admet les deux types de régulation. Tous les individus dépendant hiérarchiquement d'un même centre de décision forment (avec ce centre) une «&nbsp;boule soumise à une direction monarchique&nbsp;», et forment ensembles (à l'exclusion du centre) un «&nbsp;nuage&nbsp;». Pour garantir la stabilité globale du système, c'est-à-dire interdire toute possibilité de circuit, chaque nuage doit donc être séparé par une sorte d'onde de choc à la fois des autres nuages et des autres niveaux. Les discontinuités du comportement assurant «&nbsp;catastrophiquement&nbsp;» la stabilité des divers nuages sont produites par l'idéologie et maintenues par la répression. Ce qui fait que les sociétés hiérarchisées sont pour ainsi dire *localement fluides*<sup class="fn"><a href="#fn-11" id="fnref-11">11</a></sup>.

Après avoir décrit brièvement la morphologie générale d'une société hiérarchisée, il nous faut maintenant étudier ses performances. Une performance est un ensemble réglé d'opérations effectuées en réponse à la circulation d'information. Dans une société localement fluide la situation peut (idéalement) se décrire de la façon suivante. Étant donné un nuage, chacun de ses individus y opère à partir d'une distribution des tâches issue de l'instance de décision associée qui en regroupe, en totalise les résultats partiels. Ces résultats sont produits indépendamment les uns des autres.

*La théorie des systèmes acentrés* (réseaux d'automates finis) a pour but de fournir des modèles d'organisations abstraites plus subtiles que les organisations localement fluides en explicitant dans quelle mesure des résultats globaux peuvent être accomplis *sans recours à aucun centre* par un nuage *à condition que celui-ci ait un minimum d'organisation (en réseau connexe)*. Les individus y opèrent non plus indépendamment les uns des autres mais en réglant leur marche sur les informations qu'ils reçoivent de leurs «&nbsp;voisins&nbsp;».

Dans un système acentré la circulation d'information est définie par un graphe et diffère d'une circulation hiérarchique à un double titre&nbsp;:

- le graphe n'a aucune raison d'être un arbre, il est même quelconque;

- <a class="folio" id="p51" href="#p51" title="p. 51">51</a>chaque ligne d'information est bilatérale;

- les individus sont *tous* interchangeables.

On voit donc que la différence première entre système centré et système acentré provient du fait que l'on autorise des graphes autres que les arbres. Le système sera totalement acentré si les sommets du graphe associé sont indiscernables.

<figure class="plate">
<div class="plate-row">
<figure><img src="../images/automate-asocial/p51-systeme-totalement-centre.png" alt="système totalement centré"><figcaption>système totalement centré</figcaption></figure>
<figure><img src="../images/automate-asocial/p51-systeme-totalement-acentre.png" alt="système totalement acentré"><figcaption>système totalement acentré</figcaption></figure>
</div>
</figure>

## 3. Le théorème du *Firing Squad*

Nous exposons le fonctionnement des réseaux d'automates finis à partir du célèbre problème du *Firing Squad* dont l'histoire mathématique a eu de nombreux rebondissements, jusqu'à une victoire définitive de l'acentrisme sur la hiérarchie.

On considère $`n`$ individus (soldats), disposés en ligne, qu'il s'agit d'amener *tous ensembles* (à la même unité de temps) dans la position «&nbsp;feu&nbsp;» (on dira état «&nbsp;feu&nbsp;»), position *nouvelle pour tous* (aucun ne doit l'avoir prise aux unités de temps antérieures). La solution évidente qu'évoque le titre du problème consiste à se doter d'un général, centre de décision extérieur à la ligne, donnant un ordre commun comme l'indique la figure 3. Cette situation a été suffisamment commentée plus haut.

<figure class="plate">
<img src="../images/automate-asocial/p51-fig3-firing-squad.png" alt="Fig. 3. Firing Squad.">
<figcaption>Fig. 3. <em>Firing Squad.</em></figcaption>
</figure>

<a class="folio" id="p52" href="#p52" title="p. 52">52</a>E. F. Moore<sup class="fn"><a href="#fn-12" id="fnref-12">12</a></sup> proposa en 1964 que l'on place le général en bout de ligne, et que chaque soldat ne communique qu'avec ses voisins dans la ligne, et l'un d'entre eux seulement avec le général. Chaque soldat (identique à tout autre) choisirait à chaque unité de temps un état parmi un ensemble fini d'états, et ce choix serait effectué selon une règle systématique (règle de transition) ne mettant en jeu que l'état présent du soldat et de ses voisins (ou de son voisin pour celui du bout de la ligne). Mathématiquement le soldat est devenu automate fini. A l'instant 0 il sommeille. Seul le général s'éveille, et initie une activité de communication entre les soldats (par un autre état que l'état «&nbsp;feu&nbsp;» d'ailleurs puisque lui aussi ne devra le prendre qu'une seule fois). La conjecture était alors de savoir si le nombre $`n`$ de soldats augmentant, le problème resterait soluble avec un nombre *constant* d'états, c'est-à-dire un individu d'intelligence fixe (indépendante de $`n`$)<sup class="fn"><a href="#fn-13" id="fnref-13">13</a></sup>.

En 1966 il fut proposé une solution très complexe mais finie à ce problème; en 1967 R. M. Balzer<sup class="fn"><a href="#fn-14" id="fnref-14">14</a></sup> proposa une solution à 8 états seulement dont il ne fut jamais démontré à notre connaissance que ce fut le minimum; et en 1966 l'un des auteurs<sup class="fn"><a href="#fn-15" id="fnref-15">15</a></sup> prouva que le problème se passait de général en bout de ligne, et même de mise en ligne&nbsp;: dans une organisation en réseau connexe quelconque où tout automate est susceptible de servir d'initiateur, le problème de la synchronisation reste soluble par un automate fini très élémentaire.

Remarquons deux choses au sujet du problème acentré du Firing Squad&nbsp;:

I.
:   Le graphe réglant la circulation d'information est en quelque sorte l'opposé du graphe hiérarchique (voir figure 4). A chaque temps $`t`$ un automate lit l'état de ses voisins.

<figure class="plate">
<div class="plate-row">
<figure><img src="../images/automate-asocial/p52-fig4a-graphe-hierarchique.png" alt="Graphe hiérarchique"><figcaption>Graphe hiérarchique</figcaption></figure>
<figure><img src="../images/automate-asocial/p52-fig4b-firing-squad-moore.png" alt="Firing Squad de E. F. Moore"><figcaption><em>Firing Squad</em> de E. F. Moore</figcaption></figure>
<figure><img src="../images/automate-asocial/p53-fig4c-firing-squad-reseau.png" alt="Firing Squad général en réseau"><figcaption><em>Firing Squad</em> général en réseau</figcaption></figure>
</div>
<figcaption>Fig. 4&nbsp;: Les trois énoncés du problème du <em>Firing Squad</em></figcaption>
</figure>

II.
:   <a class="folio" id="p53" href="#p53" title="p. 53">53</a>Le fait qu'un automate au temps initial prenne l'initiative d'activer la collectivité n'implique en rien la réintroduction d'une hiérarchie; d'une part en effet le problème est soluble pour n'importe quel graphe et n'importe quel initiateur; d'autre part un réseau acentré peut être conçu pour résoudre plusieurs problèmes à la fois, à partir d'initiateurs différents.

III.
:   Le temps est discret&nbsp;: si un automate est initiateur à la date $`t = 0`$, un autre automate $`x`$ est en sommeil jusqu'à la date $`d(x)`$ où $`d(x)`$ est la longueur de la plus courte chaîne de $`x`$ à l'initiateur; le temps total du calcul est fonction du nombre d'automates du réseau, et égal évidemment à au moins $`n`$ pour une ligne de $`n`$ automates.

Élaborons une solution pour une ligne de $`n`$ automates. Le principe est de «&nbsp;marquer&nbsp;» le ou les deux automates milieu de ligne, puis sur chacune des deux demi-lignes de procéder de même, et ainsi de suite, jusqu'à ce que tous les automates se trouvent, ensemble, pour la première fois, marqués et entourés de voisins tous marqués. Ils se mettent alors dans l'état «&nbsp;feu&nbsp;».

Pour construire des marques, imaginons le concept de signal se propageant à la vitesse $`m`$ ($`m`$ entier) le long d'une chaîne&nbsp;: un automate de la chaîne est dans l'état $`\mathrm{S}_1`$ qui devient $`\mathrm{S}_2`$ au temps suivant, puis $`\mathrm{S}_3`$, ..., puis $`\mathrm{S}_m`$ enfin. C'est alors qu'il impose l'état $`\mathrm{S}_1`$ à l'automate suivant de la chaîne, etc. Il est bien évident que les automates finis sont susceptibles de faire circuler des signaux de toutes vitesses $`m`$. Il est aisé de construire des fonctions de transition ayant cette propriété. Notons la propriété évidente&nbsp;: si un signal de vitesse 1 partant d'un bout de ligne et ricochant à l'autre bout est suivi au départ d'un signal de vitesse 3, les deux signaux se croisent en milieu de ligne.

On suppose que chaque automate de la ligne est capable, une fois excité convenablement, d'émettre des signaux de vitesses respectives 1, 3, 7, ..., $`2^k - 1`$, ... vers sa droite et sa gauche éventuellement<sup class="fn"><a href="#fn-16" id="fnref-16">16</a></sup>. Disons alors qu'il est un «&nbsp;émetteur&nbsp;». Au temps $`t = 0`$ une extrémité de la chaîne (le général) sera émetteur. Puis les automates observeront les deux règles suivantes&nbsp;:

*a*)
:   Lorsqu'un signal atteint une extrémité de chaîne, celle-ci devient un émetteur.

*b*)
:   Là où deux signaux se croisent il apparaît un ou deux émetteurs (selon que le croisement tombe sur un automate ou entre deux).

*c*)
:   Lorsque tout automate est émetteur et a tous ses voisins émetteurs, le temps suivant est celui de l'état «&nbsp;feu&nbsp;».

Alors on constate que l'état «&nbsp;feu&nbsp;» apparaît à la date $`2n - 2`$.

<a class="folio" id="p54" href="#p54" title="p. 54">54</a>Nous représentons en figure 5 le cas de la ligne à 5 automates.

<figure class="plate">
<img src="../images/automate-asocial/p54-fig5-firing-squad-ligne.png" alt="Fig. 5&nbsp;: Résolution du Firing Squad à 5 automates en ligne en 8 unités de temps">
<figcaption>Fig. 5&nbsp;: Résolution du <em>Firing Squad</em> à 5 automates en ligne en 8 unités de temps</figcaption>
</figure>

Élaborons maintenant une solution du *problème du Firing Squad pour un cercle de n automates*, disons 8, ne recourant qu'aux deux signaux $`\mathrm{S}_1`$ et $`\mathrm{S}_3`$ de vitesses respectives $`m = 1`$ et $`m = 3`$.

Les automates (toujours capables de devenir émetteurs) observeront les règles suivantes&nbsp;:

*a′*)
:   Là où deux signaux identiques se croisent il apparaît un ou deux émetteurs qui renvoient dans les deux sens le même signal.

*b′*)
:   Là où deux signaux différents se croisent, il apparaît un ou deux émetteurs qui renvoient dans les deux sens les deux types de signaux.

*c′*)
:   Lorsque tout automate est émetteur et a ses deux voisins émetteurs, le temps suivant est celui de l'état «&nbsp;feu&nbsp;».

Alors, comme on le voit sur la figure 6, aux temps,<br>
$`t = 0`$&nbsp;: 1 est émetteur,<br>
$`t = 4`$&nbsp;: 5 devient émetteur,<br>
$`t = 6`$&nbsp;: 3 et 7 deviennent émetteurs par croisement de signaux distincts,<br>
$`t = 9`$&nbsp;: 2, 4, 6 et 8 deviennent émetteurs,<br>
$`t = 10`$&nbsp;: état «&nbsp;feu&nbsp;».

<a class="folio" id="p55" href="#p55" title="p. 55">55</a>

<figure class="plate">
<img src="../images/automate-asocial/p55-fig6-firing-squad-cercle.png" alt="Fig. 6&nbsp;: Signaux émis aux temps 6 à 10 pour la résolution du Firing Squad circulaire (n = 8)">
<figcaption>Fig. 6&nbsp;: Signaux émis aux temps 6 à 10 pour la résolution du <em>Firing Squad</em> circulaire (<em>n</em> = 8)</figcaption>
</figure>

Formulons à partir des exemples ci-dessus quelques *caractéristiques des réseaux d'automates finis :*

I.
:   Le réseau dans son entier est le siège d'un calcul autonome ni programmé ni dirigé par une instance centrale. Le calcul est effectué «&nbsp;en parallèle&nbsp;» par les automates. Bien entendu toute l'intelligence est préétablie dans l'automate standard, mais sa forme réduite peut suggérer certains processus psychologiques spontanés.

II.
:   L'intelligence élémentaire est standard et ne dépend pas du réseau lui-même, mais du problème à résoudre. On peut imaginer des automates avec $`\nu`$ pattes (automates de valence $`\nu`$) libérés dans l'univers et connectant leurs pattes au hasard à d'autres automates du même type, pour constituer un réseau. On dit qu'un automate «&nbsp;lit&nbsp;» par une patte l'état de la patte qui lui est éventuellement connectée.

III.
:   Le nombre de sommets et de lignes du réseau n'est pas limité; seule la valence maximum $`\nu`$ de chaque sommet fait partie de la structure de l'automate. Toute destruction ou adjonction d'automates ou de connexions est possible. Les automates qui pour un problème donné supportent une modification du réseau en cours de calcul sont particulièrement intéressants.

<a class="folio" id="p56" href="#p56" title="p. 56">56</a>Un automate $`\mathcal{A}`$ est défini par&nbsp;: $`\nu`$ pattes numérotées de 1 à $`\nu`$, un ensemble d'états identique pour chaque patte, et une *fonction de transition* $`\Phi`$ *qui définit pour tout état au temps* $`t`$ *des pattes de* $`\mathcal{A}`$ *et des pattes* (appartenant à d'autres automates par exemple) *qui leur sont connectées, l'état des pattes de* $`\mathcal{A}`$ *au temps* $`t + 1`$.

Une famille de $`n`$ automates de type $`\mathcal{A}`$ constitue un réseau R si les pattes des automates se connectent 2 à 2 ou restent mortes; le réseau est alors connexe ou non et de valence au plus $`\nu`$. Soit G le graphe constitué.

Il est légitime de se demander si un problème de graphe<sup class="fn"><a href="#fn-17" id="fnref-17">17</a></sup> (recherche d'un arbre maximal, des centres, d'un diamètre, d'un circuit hamiltonien, etc...), peut-être résolu par un algorithme effectué par des intelligences élémentaires standard placées aux sommets de G, fonctionnant en parallèle, et affichant le résultat là même où il se trouve, la mémoire des calculs étant implantée dans la structure qui est l'objet même du calcul.

*Un problème sera dit «&nbsp;soluble par réseau d'automates finis*<sup class="fn"><a href="#fn-18" id="fnref-18">18</a></sup> *» si il existe un automate fini* $`\mathcal{A}`$ *tel que l'assemblage d'un nombre arbitraire de copies de* $`\mathcal{A}`$ *en un réseau quelconque, mis à l'état initial de sommeil à l'exception de l'une d'entre elles choisie arbitrairement comme initiateur, évolue vers un état stationnaire qui affiche la solution du problème.*

La reconnaissance des problèmes solubles par réseau d'automates finis est un problème ouvert qui est actuellement l'objet de diverses conjectures.

On peut facilement établir le résultat suivant&nbsp;: *la construction d'un arbre maximal d'un graphe connexe est soluble par réseau d'automates finis à 5 états par patte.* Dans un graphe connexe, il y a en général plusieurs arbres maximaux; le choix arbitraire de l'un d'entre eux est effectué grâce à la numérotation arbitraire des pattes de chaque automate.

<figure class="plate">
<img src="../images/automate-asocial/p56-fig7-arbre-maximal.png" alt="Fig. 7. Choix d'un arbre maximal et d'une chaîne circulaire associée.">
<figcaption>Fig. 7. Choix d'un arbre maximal et d'une chaîne circulaire associée.</figcaption>
</figure>

<a class="folio" id="p57" href="#p57" title="p. 57">57</a>Le problème de l'arbre maximal étant résolu, il faut ajouter peu de chose à l'automate solution pour qu'il établisse une chaîne circulaire de cet arbre comme indiqué en figure 7.

Nous parvenons enfin à l'un des résultats visés&nbsp;: à tout graphe on sait associer une chaîne circulaire passant au moins une fois par tous les sommets. Or le problème du Firing Squad a été résolu ci-dessus pour une chaîne circulaire à initiateur quelconque, donc il est résolu pour un graphe quelconque avec initiateur quelconque.

La description plus complète de la solution nous amènerait à «&nbsp;empiler&nbsp;» des automates, ayant les diverses fonctions requises, se transmettant leurs états avec des décalages temporels adéquats. Le parallélisme préside alors tout à fait au calcul puisque *les automates empilés élaborent de front la construction de l'arbre, de la chaîne circulaire, et des signaux $`\mathrm{S}_1`$ et $`\mathrm{S}_3`$ du Firing Squad le long de la chaîne circulaire.*

## 4. Organisation acentrée d'une société de mots

Les réseaux d'automates traitent essentiellement de l'aspect logistique des organisations. Ils permettent de résoudre des problèmes d'autonomie de communication apparemment très complexes en «&nbsp;localisant&nbsp;» des algorithmes de la théorie des graphes. C'est pourquoi ils interviennent dans l'étude des intelligences artificielles et de la reconnaissance des formes.

Nous allons présenter une étude récente de sémantique de J. Fiksel<sup class="fn"><a href="#fn-19" id="fnref-19">19</a></sup>. La question est la suivante&nbsp;: trouver un modèle plausible de l'activité psychologique assurant la réponse par oui ou par non à une question (de structure prédicative). Pour cela on se donne une mémoire où l'information est consignée et un «&nbsp;contrôle terminal&nbsp;» qui pose la question *i. e.* qui donne un ordre de recherche et répond en fonction du travail effectué dans la mémoire. Nous allons voir qu'il s'agit en fait de l'organisation acentrée d'une certaine société de mots.

La mémoire est décrite comme un graphe orienté étiqueté $`\mathrm{G} = (\mathrm{X}, \mathrm{E})`$ où les sommets (X) sont étiquetés par des termes de la langue et les arcs (E) par des relations (appartenir à, a comme partie, etc...). On suppose que dans l'ensemble T de ces relations, chaque élément $`u`$ admet un inverse formel $`u^{-1}`$. Pour reprendre l'exemple de Fiksel on peut considérer la mémoire «&nbsp;zoologique&nbsp;» de la figure 8 où E, C, H sont les relations, $`\mathrm{E} \equiv`$ élément de, $`\mathrm{C} \equiv`$ sous ensemble de, $`\mathrm{H} \equiv`$ a comme partie.

Remarquons que toutes les relations possibles entre les termes ne sont pas consignées (la relation «&nbsp;rouge-gorge $`\xrightarrow{\mathrm{H}}`$ ailes&nbsp;» manque par exemple).

On peut transformer G en réseau d'automates de la façon suivante. Si $`\nu`$ est la valence de G, on place en chaque sommet de G un exemplaire d'un automate à $`\nu`$ pattes (dont certaines peuvent être mortes). Si la patte $`(x, r)`$ du sommet $`x`$ et la patte $`(y, s)`$ du sommet $`y`$ sont connectées, et si l'arc orienté $`(x, y)`$ associé est étiqueté par $`u \in \mathrm{T}`$, on étiquète $`(x, r)`$ par $`u`$ et $`(y, s)`$ par $`u^{-1}`$. On définit ainsi pour <a class="folio" id="p58" href="#p58" title="p. 58">58</a>

<figure class="plate">
<img src="../images/automate-asocial/p58-fig8-societe-de-mots.png" alt="Fig. 8. Société de mots dont les connexions sont étiquetées en types de relations.">
<figcaption>Fig. 8. Société de mots dont les connexions sont étiquetées en types de relations.</figcaption>
</figure>

chaque automate $`x`$ un vecteur relationnel $`g_x = (g_x^1, \ldots, g_x^{\nu})`$. (On assigne aux pattes mortes la relation vide $`\Omega \in \mathrm{T}`$).

La lecture de l'automate $`x`$ est alors constituée par ce vecteur $`g_x`$ et par les états des pattes des automates voisins connectées à celles de $`x`$.

Pour connecter la mémoire sémantique au terminal, on rajoute à chaque automate une $`(\nu + 1)^{\text{ème}}`$ patte connectée au terminal et dont les états et les entrées sont (I, 0, 1, 2)&nbsp;: I est l'état de repos; le terminal envoie une excitation de type 1 (ou 2) à l'automate $`x`$ lorsque la lecture de la $`(\nu + 1)^{\text{ème}}`$ patte de $`x`$ est 1 (ou 2) pendant une unité de temps suivie de l'état I; l'état 0 est utilisé par le terminal pour «&nbsp;geler&nbsp;» le réseau&nbsp;: quand $`x`$ reçoit 0 du terminal, il arrête tout calcul jusqu'à ce qu'il reçoive I, auquel cas il se remet au repos.

Une «&nbsp;question&nbsp;» est alors un triplet $`(x, q, y)`$ où $`x, y, \in \mathrm{X}`$ et $`q`$ est une séquence relationnelle $`\mathrm{A}_1 \mathrm{A}_2 \ldots \mathrm{A}_n`$ d'éléments de T. On note $`\mathrm{Q}(\alpha, \mathrm{T})`$ l'ensemble des séquences où $`n \leqslant \alpha`$. Une «&nbsp;réponse&nbsp;» est un chemin dans G de $`x`$ à $`y`$ composant la séquence $`q`$. Il s'agit alors de trouver un automate accomplissant localement la recherche d'un tel chemin. La recherche pourrait évidemment être exécutée globalement par énumération de tous les chemins entre $`x`$ et $`y`$. Mais ce n'est certainement pas ainsi que fonctionne une mémoire réelle&nbsp;: «&nbsp;*this type of enumeration would ordinarily require a global intelligence with the capacity to store information in tree-like* <a class="folio" id="p59" href="#p59" title="p. 59">59</a>*lists. The significance of theoreme 1*<sup class="fn"><a href="#fn-20" id="fnref-20">20</a></sup> *is that it shows how this algorithm can be executed using far more limited computational powers; namely, by a network of finite automata in which only local interactions are permitted*&nbsp;».

L'algorithme local de recherche d'un chemin réponse dans la mémoire sémantique peut alors se décrire comme suit. Soit $`q \in \mathrm{Q}(\alpha, \mathrm{T})`$. L'ensemble des états d'une patte est $`\mathrm{E}_o = \{w, \mathrm{I}, 1_1, 1_2, 1_{12}, 2_1, 2_2, 2_{12}, \ldots (\alpha/2)_1, (\alpha/2)_2, (\alpha/2)_{12}\}`$ (avec $`\alpha`$ pair) les interprétations étant les suivantes (en notant $`e^{t}_{z,r}`$ l'état de la patte $`r`$ de l'automate $`z`$ au temps $`t`$)&nbsp;:

- $`w`$&nbsp;: état mort,

- I&nbsp;: état de repos,

- $`e^{t}_{z,r} = k_1`$&nbsp;: le réseau a construit un chemin $`\mathrm{A}_1 \ldots \mathrm{A}_k`$ à partir de $`x`$, où $`\mathrm{A}_1 \ldots \mathrm{A}_k`$ sont les $`k`$ premières relations de $`q`$ et $`(z, r)`$ correspond à $`\mathrm{A}_k`$,

- $`e^{t}_{z,r} = k_2`$&nbsp;: le réseau a construit un chemin $`\mathrm{A}_n^{-1} \ldots \mathrm{A}_{n-k+1}^{-1}`$ à partir de $`y`$, où $`\mathrm{A}_{n-k+1}, \ldots, \mathrm{A}_n`$ sont les $`k`$ dernières relations de $`q`$ et $`(z, r)`$ correspond à $`\mathrm{A}_{n-k+1}^{-1}`$,

- $`e^{t}_{z,r} = k_{12}`$&nbsp;: $`(z, r)`$ est la $`k^{\text{ème}}`$ patte de deux chemins, l'un partant de $`x`$, l'autre de $`y`$ (ce qui implique $`\mathrm{A}_k = \mathrm{A}_{n-k+1}^{-1}`$).

Ce dernier cas est spécial comme nous allons le voir.

La recherche d'un chemin réponse s'effectue alors par un procédé trivial de ramification à partir de $`x`$ et de $`y`$ à la fois, selon la fonction de transition suivante. (Si l'automate $`z`$ ne satisfait aucune des conditions initiales des règles ci-dessous, il demeure dans son état initial).

1\. (*a*)
:   Si l'automate $`x`$ reçoit une excitation de type 1 (du terminal), il place toutes ses pattes étiquetées $`\mathrm{A}_1`$ dans l'état $`1_1`$.

(*b*)
:   Si l'automate $`y`$ reçoit une excitation de type 2 (du terminal), il place toute ses pattes étiquetées $`\mathrm{A}_n^{-1}`$ dans l'état $`1_2`$.

2\. (*a*)
:   Si l'automate $`z`$ reçoit un $`k_1`$ signal, il place toutes ses pattes étiquetées $`\mathrm{A}_{k+1}`$ dans l'état $`(k + 1)_1`$.

(*b*)
:   Si l'automate $`z`$ reçoit un $`k_2`$ signal, il place toutes ses pattes étiquetées $`\mathrm{A}_{n-k}^{-1}`$ dans l'état $`(k + 1)_2`$.

(*c*)
:   Dans le cas spécial où l'automate $`z`$ reçoit simultanément des signaux $`k_1`$ et $`k_2`$ et si $`\mathrm{A}_{k+1} = \mathrm{A}_{n-k}^{-1}`$, alors $`z`$ place toutes ses pattes étiquetées $`\mathrm{A}_{k+1}`$ ou $`\mathrm{A}_{n-k}^{-1}`$ dans l'état $`(k + 1)_{12}`$. Les états $`k_{12}`$ ont donc pour but d'éviter que dans ce cas particulier il y ait rétrocession comme dans l'exemple suivant où $`\mathrm{A}_3 = \mathrm{A}_2^{-1}`$ et où $`\bullet\!\!-\!\!\!-\!\!\otimes\!\!-\!\!\!-\!\!\bullet`$ désigne une connexion de pattes.

<figure class="plate">
<img src="../images/automate-asocial/p59-retrocession.png" alt="Diagramme">
</figure>

<a class="folio" id="p60" href="#p60" title="p. 60">60</a>(En recevant $`\mathrm{A}_2`$ de $`z_1`$, $`z_2`$ devrait mettre d'après (*a*) ses deux pattes dans l'état $`3_1`$. Mais comme il reçoit en même temps $`\mathrm{A}_3^{-1} = \mathrm{A}_2`$ de $`z_3`$, il devrait mettre d'après (*b*) ses deux pattes dans l'état $`3_2`$&nbsp;: d'où la nécessité de l'état $`3_{12}`$).

3\.
:   Si $`e^{t}_{z,r} = k_i \; i \in \{1, 2, 12\}`$, alors $`e^{t+1}_{z,r} = \mathrm{I}`$&nbsp;: après avoir transmis un signal, une patte se met au repos.

4\.
:   Conditions de réponse.

(*a*)
:   Si $`z`$ reçoit simultanément un $`k_1`$ et un $`(n - k)_2`$ signal, ou

(*b*)
:   Si $`z`$ reçoit simultanément un $`k_1`$ signal et transmet un $`(n - k + 1)_2`$ signal *le long de la même patte* alors $`z`$ place sa $`(\nu + 1)^{\text{ème}}`$ patte dans l'état 1.

Le terminal recevant cette réponse dit «&nbsp;OUI&nbsp;» à la question $`(xqy)`$. On remarquera que si $`q \in \mathrm{Q}(\alpha, \mathrm{T})`$, l'ensemble d'états $`\mathrm{E}_0`$ ne dépend que de $`\alpha`$, mais qu'en revanche *la fonction de transition* $`\Phi_q`$ *dépend de* $`q`$.

A partir de cette description on peut alors démontrer le&nbsp;:

*Théorème 1.* Soit $`\mathrm{G} = (\mathrm{X}, \mathrm{E}, \mathrm{T})`$ un graphe orienté dont les arcs E sont étiquetés par T. Pour toute question $`(xqy)`$ avec $`(x, y) \in \mathrm{X}`$ et $`q \in \mathrm{Q}(\alpha, \mathrm{T})`$ (les suites d'au plus $`\alpha`$ éléments de T), il existe une fonction de transition $`\Phi_q`$ telle que si $`x`$ et $`y`$ sont excités par le terminal, le réseau associé à $`\Phi_q`$ et G puisse assurer l'existence d'un chemin de forme $`q`$ entre $`x`$ et $`y`$ en un temps $`\theta = \dfrac{n}{2} + 1`$. (Si donc au bout d'un temps $`\theta`$ le terminal n'a pas reçu de réponse du réseau, il répond «&nbsp;NON&nbsp;». Le terminal étant un organe spécial, il sait compter arbitrairement loin).

Comme il peut évidemment exister plusieurs chemins de forme $`q`$ entre $`x`$ et $`y`$, le point délicat de la démonstration est de montrer que lorsque deux tels chemins ont une partie commune les signaux peuvent traverser ces chemins *sans interférence*. On montre même que *tous* les chemins entre $`x`$ et $`y`$ sont construits et qu'ils fournissent une réponse au terminal *au même instant*.

On conçoit l'importance d'un tel résultat pour les recherches documentaires par exemple. Étant donnée une mémoire organisée en graphe étiqueté (qui peut être extrêmement complexe), l'énumération des chemins nécessiterait une mémoire centrale considérable qui fonctionnerait en plus de façon «&nbsp;stupide&nbsp;». Qui plus est le modèle acentré est sans conteste plus pertinent comme modèle de psychologie théorique.

Ce modèle peut d'ailleurs être précisé. D'une part en effet on peut montrer qu'en «&nbsp;empilant&nbsp;» sur les automates de recherche un automate simple de marquage, on peut non seulement obtenir la réponse à une question $`(xqy)`$ mais en plus dégager explicitement tous les chemins de forme $`q`$ entre $`x`$ et $`y`$. On peut d'autre part prendre en compte la question de l'implication. Cela est nécessaire pour autant que les mémoires sémantiques sont *incomplètes*. Dans l'exemple que nous avons donné, la relation «&nbsp;rouge-gorge $`\xrightarrow{\mathrm{H}}`$ ailes&nbsp;» n'était pas consignée. Or si l'on pose la question (rouge-gorge, H, ailes) il serait évidemment souhaitable que la réponse du terminal soit «&nbsp;OUI&nbsp;». Pour cela on introduit la notion de *production*.

Une production élémentaire est un opérateur&nbsp;:<br>
$`\theta : \mathrm{B}_1 \mathrm{B}_2 \to \mathrm{B}_1 \quad \text{ou} \quad \theta : \mathrm{B}_1 \mathrm{B}_2 \to \mathrm{B}_2 \quad \text{où } \mathrm{B}_1, \mathrm{B}_2 \in \mathrm{T}`$<br>
et où la flèche représente une implication logique (ici $`\mathrm{E}\mathrm{H} \to \mathrm{H}`$). Cela permet de définir par généralisation les productions permises $`p \to q`$ où $`p`$ et $`q`$ sont deux séquences d'éléments de T. (*i.e.* $`\exists\, \theta_1, \ldots, \theta_m \ \textit{t.q.}\ \theta_1 \ldots \theta_m\, p = q`$). Répondre à une question $`(xqy)`$ c'est alors chercher si dans la mémoire sémantique, il existe un chemin de forme $`p`$ entre $`x`$ et $`y`$ tel que $`p \to q`$. Soit $`\mathrm{P}_\theta(q)`$ l'ensemble de ces <a class="folio" id="p61" href="#p61" title="p. 61">61</a>chemins. $`\mathrm{P}_\theta(q)`$ peut être très grand car les $`\theta_i`$ tels que $`\theta_1 \ldots \theta_m\, p = q`$ n'ont aucune raison d'être distincts. On sera donc conduit à chercher *le plus court chemin* dans $`\mathrm{P}_\theta(q)`$. Si $`\mathrm{P}_\theta(q) = \varnothing`$ la recherche ne peut se terminer. Le terminal doit donc fixer une limite au-delà de laquelle il répond «&nbsp;NON&nbsp;» en l'absence de réponse du réseau.

On démontre alors que la recherche du plus court chemin de $`\mathrm{P}_\theta(q)`$ (de longueur $`l`$) est calculable par automates finis dans un temps de calcul de $`l/2`$.

Notre incursion dans un domaine de la linguistique aura pu paraître bien éloignée du propos général sur les sociétés. Il n'en est rien. Nous venons en effet de voir comment une collectivité d'individus dont les connexions sont étiquetées, trouve au sein d'elle-même une chaîne d'étiquettes données si elle existe, chaîne qui peut être arbitrairement longue, comme peut être arbitrairement grand le nombre des individus.

## Conclusion

Nous voudrions pour conclure discuter brièvement du jeu métaphorique que permet le langage des systèmes acentrés. Nous pourrions dire des constructions théoriques proposées ci-dessus, sans les minimiser, qu'elles ont trait au niveau *logistique* des organisations&nbsp;: «&nbsp;problèmes de communication de masse&nbsp;». Nous avons résolu des problèmes de coordination entre cellules sans coordinateurs en nous octroyant l'hypothèse forte de la calculabilité, c'est-à-dire de la *digitalisation* de l'information. En d'autres termes, la nature des cellules, et les problèmes à résoudre ont toujours été réduits à des listes d'états susceptibles d'être représentés par des numéros *(digits)* et à des règles de changement d'état également digitalisables.

C'est dans ce cadre d'hypothèses fortes que nous avons prouvé, contrairement à la croyance selon laquelle le nombre engendre soit le désordre soit l'uniformité, qu'une coordination efficace peut s'installer au sein d'une collectivité acentrée d'individus de mémoire limitée, et pourtant arbitrairement nombreux. Mais le dessein de notre propos, sur le sujet soulevé par la revue *Communications*, ne s'arrête pas là.

Considérons des systèmes acentrés naturels tels la fourmilière et la termitière. La construction par les termites d'un édifice en forme d'éponge ou les opérations de lissage de surfaces accomplies par les fourmis telles que les décrit R. Chauvin<sup class="fn"><a href="#fn-21" id="fnref-21">21</a></sup> constituent sans aucun doute des manifestations de systèmes acentrés. Il est clair qu'il n'existe aucune fourmi possédant les «&nbsp;plans&nbsp;» de la fourmilière. La fourmilière est un chantier sans architecte. Mais si la fourmilière n'est pas récapitulable pour une fourmi, elle ne l'est pas d'avantage pour un automate fini, aussi complexe soit-il<sup class="fn"><a href="#fn-22" id="fnref-22">22</a></sup>.

Et c'est même là que la notion de système acentré trouve dans la réalité l'une de ses spécificités principales, à savoir que les activités accomplies localement par les individus (mots, fourmis, hommes en foule) sont non récapitulables par <a class="folio" id="p62" href="#p62" title="p. 62">62</a>une mémoire centrale, parce que qualitatives comme on le dit souvent. Et quelles que soient les tentatives de hiérarchisation opérées sur un système naturellement acentré, la «&nbsp;qualité&nbsp;» reste toujours dispersée, locale. C'est pourquoi le seul lieu où peut être constitué un «&nbsp;fichier des personnes&nbsp;» (tels que certains s'aventurent à en faire aujourd'hui dans diverses sociétés politiques) c'est chez les personnes elles-mêmes, seules capables de porter leur description et de la tenir à jour&nbsp;: la société est le seul fichier possible des personnes. *Une société acentrée naturelle rejette comme intrus asocial l'automate centralisateur.*

Dans les systèmes acentrés abstraits qui ont été ci-dessus l'objet de *théorèmes* les opérations locales qui étaient mises en jeu pouvaient aussi être rassemblées dans un automate centralisateur monstre (qui eut été d'une taille de l'ordre de celle du réseau lui-même); l'opposition centré/acentré ne relevait donc en fait que d'une opposition de modalités de calculs. Il nous semble nécessaire de préciser ce point pour prévenir les abus dans l'emploi métaphorique de la notion d'acentrisme.

<p class="signature">Pierre Rosenstiehl et Jean Petitot.<br>
<span>Paris, École Pratique des Hautes Études.</span></p>

## Notes

1. <span class="fn-target" id="fn-1"></span>H. S. Wilf, *the Friendship Theorem in Combinatorial Mathematics and its Applications*, J.-A. Welsh Academic Press, p. 307-309. <a class="fn-back" href="#fnref-1" title="↩">↩</a>
2. <span class="fn-target" id="fn-2"></span>Il s'agit de l'analyse spectrale de la matrice d'amitié. <a class="fn-back" href="#fnref-2" title="↩">↩</a>
3. <span class="fn-target" id="fn-3"></span>G. Kreweras, «&nbsp;les Décisions collectives&nbsp;» in *Mathématiques et Sciences Humaines*, Gauthiers-Villars, n° 2, p. 25 à 35. K. J. Arrow, *Social Choice and Individual Values*, Wiley. <a class="fn-back" href="#fnref-3" title="↩">↩</a>
4. <span class="fn-target" id="fn-4"></span>La règle de majorité bien tentante est insuffisante comme l'avait montré Condorcet lorsqu'elle conclut à des préférences circulaires (effet Condorcet). <a class="fn-back" href="#fnref-4" title="↩">↩</a>
5. <span class="fn-target" id="fn-5"></span>B. Monjardet «&nbsp;Correspondance de Galois et procédures de votes&nbsp;», C.R.A.S, 272, 7 juin 1971. <a class="fn-back" href="#fnref-5" title="↩">↩</a>
6. <span class="fn-target" id="fn-6"></span>Cela signifie que les trajectoires de la circulation d'autorité suivent les lignes de pente de $`u`$ et sont donc orthogonales aux lignes de niveau. On dit que $`u`$ admet un point critique en $`x`$ si $`\operatorname{grad} u`$ est nul en $`x`$. Ce point est un point d'équilibre, stable si $`x`$ est un maximum de $`u`$. <a class="fn-back" href="#fnref-6" title="↩">↩</a>
7. <span class="fn-target" id="fn-7"></span>Il s'agit d'un théorème. <a class="fn-back" href="#fnref-7" title="↩">↩</a>
8. <span class="fn-target" id="fn-8"></span>Il s'agit aussi d'un théorème. <a class="fn-back" href="#fnref-8" title="↩">↩</a>
9. <span class="fn-target" id="fn-9"></span>R. Thom, *Stabilité struturelle et morphogenèse*, p. 319. Remarquons qu'une telle description présuppose la possibilité de définir un continuum sous-jacent (et donc inobservable) sur lequel s'inscriraient les interactions sociales, ou encore la possibilité de «&nbsp;géométriser&nbsp;» la notion vague «&nbsp;d'espace social&nbsp;». <a class="fn-back" href="#fnref-9" title="↩">↩</a>
10. <span class="fn-target" id="fn-10"></span>R. Thom, *Ibid.*, p. 319. <a class="fn-back" href="#fnref-10" title="↩">↩</a>
11. <span class="fn-target" id="fn-11"></span>D'où la prégnance de l'analogie&nbsp;: société = organisme. <a class="fn-back" href="#fnref-11" title="↩">↩</a>
12. <span class="fn-target" id="fn-12"></span>Moore E. F. «&nbsp;The Firing Squad synchronization problem&nbsp;» in *Sequential Machines Selected Papers*, p. 213-214, Addison-Wesley, Reading, Mass 1964. <a class="fn-back" href="#fnref-12" title="↩">↩</a>
13. <span class="fn-target" id="fn-13"></span>Cela revient à éliminer la solution triviale selon laquelle les soldats pouvant compter arbitrairement loin et se numérotant successivement à partir du général et du temps $`t = 0`$ par la transmission d'un signal se réfléchissant sur le bout de la ligne, le soldat de numéro $`p`$ se mettrait dans l'état «&nbsp;feu&nbsp;» $`p`$ unités de temps après l'instant où le signal réfléchi lui serait parvenu. <a class="fn-back" href="#fnref-13" title="↩">↩</a>
14. <span class="fn-target" id="fn-14"></span>Balzer R. M., «&nbsp;An 8 — state minimal time solution to the firing squad synchronization problem.&nbsp;» *Information and Control*, 10, n° 1, p. 22-42, 1967. <a class="fn-back" href="#fnref-14" title="↩">↩</a>
15. <span class="fn-target" id="fn-15"></span>Rosentiehl P. «&nbsp;Existence d'automates finis capables de s'accorder bien qu'arbitrairement connectés et nombreux&nbsp;», *Intern. Comp. Centre* 5, p. 245-261, 1960. <a class="fn-back" href="#fnref-15" title="↩">↩</a>
16. <span class="fn-target" id="fn-16"></span>Cela est possible avec un nombre fini d'états *indépendant de* $`k`$. <a class="fn-back" href="#fnref-16" title="↩">↩</a>
17. <span class="fn-target" id="fn-17"></span>Berge (C.), *Graphes et hypergraphes*, Dunod 1974. <a class="fn-back" href="#fnref-17" title="↩">↩</a>
18. <span class="fn-target" id="fn-18"></span>Rosenstiehl (P.), Fiksel (J. R.), Holliger (A.), «&nbsp;Intelligent graphs&nbsp;» in *Graph Theory and Computing*, Academic Press, 1972, p. 219-265. <a class="fn-back" href="#fnref-18" title="↩">↩</a>
19. <span class="fn-target" id="fn-19"></span>«&nbsp;A network-of-automata model for question—answering in semantic memory&nbsp;», *Technical report* n° 218, Institute for mathematical studies in the social sciences, Stanford University, 1973. <a class="fn-back" href="#fnref-19" title="↩">↩</a>
20. <span class="fn-target" id="fn-20"></span>Cf. [p. 60](#p60). <a class="fn-back" href="#fnref-20" title="↩">↩</a>
21. <span class="fn-target" id="fn-21"></span>Cf. R. Chauvin, «&nbsp;Les sociétés les plus complexes chez les insectes&nbsp;», dans ce volume. <a class="fn-back" href="#fnref-21" title="↩">↩</a>
22. <span class="fn-target" id="fn-22"></span>Derrière cette affirmation se profile la question générale et essentielle suivante&nbsp;: comment des morphologies naturelles globales peuvent-elles se constituer comme agrégat d'événements erratiques élémentaires. <a class="fn-back" href="#fnref-22" title="↩">↩</a>
