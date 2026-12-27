# REPORT_K: referee K, computational part of §§9–11 (couplings, admissible orders, 14 vertices)

Repository refereed (read-only): `work/e597/stage597/`. All my files are in `work/e597/ronda5/K/`.
Short version: I found **no counterexample and no wrong count**. Every computational claim I could
re-run came out exactly as stated. The objections are about reproducibility (a program the text
cites is missing), a few places where the text says more than the programs establish, one false
literal statement (a missing distinctness hypothesis), and documentation.

## (1) Objections

**1. MAJOR — PROOF.md l. 1869 (Fact 9.16(c)) and README.md l. 258: `scripts/sinkplain.c` is missing.**
The text says three programs (`sinkc.c`, `sinkplain.c`, `couplec -s`) agree that the 769 graphs have
no schedule with sinks. `scripts/` has no `sinkplain.c`, so a reader can re-run only two of the
three. *Repair:* add the file, or cite only the programs that are actually shipped. (My own
`ksearch -s` plus Prop. 9.11 replaces the third witness; see V7.)

**2. MINOR — l. 1810–1813 (Prop. 9.15(b)): the displayed statement is false as written, because it
never says the five vertices are distinct.** With a = b the display reads u → a, u → c, a → z,
a ≺ c ≺ z. The directed-theta schedule of l. 1473 has exactly this: u → w₁, u → a, w₁ → z, w₁ ≺ a ≺ z.
The proof assumes a ≠ b ("a being created before b"), and (L2) at l. 2024 does say "five distinct
vertices". *Repair:* write "five distinct vertices u, a, b, c, z" (a ≠ b is the only case not already
excluded by the order conditions).

