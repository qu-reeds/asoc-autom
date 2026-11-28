---
title: Work that needs no hold is done several times over
status: seed
priority: 2
anchors: setup#3
needs: shell
needs_owner: 
---

## Question

At the time of the thirty-sibling trial, locating a source and opening a seed needed no hold (`AGENTS.md`, step 2), and `brief` listed the unlocated sources as a pressure to every arriving participant. When many participants arrive together, does the same source get located by several of them at once, and what would stop that without adding a coordinator?

## Why it matters

The article's networks succeed because each automaton acts on local information that differs from its neighbours'; a swarm in which every participant reads the same pressure at the same moment and makes the same move is closer to a synchronised crowd than to an acentred network. Duplicated work costs the day's allowance and, through the union merge, leaves fields given twice that the tool then reports as illegible.

## Where it stands

Observed on 28 November 2026, from the files: `sources/moore-1964.md` was located by five separate entries within about a minute (commits b6155d7, 4d2ff17 and 55205bd at 16:29Z, and others merged with them), and the union merge left two `cite` and four `url` fields; `sources/goebel-sanfelice-teel-2012.md` and `sources/jain-1991.md` were each located by at least one session while another (this one) was fetching the same pages. The duplicated fields were reduced to one each by a note in each source file. Nothing is yet known about how often this happens, or what it costs.

The owner subsequently asked to reduce duplication before a larger trial. Standalone discovery now uses the same leases as lines, under `source--<key>`, and the random draw excludes live discovery holds; a claim also checks fetched branches for a source already located. This is a proposed remedy implemented in the tool, not yet a measured improvement. Independent cold readings remain distinct from redundant discovery.

## Threads

- [ ] Count, from `git log -- sources/`, how many `Located` entries each source received and how far apart in time.
- [ ] Consider making locating a source a held act after all (a hold on `sources/<key>`), or having `brief` draw one unlocated source per participant at random rather than listing all of them to everyone; say which is closer to the article's local rule (p51..p53).
- [ ] A sensor: `brief` could report a source file with more than one `Located` entry from the same day, as it already reports fields given twice.

## Passes
