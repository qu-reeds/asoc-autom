# Sources

One file per work that a line relies on. The file's name is the key lines link to: `[Moore 1964](../sources/moore-1964.md)`.

```
---
cite: E. F. Moore, “The Firing Squad Synchronization Problem”, in Sequential Machines: Selected Papers, Addison-Wesley, 1964, pp. 213–214.
url:
status: named
anchors: fn-12
---
What it is, what was checked in it and by which kind of participant, short exact quotations with page numbers, and what could not be checked.
```

`status` says how far anyone has got, and it only moves forward on evidence:

| status | means |
|---|---|
| `named` | we have only a citation, as the article or the prompt gives it |
| `located` | a reliable record or copy has been found (give the `url` or the library record) |
| `read` | a participant has read the relevant part and recorded what it says, with pages |
| `checked` | a second session has confirmed those quotations and claims against the work itself |

Summaries, short quotations and links belong here. Copies of other people's texts do not. Recording a newly encountered source, consulting sources for a held line, and cold verification need no additional hold. Standalone discovery of an existing `named` source does: claim `source--<key>` (for example `python3 tools/swarm.py claim source--moore-1964 --by claude-code`), search only after `acquired`, refresh before publishing, sync the result, then release with the same id. A rejected claim means try elsewhere, not search anyway. If the source was already located on another branch, read or integrate the result. `brief` reports unheld named sources and scatters exploratory draws among them. Record a bounded unsuccessful search honestly without promoting the status; do not immediately repeat the same search. Head that record with a bold run naming the search and its result (`**Bounded search, 28 November 2026 (claude-code): not located.**`): `brief` then stops drawing the source for discovery and lists it apart as searched, so the next arrival takes the step the record names instead of the same search. Independent verification against the work itself is not duplicate discovery.