**3. MINOR — l. 2243–2244 (proof of Thm 11.2(c)): "the numbers of edges and of orientations are
printed by `scripts/admissible.c -a`".** `admissible.c -a` prints `<g6> count <orientations>
<orientations with an admissible extension>`. It does not print the number of edges. *Repair:* say
the edge count comes from the graph (or from `orientations.py`), or make the program print it.
(Both columns of `open_14.txt` are correct; see V9.)

**4. MINOR (overstatement / what must be trusted) — Fact 9.16(a), l. 1840–1852, and the uses of it
in Thm 11.2(a), Fact 10.7 and Cor. 11.3(b).**
The positive part of 9.16(a) (262,914,179 graphs have a schedule with sinks) is called "not
dependent on a search being exhaustive". But the sequences are not stored, and the count
263,036,202 (output of `geng -t -C 14`) is not checked against any independent source.
Theorem 11.2(a) and the 14-vertex part of Fact 10.7 rest on three things together:
- that `geng -t -C 14` really produced all two-connected triangle-free graphs;
- that the one-hour run actually gave a checked sequence for every graph outside the 122,023;
- `orientc.c` being complete on the graphs it called bad. (I confirmed all 121,254 of those
  independently, V10.)

*Repair:* say this plainly in the text. Ideally also publish per-part counts (graphs in, sequences
checked by `checkc`, remainder) for the 512 parts, so a reader can audit the run without redoing it.

**5. MINOR — l. 1874: "That the 11 graphs have no schedule with sinks and couplings rests on
`scripts/couplec.c` alone."** This is now out of date in a good way: my program `ksearch.c`,
written from the text without reading `couplec.c`, independently finds NONE for exactly the same 11
graphs (V5). Both programs use the same kind of method (DFS with memoisation of failed states), so
they are independent implementations but not independent methods. *Repair:* optional. Mention the
second implementation if it is published.

**6. MINOR (documentation) — README.md and data/README.md do not cover the new material.**
A reader needs commands, expected outputs and running times for:
- `couplings.py check < data/couplings_14.txt` (expect 769 lines: 758 valid, 11 NONE);
- `couplings.py selftest`;
- `admissible.py check < data/open_14.txt`;
- `admissible.py creation < data/couplings_14.txt`;
- `couplec` and `couplec -s` on the 769 graphs (about 6 min, and about 20–25 min with `-s`);
- `admissible -a` on `open_14.txt`;
- `orientations.py linked` (expect 753);
- `critical.py data/no_sink_schedule_13.txt < no_orientation_14` (expect 4,290);
- `orientations.py minimal` on `critical_14.txt` (expect 153 minimal, 4,137 with an edge);
- the generation and filtering commands for the 128,015 graphs with 15 vertices (Fact 10.7);
- how `open_14.txt` and `minimal_obstructions_14.txt` were produced, and the meaning of their columns.

`data/README.md` should also note that `couplec` writes words in base 16 (the same digits as base 36
for n ≤ 16).

**7. MINOR — `couplings.py selftest` does not exercise the And(4) remark or the boundary cases.**
The self-test has no case that tests (C) at the pick of w itself (the coupling is still live there),
no case for the end of liveness just after that pick, and no case for (S2⁺)(e). *Repair:* add the
And(4) sequence of l. 1800 (it must be rejected only by (C)). Also add a case that is rejected only
by (e), for example u = 0, w = 1, x = 2, u′ = 3, x′ = 4, y = 5 with edges 0-1, 0-2, 3-2, 3-4, 5-0, 5-3
and the sequence c0 c3 c1 c2 c4 c5 p1 p2 p4 p5 p0 p3, where the couplings (0,1,2) and (3,2,4)
start together, so x = w′.

**8. TYPO/MINOR — ambiguities in the definition (l. 1433–1466).** None of them changes which
sequences are valid, but a careful reader has to resolve each one:
- (i) The text does not say whether a coupling "starts" at a creation where (S2⁺) fails. It does
  not matter, since (S3) then allows at most one open upper neighbour.
- (ii) The text does not say whether (C) applies at the pick of a sink. It does not matter, because
  (S3⁺) already requires that no neighbour is bound, and nothing changes between creation and pick.
- (iii) In (e), the pair "two couplings" may be taken as the same coupling twice. Trivially harmless.
- (iv) The "moment" convention for "bound" at a pick is only inherited from "as before".

*Repair:* one sentence each, or a footnote. `couplings.py` resolves all four exactly as I did.

**No objection to Lemma 9.12, Lemma 9.13 or Lemma 10.5.** I checked each proof line by line (V3, V12)
and found no gap. In 9.12(e), the case "started at the creation of y" correctly uses the first half
of (d). In 9.13, the case analysis for (c) is complete: "v alone, v first, r first".

## (2) What I verified, and how

Programs (all in `ronda5/K/`; Python `/opt/miniconda3/bin/python3 -B`, C `cc -O2`):

- `kcheck.py`: my checker for schedules with sinks and couplings. I wrote it from l. 1433–1466 only,
  before reading `couplings.py`. It also has a mode that collects the failures of (C) instead of
  stopping at the first.
- `diff_test.py`: differential test of `kcheck.py` against `couplings.check`.
- `lemma_test.py`: tries to refute Lemma 9.12(a)–(e), Lemma 9.13 (every vertex deletion) and
  Prop. 9.15(b)/10.6(c) (creation order admissible) on every valid sequence it meets.
- `kadm.py`: my own (L1)/(L2).
- `ksearch.c`: my exhaustive search, written without reading `couplec.c`. It is a DFS that branches
  between (S2⁺) and (S3⁺) at each creation. It memoises failed states by a 128-bit fingerprint of
  the state (created, picked, forced pick, open upper neighbours, the "pick before" constraints
  among open vertices, the creation order of open vertices that have a common open lower neighbour,
  and the live couplings). With `-s` it searches schedules with sinks only.
- `korient.c`: enumerates Hasse orientations without triple diamond edge by edge, with monotone
  pruning. Modes: `-h` Hasse count, `-c` existence only, `-m` minimality, `-L` "linked" triples of
  Prop. 9.11, `-v` "some G − v is bad".
- `kbrute_adm.c`: tries all n! orders against (L1)/(L2).
- `brute_orient.py`: checks all 2^m orientations.
- `examples.py`, `ex10.py`, `onesum.py` (and its control `onesum_merge.py`), `maxcheck.py`,
  `ext15.py`, `gprops.py` (triangle-free, two-connected, chromatic number), `adm_diff.py`.

Results (V-numbers are cited in the objections):

- **V1. Data accepted by my checker.** `kcheck.py check < data/couplings_14.txt`: 769 lines, 758 valid,
  11 NONE, 0 invalid. All 758 sequences contain a coupling; 248 also contain a sink; at most 4
  couplings per sequence. `data/sink_schedules_12.txt`: 2 of 2 valid.
- **V2. Differential test against `couplings.py`.** 0 disagreements in each run:
  - 106,120 mutants of the 758 sequences (adjacent swap, pick moved, two vertices exchanged, double
    swap); 31,877 of them are valid in both checkers;
  - 47,700 random (S1)-respecting sequences for `geng -t` with 5–7 vertices (22,675 valid);
  - 41,000 for 8 vertices (9,383 valid);
  - 60,000 for 1,000 connected graphs with 9 vertices (3,905 valid).

  Reading `couplings.py` clause by clause against the text, I found no deviation:
  - liveness is `created[y] < t <= picked[w]`, so the coupling is still live at the pick of w and
    no longer live after it;
  - (C) is tested at every pick, sinks included;
  - (e) is implemented over ordered pairs;
  - (c) and (d) match the text;
  - the couplings are computed for every creation, which is harmless (8(i)).
- **V3. Attempt to refute Lemmas 9.12 and 9.13 and Prop. 9.15(b)/10.6(c): 0 violations in all runs.**
  - Exhaustive over all (S1)-respecting sequences: all triangle-free graphs with ≤ 5 vertices
    (216,884 sequences, 206,526 valid, 606 with a coupling); connected triangle-free graphs with 6
    vertices (887,060 / 374,998 / 24,608); connected triangle-free graphs with 7 vertices
    (76,650,538 / 23,878,298 / 1,785,375; 6 of the 59 graphs were capped at 3·10⁶ sequences).
  - Random: 801,000 sequences on the 267 connected graphs with 8 vertices (5,569 valid with a
    coupling).
- **V4. Examples in the text.**
  - Directed theta (l. 1473): valid; exactly the coupling (u, w₁, a) starts at c(w₂). With b picked
    before w₁ the checker rejects it with "(C) at pick of b, a bound".
  - And(4) (l. 1800): `J?bFF`wN?{?` is the circulant on ℤ/11 with differences ±4, ±5, which is
    isomorphic to C₁₁(1,4). Everything except (C) holds. The only coupling is (0,4,5), starting at
    c6; the only sink is 8. (C) fails exactly once: at p10, with neighbour 5 bound (partner 4).
  - 10-vertex oriented example (l. 2033): 15 edges; Hasse without triple diamond; 1,296 linear
    extensions, **0 admissible** (brute force). Its graph `IsXPaCcE?` has 648 such orientations,
    647 of which have an admissible extension. This is consistent with "We do not know a graph …".
