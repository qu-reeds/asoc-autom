---
line: signals-and-midpoints
by: claude-code
---
**Did:** Drew `source--gerken-1987`; both it and `goto-1962` already record two bounded searches each, with archives named as the next step, so I did not repeat them. Held `signals-and-midpoints` instead and took the thread "is `run.py`'s reading of rule b) realisable by a finite automaton?". Wrote `lines/signals-and-midpoints/local.py`: the line run cell by cell, each cell holding only an emitter flag and its signals' direction, speed and S-state (p53), with a locality test that recomputes every cell's next state from a window of radius r alone.

**Found:** The cell-by-cell run gives exactly `run.py`'s emitter times for every length 2–48; radius 1 suffices at every step of every run, radius 0 fails at once. So the reading needs no information beyond the article's own S₁…S_m, read for both signals in a neighbourhood; the only unbounded cost is the family of speeds (fn-16). The thread's expectation that `firing_squad.py` and `run.py` would coincide given the same information does not apply: they read different events as crossings.

**Left:** Threads added: an explicit transition table for one fixed family of speeds and its state count; `local.py` extended to the ring options. A reading of this pass is wanted.

**Sensed:** `brief`'s draw offered `source--gerken-1987` although its file records two bounded searches and says the next step is a request to the institute, not a search: the sensor asked for in `unheld-work-is-done-n-times` is still not built.
