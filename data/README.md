# Data

Output of the programs in `../scripts/`, stored so that the computer-assisted statements of
[`../PROOF.md`](../PROOF.md) (Facts 9.4, 9.9, 9.10, 9.16 and 10.7, Theorems 11.1 and 11.2, the
tables of §11) can be checked without repeating the searches. Graphs are given in graph6 format,
as produced by `geng` from nauty.

| File | Content | Used for |
| --- | --- | --- |
| `schedules_n01-10.txt` | a schedule for each of the 14 651 triangle-free graphs with at most 10 vertices (with three header lines) | Fact 9.4(a) |
| `schedules_n11.txt.gz` | 105 071 lines, one per triangle-free graph with 11 vertices: a schedule, or `NONE` (2 lines) | Fact 9.4(b) |
| `schedules_n12.txt.gz` | 1 262 180 lines, one per triangle-free graph with 12 vertices: a schedule, or `NONE` (37 lines) | Fact 9.4(c) |
| `no_schedule_11.txt`, `no_schedule_12.txt` | the 2 and the 37 graphs without a schedule, classified by `orientations.py classify` | Theorem 11.1 |
| `sink_schedules_12.txt` | a schedule with sinks for each of the two graphs marked `good` in `no_schedule_12.txt` | Fact 9.9 |
| `no_sink_schedule_13.txt` | the 1 815 triangle-free graphs with 13 vertices without a schedule with sinks, classified | Fact 9.10, Theorem 11.1 |
| `minimal_obstructions.txt` | the 40 minimal graphs without a Hasse orientation without triple diamond (3, 11, 12 and 13 vertices) | Theorem 11.1(iv), Corollary H |
| `census_14_parts.txt` | the numbers of the census of the 263 036 202 two-connected triangle-free graphs with 14 vertices for each of its 512 parts: graphs, graphs without a Hasse orientation without triple diamond, graphs with a schedule with sinks that the checker accepted, graphs with neither | Fact 9.16(a) |
| `no_orientation_14.g6.gz` | the 121 254 two-connected triangle-free graphs with 14 vertices without a Hasse orientation without triple diamond (graph6, sorted) | Fact 9.16(b), Theorem 11.2 |
| `critical_14.txt` | the 4 290 of these graphs none of whose vertex-deleted subgraphs is one of the 1 815 graphs of `no_sink_schedule_13.txt`, classified, and marked `minimal` (153) or `not minimal` with an edge whose deletion leaves a graph without such an orientation | Fact 9.16(b), Theorem 11.2(b) |
| `minimal_obstructions_14.txt` | the 153 minimal graphs with 14 vertices without a Hasse orientation without triple diamond | Theorem 11.2(b), Corollary H |
| `couplings_14.txt` | the 769 two-connected triangle-free graphs with 14 vertices that have a Hasse orientation without triple diamond and no schedule with sinks: a schedule with sinks and couplings for 758 of them, `NONE` for 11 | Fact 9.16(c), Theorem 11.2 |
| `open_14.txt` | these 11 graphs, with their numbers of edges and of Hasse orientations without triple diamond, and an admissible order for each | Fact 9.16(c), Fact 10.7, Theorem 11.2 |
| `no_transversal_n07-09.txt` | the 1, 24 and 1 263 K₄-free graphs with 7, 8, 9 vertices in which no independent set meets all triangles (reformatted output of `transversals.py minimal`) | table of §11 |
| `no_transversal_n10.txt.gz` | the 107 522 such graphs with 10 vertices | table of §11 |
| `minimal_no_transversal.txt` | the 1 + 5 + 21 + 133 graphs with 7, …, 10 vertices that are minimal with this property | §11 |

The sequences for the graphs with 13 vertices (20 795 187 of them) and the schedules with sinks for
the graphs with 14 vertices (262 914 179) are not stored; see "13 vertices" and "14 vertices" below
for the commands that produce and check them.

## Format of a schedule

