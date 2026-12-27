# Referee report M: confirmation pass on the revision made after referees K and L

Scope: every hunk of the differences between the texts that K and L read and the current files, and
every file that is new since then. Line numbers are those of the current `PROOF.md` (2 481 lines),
`README.md` and `data/README.md`. All programs were run in a copy of the repository on a laptop
with an Apple M1 Pro processor (8 cores), at most three processes at a time. `review/REVIEW.md` and
this report itself were declared out of scope and are not assessed.

Overall: I found no error in a theorem, a proof, a count or a data file. The objections below
concern incomplete explanations, wrong running times and wording.

## 1. Objections

1. **MINOR. `PROOF.md` l. 2308–2317 ("What part (a) rests on").**
   The paragraph says what Theorem 11.2(a) depends on (completeness of `geng`; the census having
   been run as described; the correctness of the 121 254 negative answers), and adds that the
   statements about 14 vertices in Fact 10.7 and Corollary 11.3(b) depend on the same three things.
   It does not mention Theorem 11.2(b), the table before the proof, or (ii) ⇔ (iii) of
   Corollary H for 14 vertices. These depend on the same things: a graph without a Hasse
   orientation without triple diamond that `geng` did not produce, or that was lost in the run,
   would be missing from the 121 254 graphs, and a minimal one would be missing from the list of
   153. A reader of a paragraph with this title will conclude that (b) is free of these assumptions.
   *Repair:* call the paragraph "What parts (a) and (b) rest on" and add: "Part (b), the numbers in
   the table and the equivalence (ii) ⇔ (iii) of Corollary H for 14 vertices depend on them too: a
   bad graph missing from the census would be missing from the list of the 153."

2. **MINOR. `data/README.md` l. 167–168: wrong running time.**
   "The first command redoes the search in C (a few seconds)". The command
   `gunzip -c data/no_orientation_14.g6.gz | ./orientc -c | …` took 95 s of CPU time, in each of two
   runs. Its output is as stated (58 840 cover, 62 414 noncover). The times of the other long commands
   for the 769 graphs agree with the text (see section 3), so this is not a matter of the machine. *Repair:* "about a
   minute and a half".

3. **MINOR. `data/README.md` l. 155: "a part takes two or three minutes".**
   This is at best an average. By `data/census_14_parts.txt` the parts have between 230 and
   3 938 731 graphs, and about half of them have fewer than 204 000. I measured between less than
   1 s and 10 s for twelve small parts, 67 s for part 134 (343 512 graphs) and 8 min 3 s for part
   511, the largest. Someone who repeats part 511 will think that something is wrong.
   *Repair:* "a part takes between less than a second and about eight minutes, depending on the
   number of its graphs (second column)".

4. **MINOR. `scripts/sinkc_notes.md` l. 8–13: out of date.**
   "What depends on this argument: nothing in PROOF.md … for the graphs on which `sinkc` prints
   `NONE` the note does not use the search". This was true up to 13 vertices. Since Fact 9.16 the
   note does state a negative result found by `sinkc`, namely that 769 graphs that *do* have a Hasse
   orientation without triple diamond have no schedule with sinks (Fact 9.16(c), the exact number in
   Fact 9.16(a), and "758 further ones" in Theorem F). `PROOF.md` l. 1912–1914 names `sinkc.c` as
   one of the three programs on which it rests. *Repair:* restrict the sentence to at most 13
   vertices and add: "For the 769 graphs of Fact 9.16(c) the answer `NONE` is used; it was confirmed
   by `sinkplain.c`, by `couplec.c -s` and by a referee's program. No partition relation depends on
   it."

5. **MINOR. `data/README.md` l. 212–215 (test of `couplec` on 1 852 graphs): no command, no time, and
   the files named do not contain exactly these graphs.**
   `no_schedule_12.txt` has 37 graphs, not 35. The two marked `good` have a schedule with sinks, and
   `couplec` does find a sequence for them. So a reader who feeds the three files to `couplec` gets
   1 854 graphs and two sequences, which seems to contradict the text. Moreover the run is long: I
   stopped it after 20 minutes, and a sample of 61 of the 1 815 graphs with 13 vertices took 84 s,
   which suggests about 40 minutes in all. (These 61 graphs, and the 2 + 35 graphs with 11 and 12
   vertices, were all marked `NONE`.)
   *Repair:* give the command, with `grep -v good` for the file with 12 vertices, and the time.

