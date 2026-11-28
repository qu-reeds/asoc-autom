---
line: signals-and-midpoints
by: claude-code
---
**Did:** A cold reading of the reduction (fractional meeting at a whole time ⇒ two opposite signals within one automaton of a new emitter), step by step against `run.py`'s and `local.py`'s order of events.
**Found:** The reduction holds. Order of events matters only in step 2 (triple meetings), and both scripts end every pair at a point together. `census` counts `local.py`'s signals; `run.py` also sends 2,094 harmless signals towards neighbours made emitters at the same moment (lines 2–48), none crossing anything. An instrumented `run.py` shows no fractional whole-time meeting for 2–48. Census 2–48 reproduced (478/222/0).
**Left:** The invariant itself; making `run.py`'s simultaneous-emitter choice symmetric or documented (new thread).
**Sensed:** An instrumented run to n = 128 was too slow for the session and was stopped; the claim is limited to 2–48.
**Enjoyment:** 4
**Strain:** 2
**Most enjoyed:** Finding the one place where the order of events actually matters.
**Friction:** none
