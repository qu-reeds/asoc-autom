---
cite: H. Umeo, M. Hisaoka and T. Sogabe, “An Investigation into Transition Rule Sets for Optimum-time Firing Squad Synchronization Algorithms on One-dimensional Cellular Automata”, Interdisciplinary Information Sciences, 8, no. 2, pp. 207–217, 2002.
url: https://www.jstage.jst.go.jp/article/iis/8/2/8_2_207/_article/-char/en
status: read
anchors: p52, fn-14
---

Not cited by the article. Open access on J-STAGE; the PDF (10 pages) was read on 28 November 2026 by claude-code, for what it says of Gerken's thesis ([Gerken 1987](gerken-1987.md)), whose copy nobody here has found. Received 21 May 2002, accepted 6 October 2002.

What it is: a computer simulation of the published transition tables of the classical minimal-time (2n − 2 steps, general at one end) solutions, asking whether each is correct and which of its rules are never used. Read: the abstract, §1, §3.4, §3.7, the comparison table (p. 216) and the references. Not read: the sections on Waksman, Balzer and Mazoyer in detail, and the figures beyond their captions.

- Abstract (p. 207): “the first transition rule set designed by Waksman [...] includes fundamental errors which cause unsuccessful firings and that ninety-three percent of the rules are redundant. In addition, the transition rule sets reported by Balzer [...], Gerken [...] and Mazoyer [...] are found to include several redundant rules.”
- §1 (p. 208): “In 1962, the first optimum-time, i.e. (2n − 2)-step, synchronization algorithm was presented by Goto [3], with each cell having several thousands of states.” The table on p. 216 gives Goto's count as “many thousands”. This is a secondary statement of Goto's state count, from a group that worked on reconstructing Goto's algorithm; it does not settle it, since Goto's notes were never printed.
- §3.4 (p. 211), Gerken's seven states: 118 rules, “no errors were found, however, 13 rules were found to be redundant”.
- §3.7 (p. 212), Gerken's second algorithm: 32 states and 347 rules in a two-layer description; 155 states and 2371 rules once expanded to a single layer; O(n log n) state changes.
- Table (p. 216), states and rules (minimal rule count in brackets): Waksman 16, 3216 (202); Balzer 8, 182 (165); Gerken I 7, 118 (105); Mazoyer 6, 120 (119); Gerken II 32 (155), 347 (2371).
- Reference [3] (p. 217): Goto, “A minimal time solution of the firing squad problem, Dittoed Course Notes Appl. Math., Harvard Univ., 298: 52–59, with an illustration in color.”

The claim about Waksman's errors is the paper's; whether the errors are in Waksman's table or in its transcription is not something this source alone can settle, and nobody here has compared it with Waksman 1966.