- **V5. My independent search against `couplec` on the 769 graphs.** `ksearch` (7m52s) and `couplec`
  (6m10s) both find NONE for exactly the same 11 graphs, which are exactly those of `open_14.txt`.
  My memo table never overflowed. All 758 sequences from each program are valid under `kcheck`.
  `couplec` reproduces `data/couplings_14.txt` byte for byte.
- **V6. Soundness search (Prop. 9.15(b)): no sequence found anywhere.**
  - `ksearch` gives NONE on the triangle, the 2 graphs with 11 vertices, the 35 bad graphs with 12,
    all 40 of `minimal_obstructions.txt`, the first 33 of the 153 graphs with 14 vertices, and 260
    random graphs of `no_sink_schedule_13.txt`.
  - `couplec` gives NONE on the first 117 graphs of the same bad list.
- **V7. No schedule with sinks for the 769.**
  - `couplec -s`: 769 NONE.
  - `ksearch -s`: NONE on 303 of the 769 (run stopped for time).
  - `korient -L`: in 753 of the 769 graphs every Hasse orientation without triple diamond contains
    a linked triple, as stated.
  - The remaining 16 graphs all lie among those 303 for which `ksearch -s` found NONE. So the claim
    is confirmed by Prop. 9.11 plus my own search alone.
  - `sinkc`, `couplec -s` and `ksearch -s` agree on 2,545 graphs (all triangle-free graphs with ≤ 9
    vertices, the lists for 11 and 12 vertices, and 30 graphs with 13 vertices): 67 NONE each, and
    all 2,478 of `ksearch -s`'s sequences are valid.
- **V8. Relabelling test of `couplec`.** After a random relabelling, `couplec` found a valid sequence
  for all 758 graphs, and NONE for 3 random relabellings of each of the 11 graphs (33 of 33).
  Reading `couplec.c` I found no pruning beyond what the definition allows:
  - no symmetry reduction and no ordering assumption;
  - the memo table has full keys and grows, and stops with an error on out-of-memory;
  - `word[40]` is enough for n ≤ 16.

  The only non-obvious step is that it reads which of w, x was created first off `bef`. That is
  justified, because x was created under (S2⁺) while w was open, so w ∈ bef[x]. Its state is
  sufficient for the future, by Lemma 9.12(a): one live coupling per u.
- **V9. `open_14.txt`.** 11 graphs: two-connected, triangle-free, edges 29/30/31, numbers of
  orientations 2–18. The edge and orientation columns match `korient` exactly. All orders pass
  `kadm`. The 11 graphs are exactly the 11 NONE lines. Remark 11.2(2) is confirmed: 10 graphs are
  maximal, and adding one of the 2 good edges to `M??E@b_k@sJ_pQB{?` gives `M??E@_ik?]GmtG~??`.