A line is `<graph6> <word>`. The vertices are numbered 0, 1, … in the order of the graph6 string and
written as digits in base 36. In the word every vertex occurs twice: the first occurrence is its
*creation*, the second its *pick* (PROOF.md §9). Example: the line `GhdHKc 0361224551477036` is the
schedule `c0 c3 c6 c1 c2 p2 c4 c5 p5 p1 p4 c7 p7 p0 p3 p6` of the Wagner graph given in PROOF.md.
Schedules with sinks, and schedules with sinks and couplings, are written in the same way. The C
programs `sinkc`, `sinkplain` and `couplec` write the digits in base 16; as their graphs have at
most 16 vertices, these are the same words.

## Checking the stored schedules

The function `check_schedule` of `scripts/schedules.py` is a direct transcription of conditions (S1)
and (S2) and shares no code with the search. The function `check` of `scripts/sinks.py` does the
same for (S1), (S2), (S3).

```bash
python3 scripts/schedules.py check < data/schedules_n01-10.txt
#   lines: 14651   valid schedules: 14651   lines marked NONE: 0   invalid: 0
gunzip -c data/schedules_n11.txt.gz | python3 scripts/schedules.py check
#   lines: 105071   valid schedules: 105069   lines marked NONE: 2   invalid: 0
gunzip -c data/schedules_n12.txt.gz | python3 scripts/schedules.py check      # about a minute
#   lines: 1262180   valid schedules: 1262143   lines marked NONE: 37   invalid: 0
python3 scripts/sinks.py check < data/sink_schedules_12.txt
#   lines: 2   valid schedules with sinks: 2   lines marked NONE: 0   invalid: 0
python3 scripts/sinks.py examples       # the two sequences printed in PROOF.md, Fact 9.9
```

That every triangle-free graph occurs exactly once can be checked with nauty: the graphs of a file
are pairwise non-isomorphic (`shortg` removes isomorphic copies), they have no triangles
(`pickg -T0` keeps the graphs with 0 triangles), and their number is the number of triangle-free
graphs (`geng -t`). For 11 vertices:

```bash
gunzip -c data/schedules_n11.txt.gz | cut -d' ' -f1 | shortg -q | wc -l       # 105071
gunzip -c data/schedules_n11.txt.gz | cut -d' ' -f1 | pickg -q -T0 | wc -l    # 105071
geng -q -t 11 | wc -l                                                         # 105071
```

and in the same way for 12 vertices (1262180 three times; a few seconds each) and, after
`grep -v '^#'`, for `schedules_n01-10.txt` (14651 = 1 + 2 + 3 + 7 + 14 + 38 + 107 + 410 + 1897 +
12172).

## The graphs without a schedule (with sinks)

The lines marked `NONE` in the files of schedules say that the *search* found no schedule. The note
does not use this. For the two graphs called `good` in `no_schedule_12.txt` it uses the schedules
with sinks of `sink_schedules_12.txt`. For all other graphs in `no_schedule_11.txt`,
`no_schedule_12.txt` and `no_sink_schedule_13.txt` it uses that they have no Hasse orientation
without triple diamond (so that they are not ω-forced under CH, and have no schedule with sinks by
Proposition 9.8(b)). This is recomputed by

```bash
grep -v '^#' data/no_schedule_12.txt | cut -d' ' -f1 | python3 scripts/orientations.py classify
#   2 good, 11 cover, 24 noncover
grep -v '^#' data/no_sink_schedule_13.txt | cut -d' ' -f1 | python3 scripts/orientations.py classify
#   0 good, 710 cover, 1105 noncover          (about ten minutes)
```

or, in less than a second, by the C program, which shares no code with the Python one:

```bash
cc -O2 -o orientc scripts/orientc.c
grep -v '^#' data/no_sink_schedule_13.txt | cut -d' ' -f1 | ./orientc -c | cut -d' ' -f2 | sort | uniq -c
```

The minimal obstructions (Theorem 11.1(iv)):

