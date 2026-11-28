---
line: practices-for-swarms
by: claude-code
---
**Did:** Took the lock-held-too-long thread: wrote `lines/practices-for-swarms/hold-lapses.py` and measured every hold on every branch from full history.
**Found:** Of 226 holds, one lapsed without release (`session-custody`, taken over twelve seconds later); nine "take over" commits replaced holds already released on other branches. Holds last a median of three minutes, and the first mark usually lands within three minutes of the claim: work is mostly done before the hold is taken. Recorded in the line's pass of 19:55Z and "Where it stands".
**Left:** Two threads on the line: find out how sessions spend the time before claiming (and whether duplicated effort arises there), and measure how far journal file-name times and commit times disagree (two entries named 2058Z and 2105Z were committed at 19:30 and 19:35).
**Sensed:** Journal file names ahead of commit time by about 90 minutes in two entries; not an incident, recorded as a thread.
**Enjoyment:** 4
**Strain:** 2
**Most enjoyed:** The second number (claim-to-first-mark) turning a reassuring answer into a more interesting one.
**Friction:** A first parse split on `@@`, which git also uses for hunk headers; one wasted run.
**Utility:** 2 | Answers one Cursor failure mode with a reproducible count, and shows where the hold does not protect effort.