- **V10. 14-vertex data.**
  - `couplings_14.txt`: 769 graphs, pairwise non-isomorphic (`labelg`), two-connected,
    triangle-free, none of them in `no_orientation_14`. Orientation counts lie in 2–24, distributed
    as 497×2, 164×4, 37×6, 51×8, 2×10, 9×12, 6×16, and one each of 18, 20, 24.
  - All 121,254 graphs of `no_orientation_14` are bad under `korient` (3 min). Exactly 62,414 are
    not cover graphs. All have 14 vertices, are triangle-free and two-connected, and are pairwise
    non-isomorphic.
  - `korient -v` gives exactly 4,290 graphs with no bad vertex-deleted subgraph. This set is
    **identical** to `critical_14.txt`, and this check uses neither `labelg` nor the list of 1,815.
    All 1,815 graphs of `no_sink_schedule_13.txt` are bad under `korient`, so the reduction in
    `critical.py` is sound.
  - `korient -m` on the 4,290: exactly 153 minimal, the same set as `minimal_obstructions_14.txt`
    and as the `minimal` tags of `critical_14.txt`. Cover/noncover is 3,896/394, as in the file.
    For all 4,137 graphs tagged `not minimal (edge a-b)`, deleting that edge leaves a bad graph.
  - The 153: vertices, edges, chromatic number and cover type all match (117 are 3-chromatic cover
    graphs, 36 are 4-chromatic non-cover graphs). They are pairwise non-isomorphic, triangle-free
    and two-connected. None contains a graph of the 40: this follows from the verified edge
    minimality, since every proper subgraph lies inside some G − e.
  - The 40 of `minimal_obstructions.txt`: all minimal under `korient -m`.
  - The logic of the proof of Thm 11.2(b) is complete, given the computations. A minimal bad graph
    is two-connected (Lemma 10.5) and triangle-free unless it is the triangle. With 14 vertices it
    is therefore among the 121,254, not among the 116,964, and hence among the 153. Graphs with a
    triangle, graphs that are not two-connected, and isolated vertices are all handled.
- **V11. Admissible orders.**
  - All 758 creation orders are admissible under `kadm`.
  - `kadm` against `admissible.py`: 167,550 random orders, 80,988 admissible, 0 disagreements.
  - `admissible.c` against n! brute force on all 1,662 graphs with ≤ 7 vertices and all
    triangle-free graphs with 8 vertices: 582 have an admissible order and 1,080 do not, with 0
    disagreements.
  - The subset DFS is a **correct decision procedure for a fixed orientation**. Proof: an (L2)
    violation (u, a, b, c, z) is decided exactly when c is placed: a, b ∈ P, z ∉ P ∪ {c}, u ∈ in(c).
    That depends only on (P, c), which is the test `may_place` makes. (L1) depends only on the
    orientation, which is enumerated outside the DFS. So memoising on P is sound. (It would not be
    sound if the orientation were not fixed.)
  - **Fact 10.7's 15-vertex claim reproduced:** adding a vertex adjacent to an independent set of
    size ≥ 2 to one of the 769 graphs gives 173,190 non-isomorphic graphs. Of these, exactly
    **128,015** have a Hasse orientation without triple diamond. `admissible.c` finds an order for
    all of them, and all 128,015 orders pass `kadm`.
- **V12. Lemma 10.5.** I checked the proof line by line and found it correct. On 20,000 random
  one-sums of small graphs (364 graphs with an admissible order), the order of the proof was always
  admissible. As a control, randomly interleaving the two tails fails 524 times, so the test can
  detect errors.
- **V13. My orientation code is validated.** `korient` agrees with brute force over all 2^m
  orientations on 209 graphs: all triangle-free graphs with ≤ 7 vertices plus 40 with 8. It also
  reproduces Fact 10.3: Grötzsch is not a cover graph; And(4) has 176 Hasse orientations, all with
  a triple diamond. And it reproduces Wagner's 64 orientations.

Programs I would publish with the note, so that readers can re-run these checks:
`kcheck.py`, `kadm.py`, `ksearch.c`, `korient.c`, `kbrute_adm.c`, `diff_test.py`, `lemma_test.py`,
`ex10.py`, `onesum.py`, `ext15.py`, `maxcheck.py`, `gprops.py`.

## (3) Not checked / not finished

- Generation of the 263,036,202 graphs with `geng -t -C 14`, and the one-hour run behind Fact
  9.16(a). I know of no literature value to compare the count with.
- `ksearch` NONE on only 33 of the 153 minimal graphs with 14 vertices (`couplec` did 39 of them)
  and on 260 of the 1,815 graphs with 13 vertices. Runs were stopped for time; samples are stated
  above.
- `ksearch -s` on only 303 of the 769. The rest is covered by Prop. 9.11 together with `couplec -s`.
- `ksearch` on the relabelled copies of the 11 graphs (only `couplec` was run on those).
- Theorem 9.14 itself (another referee covers it).
- Comparison of `ksearch` with `couplec` on all graphs with ≤ 10 vertices. I compared only the
  2,545 graphs of V7 with `-s`, and the 769 without `-s`.

FATAL 0, MAJOR 1, MINOR 6, TYPO 1
