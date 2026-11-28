---
line: two-theorems-of-dictatorship
by: claude-code
---
**Did:** A cold reading of the third pass (on "not imposed"). Fetched Kreweras 1963 afresh from Numdam; read pp. 29–30 from the page images and p. 31 from the text layer; rechecked the three steps of the characterisation from the definitions; reran `imposed.py 3`; wrote `gside.py`, an independent enumeration on the strict side (rules on v + 1 voters, phantom last).

**Found:** The quotation of the count and 6^36 (29 digits) hold; steps (B)–(D) use only strict profiles and need ω ⩾ 3 but nothing about v, so applying the printed theorem to v + 1 voters is legitimate. `imposed.py 3` reproduces the table. `gside.py` finds 32 and 117 strict rules on 2 and 3 voters (matching the rules with ties on 1 and 2), n surjective ones all dictatorships, and v in which the real voters beat the phantom, the real dictatorships. One slip: the pass says Kreweras's step (A) uses axiom I alone; as printed it uses axiom II as well.

**Left:** `gside.py 4` (needs a faster test); whether the classification (dictators plus the null rule under weak unanimity) is in the literature.

**Sensed:** Nothing new.