```bash
grep -v '^#' data/minimal_obstructions.txt | python3 scripts/orientations.py minimal
#   # good: 0  minimal: 40  not minimal: 0
grep -v '^#' data/no_sink_schedule_13.txt | cut -d' ' -f1 | ./orientc -m | grep -c ' minimal'   # 34
```

## 13 vertices

```bash
cc -O2 -o sinkc scripts/sinkc.c ; cc -O2 -o checkc scripts/checkc.c ; cc -O2 -o orientc scripts/orientc.c

# Fact 9.10(a): search, and literal check of every sequence found.  checkc compares its input, line
# by line, with the graphs of a second run of geng, checks every word against (S1), (S2), (S3) and
# prints the graphs marked NONE.  Between eight minutes and a quarter of an hour, depending on
# the machine (bash or zsh).
geng -q -t 13 | ./sinkc | ./checkc <(geng -q -t 13) > none13.g6
#   lines 20797002 valid 20795187 none 1815 words_using_sinks 2663920        (on stderr)

# the same 1 815 graphs, by the orientation search (about six minutes):
geng -q -t 13 | ./orientc | grep ' bad' | cut -d' ' -f1 > bad13.g6
labelg -q none13.g6 | sort > a ; labelg -q bad13.g6 | sort > b ; cmp a b

# the two-connected graphs only: geng -q -t -C 13   (10 193 061 graphs, 1 552 without)
```

`python3 scripts/sinks.py check` reads the output of `sinkc` as well and is an independent (slow)
alternative to `checkc`; `checkc -t` prints one verdict per line, which was used to compare the two
checkers on valid and on deliberately corrupted sequences.

## 14 vertices

The census of Fact 9.16 runs over the 263 036 202 two-connected triangle-free graphs with 14
vertices (`geng -t -C 14`), in 512 parts. For each part, `orientc -f` writes the graphs without a
Hasse orientation without triple diamond to a file and passes the others on to `sinkc`; `checkc`
compares the result, line by line, with a second run of `geng` and `orientc`, checks every word
against (S1), (S2), (S3) and prints the graphs marked NONE. About three hours on eight cores.

```bash
cc -O2 -o sinkc scripts/sinkc.c ; cc -O2 -o checkc scripts/checkc.c ; cc -O2 -o orientc scripts/orientc.c
for i in $(seq 0 511); do
  geng -q -t -C 14 $i/512 | ./orientc -f bad_$i.g6 | ./sinkc \
    | ./checkc <(geng -q -t -C 14 $i/512 | ./orientc -f /dev/null) > undecided_$i.g6 2> check_$i.log
done
cat bad_*.g6 | LC_ALL=C sort > bad14.g6    # 121254 lines = no_orientation_14.g6.gz
cat undecided_*.g6 | wc -l                 # 769: the graphs of couplings_14.txt
cat check_*.log                            # "lines ... valid ... none ...": 262914948 lines in all,
                                           # 262914179 valid words, 769 none
```

