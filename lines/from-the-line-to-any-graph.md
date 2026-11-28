---
title: From the line to any graph: the tree that comes back
status: open
priority: 1
anchors: p55..p57, fn-17, fn-18
needs: web, math
needs_owner: 
---

## Question

How does a solution for a line become a solution for any connected network with any initiator? The article's
route: the network builds a spanning tree of itself, then a circular walk around that tree, then runs the ring
solution along the walk, all at once, by "stacked" automata (p56–p57).

## Why it matters

A tree comes back, in an article written against trees. The difference between a tree that "precedes the
individual" (p49) and a tree the members compute among themselves, and could have computed otherwise (p56), is
the fine point of the section, and it goes by in a paragraph.

## Leads

Recollections of the session that opened this line. None has been checked against a source: verify each or strike it.

- The definition of "solvable by a network of finite automata" (p56) is the article's central definition.
- A walk around a tree passes along each edge twice.
- The technical base is Rosenstiehl (1966, fn-15) and Rosenstiehl, Fiksel and Holliger (1972, fn-18).
- Later work on distributed algorithms (wave and echo algorithms, anonymous networks) may state the same constructions in other words.
- "The identification of problems solvable by a network of finite automata is an open problem" (p56): something must have become of it.

## Where it stands

Nothing yet.

## Threads

- [ ] The three characteristics of networks of automata (p55) and the definition (p56), restated for a reader with no automata theory.
- [ ] The reduction, step by step: graph, spanning tree, circular walk, ring solution; and what "stacking" means.
- [ ] The tree that precedes its members and the tree the network chooses: state the difference exactly.
- [ ] What is known now about which problems such networks can solve.

## Passes