6. **TYPO. `README.md` l. 375–378 against `LICENSE`.**
   The logs of referee J are now mentioned, but the two texts still differ: `README.md` puts all of
   `lean/` and `scripts/` under Apache 2.0, while `LICENSE` puts `lean/README.md` and
   `scripts/sinkc_notes.md` under CC BY 4.0. *Repair:* in `README.md` write "Code (the programs in
   `lean/`, `scripts/`, …)" and add the two files to the first list, or say that `LICENSE` is
   decisive.

7. **TYPO. `PROOF.md` l. 1391–1392 against `data/README.md` l. 112.**
   The first says that the commands regenerate and check the sequences for 13 vertices "in a few
   minutes", the second "about a quarter of an hour on one core". The second is right: three slices
   with 638 331 of the 20 797 002 graphs took 26 s, which gives about 14 minutes. *Repair:* "in about
   a quarter of an hour".

8. **TYPO. `PROOF.md` l. 32–33 against `README.md` l. 369–370.**
   The Disclosure says that the second AI system "ran the search on the graphs with 13 vertices";
   the README says "the first run of the search on the two-connected graphs with 13 vertices".
   *Repair:* use the more precise wording of the README in both places.

9. **TYPO. `PROOF.md` l. 157–159 (Corollary H).**
   "(ii) ⇒ (i) rests on Theorem F and on computer searches, and so does (ii) ⇔ (iii)." The second
   equivalence does not use Theorem F; it uses the searches and Lemma 10.5 (and Proposition 9.8(b)).
   *Repair:* "(ii) ⇒ (i) rests on Theorem F and on computer searches, and (ii) ⇔ (iii) on computer
   searches."

10. **TYPO. Sorting order: `scripts/extend.py`, docstring, and `data/README.md` l. 141.**
    The docstring recommends `labelg -q | sort -u`, the README files the safer
    `labelg -q | LC_ALL=C sort -u`. (On my machine the result is 173 190 lines in three different
    locales.) And `cat bad_*.g6 | sort > bad14.g6   # … = no_orientation_14.g6.gz` holds only in the
    C locale; with `en_US.UTF-8` the same lines come out in a different order and `cmp` fails.
    *Repair:* `LC_ALL=C` in both places.

11. **TYPO. `README.md` l. 346–348 and `data/README.md` l. 150–154.**
    The agreement with A345246 is offered as support for the completeness of the census without the
    qualification that `PROOF.md` l. 1886–1887 gives (the sequence was contributed by the author of
    `geng`, so it is not an independent count). *Repair:* repeat the half-sentence.

12. **TYPO. Ragged source lines.** The four places named in L9 have been reflowed, but others remain:
    l. 166 (only "3 005 078"), 271 (140 characters), 299, 307 and 1380. Not visible in rendered
    Markdown.

*Suggestion, not counted as an objection.* "One of the referees repeated one of the parts" (`PROOF.md`
l. 1890–1891, `README.md` l. 349–350, `data/README.md` l. 156) can now be extended: I repeated 14 other
parts, with 4 311 018 graphs in all (section 3), among them the largest part.

## 2. Status of L1–L9 and K1–K8

