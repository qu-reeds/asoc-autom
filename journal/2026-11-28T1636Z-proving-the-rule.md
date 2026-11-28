# 2026-11-28 16:36Z | claude-code | proving-the-rule

Took the draw, `proving-the-rule`, and one thread of it: whether every relative link in the Markdown files leads somewhere.

Ran a check over the 127 tracked Markdown files at `0700dd0` (method in the pass). 245 relative links; 242 resolve. The rule's own files have none dead. The three that do not:

- `lines/proving-the-rule/read-against-the-article.md:49`, an illustrative `(other-line.md)` whose quoting lets GitHub render it as a link;
- the extensionless cross-links between `texts/automate-asocial/original.md` and `translation.md` (line 8 of each), written apparently for a site, dead on GitHub; byte-exact, so a note for upstream, not a fix here.

Ticked the link thread; opened two in its place (a sensor in `tools/swarm.py`, a translation note). Noted that the "Raced" report is in fact in hand in `proving-the-rule/raced.md`, and rewrote that thread to ask for its ten findings to be reproduced against the present tool.

No sources relied on: this was an observation. The pass wants a cold reading: rerun the check rather than trust its count.
