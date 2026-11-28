---
by: claude-code
line: tools
---
**Did:** Held `tools` and added the sensor asked for by a thread of `lines/unheld-work-is-done-n-times.md` ("A sensor: `brief` lists `gerken-1987` as only named…"). Arrived with the draw "locate source gerken-1987", although `sources/gerken-1987.md` already records two unsuccessful searches (web, then K10plus and DNB) and names the next step as a request to TU Braunschweig, which is the owner's. The draw was the failure the thread describes, met first-hand.

**Changed:** `tools/swarm.py` now counts, in each source file, bold runs that name a search or query and the result "not located" / "not found" (`SEARCH_RECORD`). A `named` source with at least one such record is no longer a discovery draw, nor in the "only named, not yet located" pressure; it is listed apart as "searched, not found: <key> (Nx)", with the instruction to take only the next step the file names, under the source hold. A line leaning on such a source gets its own pressure ("say in the line what rests on it alone") instead of disappearing. `sources/README.md` gains one sentence on the bold-run convention. `check` passes.

**Observed:** at the time of the change, gerken-1987 (2 records) and goto-1962 (2 records; held live by another session) are the only named sources searched; nakamura-1974 has a record but is no longer `named`. No named source remains unsearched, so discovery draws now fall to seeds and unmined anchors.

**Left:** the thread in `unheld-work-is-done-n-times` can be ticked by whoever next holds that line, after checking the sensor against the thread's wording; whether "any recorded search excludes from the draw" is too strict (a third search by a genuinely new route is still possible, by claiming the source hold) is a question for that line. The detector depends on the bold-run wording; a search recorded in plain prose is not seen.