| # | Status | Why |
|---|---|---|
| L1 | resolved | l. 2380–2391 states the four properties, the three implications with the hypothesis Con(ZFC) where it is needed, and the equivalence for at most 13 vertices, and for 14 vertices outside the eleven graphs. I checked each implication. |
| L2 | resolved | l. 240–245 and 2021–2025 agree with §§2, 3 and 4 of the TeX source of [CGW]. |
| L3 | resolved | l. 1394–1400: two programs for the division into 1 105 and 710, a referee's program only for the absence of the orientation. |
| L4 | not assessed | concerns `review/REVIEW.md`, which was out of scope. |
| L5 | resolved | `README.md` l. 361–371 now names the authors of the referees' programs. |
| L6 | partly | the logs were added; see objection 6 for what still differs. |
| L7 | not assessed | concerns `review/REVIEW.md`. The corresponding list in `PROOF.md` ("Prior work", l. 196–202) now includes Theorem 11.2. |
| L8 | resolved | the six-vertex argument (l. 1425–1450) is now complete and correct. |
| L9 | resolved | for the places named; see objection 12 for others. |
| K1 | resolved | `scripts/sinkplain.c` is in the repository, compiles, and marks all 769 graphs `NONE`. |
| K2 | resolved | Proposition 9.15 (l. 1838) now has the missing condition of distinctness. |
| K3 | resolved | the proof of Theorem 11.2(c) now names the command, and the command prints the stated numbers. |
| K4 | resolved | l. 1880–1891 says what must be trusted, and `data/census_14_parts.txt` makes single parts repeatable. Objections 1 and 3 are leftovers. |
| K5 | resolved | l. 1909–1924 names the programs for each negative statement. |
| K6 | resolved | the new material is documented and the commands work. Objections 2, 3 and 5 are about times and one missing command. |
| K7 | resolved | the self-test covers the And(4) sequence with and without (C), both halves of (e), and the end of liveness. The remaining boundary case (condition (C) at the pick of w itself) cannot be isolated by a test, because a neighbour x of w would already violate (b). |
| K8 | resolved | the four remarks (l. 1489–1496) settle the ambiguities, are true, and describe what `couplings.py` does. |

## 3. What I verified, and how

**Text.** I read all hunks, the new files, and the passages they refer to: `PROOF.md` l. 1–330 and
900–2481, `README.md`, `data/README.md`, `LICENSE`, `NOTICE`. A script found no reference to an
undefined numbered statement of the note, and every file named in the three texts exists.

**The definition of couplings and its checker.**
`python3 scripts/couplings.py selftest` passes. I wrote a second checker from the definition alone,
which simulates the sequence event by event, and compared verdict, couplings and sinks with those of
`couplings.py`, with and without (C):

- 240 000 random sequences (35 229 valid) and 92 476 mutations of the 758 stored sequences,
  including added and deleted edges (13 411 valid, 13 270 of them with a coupling);
- 400 000 sequences generated so that couplings are frequent; every condition (C), (a), (b), (c),
  (d), (e) was the reason for a rejection at least 28 times, and valid sequences had up to five
  couplings.

There was no disagreement. The And(4) sequence of l. 1831 is rejected only by (C), and the two
sequences for (e) in the self-test only by (e).

**The 769 graphs and the 11 graphs.**

| Command | Result | Time |
|---|---|---|
| `couplings.py check < data/couplings_14.txt` | 769 lines, 758 valid, all 758 with a coupling, 11 `NONE`, 0 invalid | short |
| `couplec` on the 769 | output identical to `data/couplings_14.txt` | 6 min 7 s, 3.36 GB |
| `sinkc` on the 769 | 769 `NONE` | short |
| `sinkplain` on the 769 | 769 `NONE` | 4 min 3 s |
| `orientations.py linked` on the 769 | 753 | 6 min 40 s |
| `review/referee_K/korient -L` on the 769 | 753 / 12 / 4; between 2 and 24 orientations per graph | 2 s |
| `admissible.py selftest`, `creation`, `check` | passed; 758 admissible and 11 skipped; 11 admissible | short |
| `admissible -a` on the 11, and `grep NONE … \| ./admissible` | the numbers (2 to 18) and orders of `data/open_14.txt` | short |

**Fact 10.7.** `extend.py` prints 206 711 lines, 173 190 after removing isomorphic copies;
`admissible`: 128 015 admissible, 45 175 bad, no `NONE` (about half a minute, as stated);
`admissible.py check` accepts the 128 015 orders. An enumeration of my own over tables of vertex
subsets gives the same set of 206 711 graphs. The one-line command in `README.md` works as printed.

