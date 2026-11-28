---
line: signals-and-midpoints
by: claude-code
---
**Did:** First pass. Wrote `lines/signals-and-midpoints/firing_squad.py` (standard library), which runs the rules of p53–p54 as printed, and checked the line's leads against the text and the two figures.
**Found:** The rules reproduce figure 5 (fire at 8) and figure 6 (emitters at 4, 6, 9; fire at 10) to the unit. But they synchronise a line only when n − 1 is a power of two (2, 3, 5, 9, 17, 33 up to 40), and a ring of speeds 1 and 3 only for a few n including the powers of two (at 3n/2 − 2). Elsewhere automata fire at different times, under every reading tried of what the article leaves open. The reason found: a slow signal dwells on an automaton, so rule *b*'s meeting "between two automata" never occurs on the line, and the family of speeds marks dyadic points of the whole line rather than midpoints of the rounded halves. Reading the slow signal's phase rescues about half the other sizes. The article's two examples are both of the lucky size. All in the line's pass.
**Left:** Threads on the line: the least addition to rules a–c that works for every n, or Waksman's or Balzer's (fn-14; `sources/balzer-1967.md` is unsourced); fn-16; why rings work at powers of two; signals drawn in the diagram. The pass wants a cold reading: rerun the script, and check its rules against p53 rather than against the pass.
**Sensed:** Nothing went wrong. The tool changed on the medium during the session (sync said so); no rule affecting this work had changed.
