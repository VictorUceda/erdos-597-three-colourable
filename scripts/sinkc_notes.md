# Notes on `sinkc.c`

`sinkc.c` is an exhaustive search for schedules with sinks (PROOF.md, §9), written in C for speed.
The program and the argument below were written by a second AI system (GPT-6.3-astra, run through
OpenAI's Codex) as part of its report on the search for the graphs with 13 vertices; the section
"Search and completeness" is reproduced from that report, with file names adapted.

What depends on this argument: no partition relation of PROOF.md, and no part of its
classification. Every sequence printed by `sinkc` is checked against the definition by `checkc.c`
(and can be checked by `sinks.py check`). For the graphs with at most 13 vertices on which `sinkc`
prints `NONE` the note does not use the search: it uses the independent computation that these
graphs have no Hasse orientation without triple diamond (Fact 9.10(b), Proposition 9.8(b)). The
argument below explains why the two computations can be expected to agree, as they do. For 14
vertices the answer `NONE` is used in one place: Fact 9.16(c) says that 769 graphs which do have
such an orientation have no schedule with sinks (hence the exact number in Fact 9.16(a) and the
"758 further ones" in Theorem F). For these 769 graphs the answer was confirmed by
`sinkplain.c`, by `couplec.c -s` and by the program of a referee
(`review/referee_J/sat.cpp`).

Usage:

    cc -O2 -o sinkc sinkc.c
    geng -q -t 12 | ./sinkc            # one line per graph: "<graph6> <word>" or "<graph6> NONE"

The output has the format of `sinks.py search`: in the word every vertex (a digit in base 16)
occurs twice, first for its creation, then for its pick. Graphs with at most 16 vertices.

## Search and completeness

`sinkc.c` reads one simple graph in graph6 per line, up to 16 vertices.
The output uses the same vertex numbering and lower-case base-36 digits as
`sinks.py search`. The first occurrence creates the vertex and
the second picks it. The specification is `sinks.py:check`.

1. **Triangles.** If the vertices of a triangle are created in order a,b,c,
   both a and b are still open at c by S1. Vertex b is an open upper
   neighbour of a. S2 would require b picked before c, contradicting S1 on
   bc. S3 forbids the adjacency of b and c. The solver rejects triangles
   and can therefore exploit triangle-freeness below.
2. **State.** Two masks encode unseen and open vertices. All other vertices
   have been picked. For each v, `need[v]` contains vertices still required
   to be picked before v. It combines open neighbours created after v (S1)
   with pending S2 requirements. The latter relate two distinct neighbours
   of a common vertex and hence are nonedges. Consequently
   `need[v] & adj[v]` is exactly the open upper set of v. Rows for unseen or
   picked vertices are zero. No picked vertex has an unseen neighbour.
   These masks determine every future test without the full creation order.
3. **Picks.** A vertex can be picked when it is open, all its neighbours
   have been created and its need row is empty. This enforces S1 and all
   pending S2 constraints. Picking removes the vertex from every need row.
   Every such pick can be moved to the present in any completion of this
   prefix. There is no outstanding predecessor and the vertex has no future
   neighbour. Moving its pick earlier can only remove open uppers at later
   creations or satisfy pick requirements earlier. Removing an upper
   preserves the S3 distinctness test. No immediate sink pair is split.
   Hence the solver takes all ready picks, repeating until none remain.
   If no vertex is unseen, success now requires the open set to be empty.
4. **Creations.** For each open u with multiple open uppers, or one upper
   that itself has an open upper, the solver blocks every unseen neighbour
   of u. Both S2 and S3 fail there. For each remaining candidate y the
   solver knows every earlier neighbour is open, by the pick rule. An
   ordinary creation adds y to those neighbours' need rows and puts all
   their previous open uppers in the need row of y. This is exactly S1
   plus the pick inequalities of S2. Repeated requirements coalesce.
5. **Immediate sinks.** A remaining candidate with all its neighbours
   created and no repeated upper across those neighbours meets S3. An
   upper cannot be adjacent to y, by triangle-freeness. The solver may
   take any one such pair immediately and skip the other alternatives.
   Indeed, in a completion remove both later occurrences of y and insert
   its creation and pick together now. Every neighbour of y is already
   open, so S1 holds. The pair meets S3 now regardless of the original
   mode of creation. No earlier pending condition involves the still
   unseen y. No other future creation is adjacent to y, and during the
   remaining suffix its absence from open sets only removes possible
   obstructions. All other immediate pairs stay consecutive. This proves
   the exchange even when the original completion used S2 at y.
6. **Exhaustion and memoisation.** Once no eager move exists, the next
   event in a completion must be one of the ordinary creations tried by
   the search. Each branch consumes events. Failed states enter a direct
   mapped table with 2^18 entries. A hit requires both the current graph
   generation and byte-for-byte equality of the entire state. Collisions
   evict entries and can only cause recomputation. Generation wrap clears
   the table. There is no search cutoff. By the exchanges and exhaustive
   branching, failure at the root means no schedule with sinks exists.

## Validation (summary)

- On all 1 252 graphs with at most 7 vertices and on all 14 651 triangle-free graphs with at most
  10 vertices the verdicts of `sinkc` (word or `NONE`) agree, graph by graph, with those of the
  Python search `sinks.py search`, which was written independently and before it.
- 11 vertices: `NONE` exactly for the Grötzsch graph and And(4). 12 vertices: `NONE` exactly for
  the 35 graphs marked `cover` or `noncover` in `data/no_schedule_12.txt`.
- 13 vertices: `NONE` for 1 815 of the 20 797 002 triangle-free graphs; these are exactly the
  graphs on which the orientation search `orientc.c` answers `bad`.
- All words pass the literal checkers (`checkc.c`; for the 10 191 509 words of the two-connected
  graphs with 13 vertices also `sinks.py check`).