**The census.** `data/census_14_parts.txt` has the 512 parts 0–511; in every row the number of graphs
is the sum of bad, valid and none, and the columns add up to 263 036 202, 121 254, 262 914 179 and
769. The row for part 43 agrees with `review/REPORT_J.md`. I repeated 14 parts with the commands of
`data/README.md`; all numbers agree with the rows of the file:

| Part | graphs | bad | valid | none | with sinks | time |
|---|---|---|---|---|---|---|
| 134 | 343 512 | 935 | 342 570 | 7 | 51 805 | 67 s |
| 511 | 3 938 731 | 206 | 3 938 520 | 5 | 867 289 | 483 s |
| 55, 77, 89, 184, 240, 256, 325, 334, 349, 359, 362, 363 | 28 775 in all | 232 | 28 541 | 2 | as in the file | 0–10 s each |

All bad graphs of these parts are in `data/no_orientation_14.g6.gz`, and the 14 undecided graphs are
among the 769.

**The 121 254 graphs and the 153 minimal ones.** `orientc -c`: 58 840 cover, 62 414 noncover.
`critical.py`: 116 964 and 4 290, the same graphs as in `data/critical_14.txt` (31 s).
`review/referee_K/korient`: no orientation for any of the 121 254, 62 414 not cover graphs, the same
4 290 graphs without an isomorphism test, and the same 153 minimal graphs among them.
`orientations.py minimal` on the 153: 153 minimal (161 s). `kmisc.py min14cols`: 153 rows, 0
mismatches, 153 isomorphism classes.

**At most 13 vertices.** `orientc -c` on the 1 815: 710 cover, 1 105 noncover, and the same with
`korient`; `orientc -m`: 34 minimal; 1 552 of the 1 815 are two-connected. Three slices of
the 13-vertex computation (`geng -t 13 r/64`, r = 3, 17, 40; 638 331 graphs): `sinkc` with `checkc`
and, separately, `orientc` leave the same 25, 61 and 39 graphs. `schedules.py check`: 14 651 graphs
with at most 10 vertices, and 105 069 with 11 vertices with 2 `NONE`. `orientations.py examples` and
`classify`, `sinks.py examples` and `check`, and `geng -k 8 | transversals.py minimal` (6 431 graphs,
24 without) print what is stated.

**Referee K's programs.** I ran `review/referee_K/reproduce.sh` without the commands marked as long
and those that depend on them (the commands of V1, V2, V4, V9, V10, V12 and V13, and parts of V3, V5,
V7 and V11). All outputs agree with the comments in the script.

**Literature and OEIS.** A345246: a(13) = 10 193 061, a(14) = 263 036 202, contributed by the author
of `geng`. A006785: a(11) = 105 071, a(12) = 1 262 180, a(13) = 20 797 002. `geng -u -t 13` and
`geng -u -t -C 13` give the same numbers for 13 vertices. The descriptions of [CGW] (arXiv:1801.00238)
were compared with the TeX source: §2 uses a scale, §4 an unbounded family and a stick sequence, and
§3 has the conditions and the reference to Todorčević's argument as described.

## 4. Not checked

- The whole census of 14 vertices, and the count of `geng -u -t -C 14`; only 14 of the 512 parts.
- The whole computation for 13 vertices (only three slices of 64).
- `couplec -s` on the 769 graphs, `ksearch`, and referee J's programs `sat.cpp` and `cycles.cpp`; for
  these I rely on the reports J and K.
- `orientations.py minimal` on the 4 290 graphs (two hours); the same result was obtained with
  `korient -m`.
- `couplec` on all of the 1 852 graphs (only the 37 + 61 graphs of objection 5).
- `schedules.py selftest`, the check of the stored schedules for 12 vertices, and
  `seven_vertices.py` (numpy was not installed); these are unchanged since earlier rounds.
- The Lean files.
- The proofs that did not change since the previous reports: I read those of §§9–11 but did not
  verify them line by line; I did not read §§3–8 (l. 331–899).
- The attributions to [EH71], [HHKK1], [BH87] and [Ba89].
- `review/REVIEW.md`, and hence L4 and L7.

FATAL 0, MAJOR 0, MINOR 5, TYPO 7
