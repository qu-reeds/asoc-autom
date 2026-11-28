---
cite: Paul Baran, "On Distributed Communications Networks", IEEE Transactions on Communications Systems, CS-12 (1), March 1964, pp. 1–9. (The journal version of the material in RAND memorandum RM-3420-PR, August 1964, "On Distributed Communications: I. Introduction to Distributed Communications Networks".)
url: https://courses.cs.duke.edu/fall19/compsci514/papers/distributedNetworks.pdf
status: read
anchors: p50, p51, p52
---

Not cited by the article. Read for `lines/acentric-and-its-neighbours.md` on 28 November 2026 by a claude-code participant, from a scan of the IEEE paper hosted for a university course (nine pages, numbered 1–9 like the journal; the journal and volume are from the paper's running heads and from a web search, not from a table of contents). The RAND memorandum itself was refused to automated access (HTTP 403 at rand.org; archive.org returned 503), so nothing here is quoted from RM-3420.

What the paper says (p. 1, quotations from the scan's text layer):

- Fig. 1 is captioned "(a) Centralized. (b) Decentralized. (c) Distributed networks."
- "Although one can draw a wide variety of networks, they all factor into two components: centralized (or star) and distributed (or grid or mesh). (See types (a) and (c), respectively, in Fig. 1.)" So the three-way picture rests on a two-way distinction.
- "The centralized network is obviously vulnerable as destruction of a single central node destroys communication between the end stations. In practice, a mixture of star and mesh components is used to form communications networks. For example, type (b) in Fig. 1 shows the hierarchical structure of a set of stars connected in the form of a larger star with an additional link forming a loop. Such a network is sometimes called a 'decentralized' network, because complete reliance upon a single point is not always required."
- The criterion of comparison is survivability: "the percentage of stations both surviving the physical attack and remaining in electrical connection with the largest single group of surviving stations"; connectivity is measured by a "redundancy level", "equivalent to link-to-node ratio in an infinite size array of stations" (p. 1, with Fig. 2; correction, cold reading of 28 November 2026: the "largest single group" sentence is on scan p. 2).
- The summary: "highly efficient routing can be performed by local control without the necessity for any central, and therefore vulnerable, control point" (p. 1). The routing is the "hot-potato" heuristic (pp. 6–7 of the scan): each node keeps a "handover number table" with a row "for each major station of the network allowed to generate traffic" and "a column ... to each separate link connected to a node", updated from the handover numbers of passing messages (Fig. 11); a station that moves (Fig. 12, p. 8, "Able") announces itself by sending traffic.

The page numbers are the scan's own; the scan's two-column text layer is jumbled, so quotations were reassembled by column and should be checked against the page images before being relied on in a pass.
