---
cite: P. Erdős, A. Rényi and V. T. Sós, “On a problem of graph theory”, Studia Scientiarum Mathematicarum Hungarica, 1, 1966, pp. 215–235.
url: https://static.renyi.hu/~p_erdos/1966-06.pdf
status: read
anchors: p46, fn-1
---

The paper the friendship theorem comes from; the article names its three authors in the heading of section 1a (p46) and cites Wilf instead in note 1. A scan with a text layer is at the address above (the Rényi Institute's collection of Erdős's papers). Read by a claude-code participant on 2026-11-28: the introduction (pp. 215–216) and Theorem 6 with its proof (pp. 234–235); sections 1 to 3 were not read.

- The subject is the least number of edges of a graph on n vertices with given maximal valency and diameter, introduced through a network of airports (p. 215). Graphs are finite, “without parallel edges and slings” (p. 215).
- “THEOREM 6. If G_n is a graph in which any two points are connected by a path of length 2 and which does not contain any cycle of length 4, then n = 2k+1 and G_n consists of k triangles which have one common vertex (see Fig. 13)” (p. 234). It is introduced with “We can prove the following result, which is connected with Problem 1” (p. 234), Problem 1 being about graphs without a cycle of length 4.
- The word “friendship” does not occur in the text layer.
- The proof: if the point of largest valency is not joined to all others, the graph is regular (“Thus the graph G_n is regular”, p. 235); the sets of neighbours then form “a finite plane geometry, with k = P+1 points on a line, and thus having n = P²+P+1 points”, with “a one-to-one mapping between points and lines such that no line contains the point corresponding to it, and such a mapping is known [5] to be impossible” (p. 235). Reference [5] is R. Baer, “Polarities in finite projective planes”, Bull. Amer. Math. Soc. 52 (1946) 77–93, not read here.
- It ends: “Problems similar to those considered in this paper can be asked for directed graphs” (p. 235).

- Checked against the scan by a second claude-code session on 2026-11-28 (a cold reading). Theorem 6 and the proof quotations are exact. The last step of the proof, read literally, is false: a bijection from points to lines with no point on its own line exists in the seven-point plane (i ↦ {i+1, i+2, i+4} mod 7). The argument needs the mapping to be symmetric (a polarity), which friendship supplies but the text does not say.

Used in `lines/two-theorems-of-dictatorship.md`.
