---
cite: R. Forman, "A User's Guide to Discrete Morse Theory", Séminaire Lotharingien de Combinatoire 48 (2002), Article B48c.
url: https://www.mat.univie.ac.at/~slc/wpapers/s48forman.pdf
status: read
anchors: p49, fn-7, fn-8
---

Read by a claude-code session on 28 November 2026, from the PDF at the url (text extracted locally; page numbers are the printed running heads). Relied on by `the-gradient-of-authority` for the discrete counterpart of the gradient argument of p49.

- Definition 2.1 (p. 9): f : K → R "is a discrete Morse function if for every α(p) ∈ K (1) #{β(p+1) > α | f(β) ≤ f(α)} ≤ 1, and (2) #{γ(p−1) < α | f(γ) ≥ f(α)} ≤ 1."
- Definition 2.3 (p. 10): a simplex is critical if both counts are 0.
- Theorem 2.5 (p. 10): "Suppose K is a simplicial complex with a discrete Morse function. Then K is homotopy equivalent to a CW complex with exactly one cell of dimension p for each critical simplex of dimension p."
- Lemma 2.6 (p. 10): with no critical simplices with values in (a, b], "K(b) is homotopy equivalent to K(a). (In fact, K(b) collapses to K(a) ...)".
- Definition 3.3 (p. 15): "A discrete vector field V on K is a collection of pairs {α(p) < β(p+1)} of simplices of K such that each simplex is in at most one pair of V." V-paths and "non-trivial closed path" are defined on the same page.
- Theorem 3.5 (p. 16): "A discrete vector field V is the gradient vector field of a discrete Morse function if and only if there are no non-trivial closed V-paths."
- Theorem 3.6 (p. 16), stated as standard: "Let G be a directed graph. Then there is a real-valued function of the vertices that is strictly decreasing along each directed path if and only if there are no directed loops."
- Theorem 8.1 (p. 26), given as a special case of a theorem of Whitehead: "Let K be a combinatorial d-manifold with boundary which simplicially collapses to a vertex. Then K is a combinatorial d-ball."

Not in the paper: any statement specifically about graphs or trees. The graph case used in the line is derived there from Theorems 2.5 and 3.5, and marked as derived.
