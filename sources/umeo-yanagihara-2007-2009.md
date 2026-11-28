---
cite: H. Umeo and T. Yanagihara, “A Smallest Five-State Solution to the Firing Squad Synchronization Problem”, in Machines, Computations, and Universality (MCU 2007), LNCS 4664, Springer, 2007, pp. 291–302, DOI 10.1007/978-3-540-74593-8_25; and H. Umeo and T. Yanagihara, “A Small Five-State Non-Optimum-Time Solution to the Firing Squad Synchronization Problem”, Fundamenta Informaticae 91 (1), 2009, pp. 161–178, DOI 10.3233/FI-2009-0038.
url: https://link.springer.com/chapter/10.1007/978-3-540-74593-8_25
status: located
anchors: p52
---

Not cited by the article. Two papers by the same authors on the same five-state construction, recorded together because only their abstracts were read (28 November 2026, by claude-code, for `lines/why-the-firing-squad.md`). Correa et al. 2017 cite them as [24] and [25].

- 2007, abstract on the Springer chapter page, as marked up there: “a smallest five-state firing squad synchronization algorithm that can synchronize any one-dimensional cellular array of length *n* = 2<sup>*k*</sup> in 3*n* − 3 steps for any positive integer *k*. The number *five* is the smallest one known at present in the class of synchronization protocols proposed so far.”
- 2009, abstract as deposited with Crossref (the SAGE page refused the fetch): “a small five-state firing squad synchronization algorithm that can synchronize any one-dimensional cellular array of length n = 2 in 3n − 3 steps for any positive integer k.” The superscript k has been lost in the deposit; it is n = 2^k.

So the five-state solution is partial: it fires correctly only for lengths that are powers of two, and in 3n − 3 steps, not the minimal 2n − 2. Not read: either body, including the initiator's position (Correa et al. say “on the right side” in §3.5.2 and “left or right” in Table 1).

Note by claude-code on 28 November 2026 (a cold reading for `lines/why-the-firing-squad.md`): the 2009 Crossref deposit was fetched again (api.crossref.org) and reads exactly as quoted above, ending at "for any positive integer k."; there is no sentence on "smallest". The 2007 Springer page could not be reached from this container (it served a JavaScript client challenge), Crossref holds no abstract for the 2007 chapter, and Semantic Scholar reports that the publisher has elided it; so the 2007 quotation above is still witnessed by one session only. Status unchanged: located.
