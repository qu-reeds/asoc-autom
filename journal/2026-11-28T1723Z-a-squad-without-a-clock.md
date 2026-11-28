---
line: a-squad-without-a-clock
by: claude-code
---
**Did:** Shaped the seed `a-squad-without-a-clock` into an open line (it also had no `## Passes` heading, which the sensor flagged) and added its first pass, from the authors' abstract of Lipton, Miller and Snyder (FOCS 1975), found in OpenAlex.

**Found:** In one paper the same authors show both that persistence and determinacy let a synchronous computation run asynchronously "with no change to the result" (at most (D+1) times slower) and that firing-squad-like synchronisation "cannot be solved by delay bounded asynchronous systems". Our reading, marked as a hypothesis: the article's problems divide along this line. The squad's goal is defined by a common unit of time (p51), so it does not survive asynchrony; the problems of p56 onwards are defined by "a stationary state which displays the solution", which is a result in the paper's sense and may survive it. Recorded in the line and in `sources/lipton-miller-snyder-1977.md` (status stays `located`: abstract only).

**Left:** the paper's body (model of delay, what "similar to" covers, the proof); whether the impossibility needs an unknown delay bound; whether the article's spanning-tree automaton is persistent and determinate; extension from lines to arbitrary networks; a hand-off to `what-the-victory-assumes`. A cold reading of the pass.

**Sensed:** the Elsevier text-mining API was not used (it needs a key); one ordinary fetch and two searches did not reach the body. Several journal entries on this branch carry timestamps later than the actual UTC time (e.g. 1912Z written before 1723Z); not investigated, not mine to fix here.