The 262 914 179 sequences are not stored. That each of these graphs has a schedule with sinks
rests on this run, in which `checkc` accepted a sequence for every graph that `orientc` passed on
and `sinkc` did not mark NONE, and on `geng` producing all the graphs. Two things help to audit it
without repeating all of it. The total, 263 036 202, is the number of two-connected triangle-free
graphs with 14 vertices in the sequence [A345246](https://oeis.org/A345246) of the OEIS (and
10 193 061, the number for 13 vertices, is its previous term; the numbers 105 071, 1 262 180 and
20 797 002 of all triangle-free graphs with 11, 12 and 13 vertices are terms of
[A006785](https://oeis.org/A006785)). The sequence A345246 was contributed by the author of
`geng`, so this is a check of our run and not an independent count of the graphs. And
`census_14_parts.txt` gives the numbers of our run for each part, so that single parts can be
repeated and compared. A part takes between less than a second and about eight minutes,
depending on the number of its graphs (the second column of the file). Two of the referees
repeated 15 parts between them: part 43 (`review/REPORT_J.md`) and 14 others, among them the
largest one, part 511 (`review/REPORT_M.md`). For example, for part 43 (about three minutes):

```bash
i=43
geng -q -t -C 14 $i/512 | ./orientc -f bad_$i.g6 | ./sinkc \
  | ./checkc <(geng -q -t -C 14 $i/512 | ./orientc -f /dev/null) > undecided_$i.g6
#   lines 475006 valid 475004 none 2 ...                    (on stderr)
wc -l < bad_$i.g6                          # 131
grep '^43 ' data/census_14_parts.txt       # 43 475137 131 475004 2 101097
```

The 121 254 graphs without a Hasse orientation without triple diamond (Fact 9.16(b)). The first
command redoes the search in C (about a minute and a half); the second one shows that 116 964 of the graphs
contain one of the 1 815 graphs with 13 vertices, which were examined by three programs, and
prints the other 4 290 (the first column of `critical_14.txt`; needs `labelg` from nauty); the
third one examines these 4 290 with the Python program, which shares no code with `orientc.c`
(about two hours of CPU time; it also prints the verdicts `minimal` / `not minimal`).

```bash
gunzip -c data/no_orientation_14.g6.gz | ./orientc -c | cut -d' ' -f2 | sort | uniq -c
#   58840 cover, 62414 noncover
gunzip -c data/no_orientation_14.g6.gz | python3 scripts/critical.py data/no_sink_schedule_13.txt > critical14.g6
#   graphs: 121254   reference list: 1815   with a vertex-deleted subgraph in the list: 116964   printed: 4290
python3 scripts/orientations.py minimal < critical14.g6
#   # good: 0  minimal: 153  not minimal: 4137
grep -v '^#' data/minimal_obstructions_14.txt | python3 scripts/orientations.py minimal
#   # good: 0  minimal: 153  not minimal: 0
```

The 769 graphs of Fact 9.16(c). The sequences of `couplings_14.txt` were found by `couplec`
(six or seven minutes for the 769 graphs on one core, and up to 3.4 GB of memory); the checker
`couplings.py` is a transcription of the definition that shares nothing with it. The times given
below were measured on a laptop of 2026.

```bash
python3 scripts/couplings.py check < data/couplings_14.txt
#   lines: 769   valid: 758   of these with a coupling: 758   lines marked NONE: 11   invalid: 0
python3 scripts/admissible.py creation < data/couplings_14.txt    # Proposition 10.6(c) on the data
#   lines: 769   admissible: 758   skipped: 11   not admissible: 0
python3 scripts/admissible.py check < data/open_14.txt            # the 11 open graphs
#   lines: 11   admissible: 11   skipped: 0   not admissible: 0

cc -O2 -o couplec scripts/couplec.c ; cc -O2 -o sinkplain scripts/sinkplain.c ; cc -O2 -o admissible scripts/admissible.c
grep -v '^#' data/couplings_14.txt | cut -d' ' -f1 > g769.g6
./couplec < g769.g6 > couplings.out       # redo the search: 758 words, 11 NONE (6 to 7 minutes)
grep -v '^#' data/couplings_14.txt | cmp - couplings.out    # the same lines as in the data file
./couplec -s < g769.g6 | grep -c NONE     # 769: no schedule with sinks (12 to 25 minutes)
./sinkplain < g769.g6 | grep -c NONE      # 769, by a second program (about 5 minutes)
python3 scripts/orientations.py linked < g769.g6   # Proposition 9.11: 753 of the 769 (7 minutes)
grep -v '^#' data/open_14.txt | cut -d' ' -f1 | ./admissible -a   # orientations of the 11 graphs
```

A second exhaustive search for schedules with sinks and couplings, written by one of the referees
without reading `couplec.c`, is in `review/referee_K/ksearch.c`; it marks the same 11 graphs NONE
(about 8 minutes; the commands are in `review/referee_K/reproduce.sh`).

As a test of `couplec`, in accordance with Proposition 9.15(b) it finds no sequence for any of the
1 852 triangle-free graphs with at most 13 vertices without a Hasse orientation without triple
diamond: the 2 + 35 + 1 815 graphs of `no_schedule_11.txt`, `no_schedule_12.txt` and
`no_sink_schedule_13.txt`. The second of these files also contains the two graphs marked `good`,
which have a schedule with sinks; the command below leaves them out. The search takes about 50
minutes of processor time (we ran it on four pieces of the file at the same time, in a quarter of
an hour, with 1.7 GB of memory for each piece).

```bash
grep -h -v -e '^#' -e ' good ' data/no_schedule_11.txt data/no_schedule_12.txt \
    data/no_sink_schedule_13.txt | cut -d' ' -f1 > bad13.g6
wc -l < bad13.g6                          # 1852
./couplec < bad13.g6 | grep -c NONE       # 1852: no sequence for any of them
```

The graphs with 15 vertices of Fact 10.7. `extend.py` adds to each graph of its input a new vertex
adjacent to an independent set with at least two vertices, in all possible ways; the copies are
removed with `labelg`, and `admissible` looks for an admissible order of each graph.

```bash
python3 scripts/extend.py < g769.g6 | labelg -q | LC_ALL=C sort -u > ext15.g6
wc -l < ext15.g6                                    # 173190 (from 206711 lines before sorting)
./admissible < ext15.g6 > ext15.out                 # about half a minute
cut -d' ' -f2 ext15.out | sort | uniq -c            # 128015 admissible, 45175 bad, no NONE
python3 scripts/admissible.py check < ext15.out     # the 128 015 orders, against (L1) and (L2)
#   lines: 173190   admissible: 128015   skipped: 45175   not admissible: 0
```

Here `bad` means that the graph has no Hasse orientation without triple diamond, and `NONE` would
mean that it has one but no admissible order.

How the two short lists for 14 vertices were made. `open_14.txt` has one line for each of the 11
lines marked `NONE` in `couplings_14.txt`: the graph, its number of edges, its number of Hasse
orientations without triple diamond (the first number printed by `./admissible -a`; the second,
the number of those that have an admissible linear extension, is the same for these graphs), and
the order printed by `./admissible`:

```bash
grep ' NONE$' data/couplings_14.txt | cut -d' ' -f1 | ./admissible   # <graph6> admissible 1 <order>
```

`minimal_obstructions_14.txt` has one line for each of the 153 lines of `critical_14.txt` marked
`minimal`: the graph, its numbers of vertices and edges, its chromatic number, and its type as in
`critical_14.txt`. The chromatic numbers were computed by a few lines of Python that are not in
this repository; `review/referee_K/kmisc.py min14cols` computes all the columns again, with the
programs of that referee, and compares them with the file.

## Regenerating the other files

```bash
for n in 1 2 3 4 5 6 7 8 9 10; do geng -q -t $n | python3 scripts/schedules.py search --compact; done
geng -q -t 11 | python3 scripts/schedules.py search --compact      # about a minute
geng -q -t 12 | python3 scripts/schedules.py search --compact      # about two CPU hours; split with `geng -t 12 i/8`
for n in 7 8 9; do geng -q -k $n | python3 scripts/transversals.py minimal; done
geng -q -k 10 | python3 scripts/transversals.py                    # about seven minutes; split with `geng -k 10 i/7`
```

The files of schedules and of graphs without independent transversal were produced in this way on
25 December 2026, the files on schedules with sinks, 13 and 14 vertices and minimal obstructions on
26 December 2026. Those for 11 and 12 vertices and for the K₄-free graphs with 10 vertices were
computed in several parts and concatenated, so the order of their lines differs from that of a
single `geng` run. `schedules_n01-10.txt` has three header lines, and `no_transversal_n07-09.txt`
was reformatted (a header per number of vertices, no `without:` prefix). For 10 vertices the tags
`edge-minimal` and `isolated vertices` of `no_transversal_n10.txt.gz` come from a second pass,
`python3 scripts/transversals.py minimal`, over the 107 522 graphs reported by the first.
`minimal_no_transversal.txt` lists the graphs tagged `edge-minimal` and without isolated vertices.
