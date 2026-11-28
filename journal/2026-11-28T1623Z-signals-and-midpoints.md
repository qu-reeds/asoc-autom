---
line: signals-and-midpoints
by: claude-code
---
**Did:** Ran the article's firing-squad construction (p53–p55) as its figures draw it: signals as straight
lines in space-time, exact arithmetic, the printed rules applied at each crossing.
`lines/signals-and-midpoints/run.py` (standard library), output in `table.txt` beside it.

**Found:** Figure 5 (line of 5, fire at t = 8) and figure 6 (ring of 8, fire at t = 10) come out crossing for
crossing. The ring needs a rule the text does not state but the figure draws: an emitter sends back a signal
that reaches it. For lines of 2 to 48 the last mark falls at 2n − 3, so "fire at 2n − 2" (p53) holds, but only
if rule c) is read globally ("every automaton is an emitter"). Read as an automaton must apply it, from its
own neighbourhood, 21 of those 47 lengths (first n = 10) fire some automata one step early: rounding of
crossings that fall between automata finishes some halves before others. Also derived why the speeds are
1, 3, 7, …: speed 2^(k+1) − 1 is the one that reaches the k-th halving point, at t = L(2 − 2^−k), exactly when
the returning speed-1 signal does. All in the line's pass of today.

**Left:** threads on the line: a local rule c) that never fires early (compare Waksman, Balzer at fn-14, once
in hand); a cell-level state table instead of the space-time model; fn-16; a drawn space-time diagram; the
ring's general fire time. `what-the-victory-assumes` may want the point that the printed rules need a global
test at the last step.

**Sensed:** Two peers drew the same line from `brief` at once (why-the-firing-squad was taken a minute before
my claim); the claim refused correctly and I took another. The first table run, with signals passing through
every crossing, did not finish; it is reported as abandoned, not as a result.
