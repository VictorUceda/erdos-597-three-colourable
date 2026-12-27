# Referee report F2 on PROOF.md §§9–11 (schedules, Theorem 10.1 under CH, small graphs)

Reviewer directory: `SP/reviewF2/`
(called `reviewF2/` below). All scripts named here are my own and import nothing from the
repository.

## 1. Summary

I read §§9–11 line by line (PROOF.md lines 795–1253), together with the parts of §1, Lemma 2.1,
§6 (definition of ω-forced, Proposition 6.1, Theorem 6.2, Proposition 6.3, the class 𝒯) and the
statements of Theorems A and B that they use. I re-derived every step of Lemma 9.1, (9.1), (9.2),
Theorem 9.2 (all invariants at every creation, pick and clean-up step), Proposition 9.3,
Theorem 10.1 and Corollaries 10.2, 10.4, 11.2, and checked the literature remarks against the
local copies of [EH71], [HHKK1], the [Me] README and [LLLT]. I found **no error in any proof**.
I found one wrong explicit statement (the 3-colouring of And(4) in Corollary 10.4 is not a proper
colouring for the labelling used) and a few imprecisions.

Computations, all with independent code written for this review:

- `mylib.py` (graph6 decoder; literal (S1)/(S2) checker `is_schedule`), `check_sched.py`:
  **all** stored schedules checked, none sampled.
  `schedules_n01-10.txt`: `checked 14651 valid 14651 NONE 0 invalid 0 with_triangle 0`;
  `schedules_n11.txt.gz`: `checked 105071 valid 105069 NONE 2 invalid 0 with_triangle 0`;
  `schedules_n12.txt.gz`: `checked 1262180 valid 1262143 NONE 37 invalid 0 with_triangle 0`.
- nauty: canonical forms (`labelg -q`) of the graphs in each file, sorted, are byte-identical
  to those of `geng -q -t n` (n ≤ 10: 14651; n = 11: 105071; n = 12: 1262180), and have no
  duplicates (`sort -u` gives the same counts). So each file has every triangle-free graph exactly
  once. `geng -t -u` counts for n = 1..12: 1 2 3 7 14 38 107 410 1897 12172 105071 1262180, as
  stated.
- `my_search.py` (exhaustive memoised search over all sequences, picks and creations both
  branched) and `my_search2.py` (exhaustive search with "greedy picks", justified by the lemma
  in §5 below; branches only on creations). They agree on all 582 triangle-free graphs with
  ≤ 8 vertices and on all 1245 graphs with 4–7 vertices, both for schedules and for simple
  schedules (0 disagreements; the graphs with a schedule among the 1245 are exactly the 166
  triangle-free ones). Results:
  * Grötzsch graph and And(4) (`J?BD@g]Qvo?`, `J?bFF`wN?{?`): **NONE** with both searches.
  * the 37 twelve-vertex graphs marked NONE: **NONE** for all 37 with `my_search2.py`
    (17–30 s each), in particular for the two "undecided" graphs C₁₂(2,3) (`K?`FE`wl?{Dg`,
    ≅ my own C₁₂(2,3)) and `K?`@F@wlEcBw`. Final output of the two shards:
    `# total 19 found 0 none 19` and `# total 18 found 0 none 18` (files `res3_h12_aa.txt`,
    `res3_h12_ab.txt`).
  * simple schedules: among the triangle-free graphs with ≤ 8 vertices exactly one has none,
    `GCrb`o`, which is isomorphic to my own Wagner graph (same `labelg` form `GsOiho`).
    Petersen graph: simple schedule found and verified, `02189661344357729508`.
- `examples.py`: the C₅ schedule of Example (2) is a valid simple schedule; the Wagner schedule of
  Example (3) is a valid schedule, not simple, and the only non-simple moment is "at c(4): lower
  neighbour 0 has open upper neighbour 1", exactly as the text says; the bipartite construction of
  Example (1) gave a valid simple schedule on 300 random bipartite graphs.
- `test93.py`: the constructions in the proofs of Proposition 9.3(a), (b), (c) applied to 3000
  random pairs of stored schedules (3–8 vertices; random one-sum vertex, random c, d, random
  vertex/edge deletions): `one-sum failures 0 path failures 0 subgraph failures 0`.
- `my_orient.py` (backtracking over edge orientations with monotone pruning), validated by
  `brute_orient.py` (all 2^m orientations) on Wagner and Petersen:
  Grötzsch `hasse 0`; And(4) = C₁₁(1,4) `hasse 176 with_triple_diamond 176`;
  Wagner `hasse 64 with_triple_diamond 0 with_diamond 64` (brute force: 64, 0, 64);
  Petersen `hasse 1320`, no diamond. `classify` on the 2 + 37 graphs: n = 11: one `noncover`
  (Grötzsch), one `cover_all_triple` (And(4)); n = 12: 24 `noncover`, 11 `cover_all_triple`,
  2 `good` — graph by graph identical to the tags in `data/no_schedule_12.txt`. The two `good`
  graphs have max. 2 common neighbours for any pair of vertices, as stated.
- Isomorphism checks (`mkg6.py` + `labelg`): the two 11-vertex exceptions are the Grötzsch graph
  and And(4); And(4) ≅ C₁₁(4,5).
- `tab.c` (C; K₄-freeness, 3-colourability by backtracking, independent set meeting all
  triangles by enumeration of all vertex subsets, edge-minimality), run on `geng -q -k n`:
  every number of the table of §11 is reproduced:
  n ≤ 6: 166 / 165 / 166 / 0; n = 7: 685 / 667 / 684 / 1; n = 8: 6431 / 6024 / 6407 / 24;
  n = 9: 103164 / 88500 / 101901 / 1263; n = 10 (4 parts):
  2894632 / 2109828 / 2787110 / 107522. Minimal graphs: 1, 5, 21, 133. My lists of graphs
  without such a set (n = 7..10) and of minimal graphs coincide up to isomorphism with
  `no_transversal_n07-09.txt`, `no_transversal_n10.txt.gz`, `minimal_no_transversal.txt`
  (1288, 107522 and 160 graphs). `blocks.py` (own Tarjan block decomposition):
  `graphs 108810 with all blocks having IT 0`, i.e. each of the 108 810 graphs has a block without
  an independent set meeting all its triangles, as claimed. Totals 2 896 268 / 3 005 078 /
  108 810 recomputed by hand from the table.
- And(4) colouring: the colouring of Corollary 10.4 has 8 monochromatic edges on C₁₁(1,4)
  (`[(0,1),(1,2),(2,3),(4,5),(5,6),(6,7),(8,9),(9,10)]`) and 0 on C₁₁(4,5); colouring i by
  i mod 3 (i ∈ {0,…,10}) is proper on C₁₁(1,4) (0 monochromatic edges).

## 2. Verdicts

- **Lemma 9.1: verified, no error found.** The recursion, the thinning W′_k with constant h = r_k,
  the choice m_{k_j} ∉ r_{k_i} (finitely many exclusions), the two "countably many neighbours"
  statements and the application of Lemma 2.1 (every vertex of T has countably many neighbours in
  T: in its own row none, in each earlier W′ countably many by the E-condition, in each later W′
  countably many because it is not heavy to that row) are correct. The conventions are right:
  E_{X′}(W) = E_X(W) ∩ X′ ⊆ E_X(W); after the replacement X ∩ V_n is uncountable or empty, R is
  infinite because X is large; ex(W) is finite because E_X(W) is not large (a set uncountable in
  infinitely many rows would be large). (9.1) is a restatement of n ∉ ex(W). (9.2) is correct:
  N(y) ∩ W and N(y) ∩ W′ differ by a countable set, and the rows agree, so E_X(W′) = E_X(W).
- **Theorem 9.2: verified, no error found.** Details in §5. Every invariant is preserved at every
  creation (Steps 1–2), pick and clean-up; the lists in (A) and (B) are complete (the only
  omission is (I4) for triples whose third member is the changed vertex, which only involves
  n(·) and is trivially unaffected); Claims 1 and 2 are correct; Case α is correct. I could not
  construct a counterexample to any step.
- **Proposition 9.3(a): verified.** (b): verified (including the case analysis u = v / w = v and
  (∗)); also tested by code. (c): verified (path construction for arbitrary distinct c, d and the
  Θ(s,m) schedule, which is even simple; the closure argument for 𝒯 matches the five rules of
  Theorem C); tested by code. (d): verified (shortcut, triple diamond, triangle).
- **Fact 9.4: verified** for (a), (b), (c) as stated, including the identification of the two
  11-vertex exceptions, the negative claims (by my own two exhaustive searches; see §4 for what
  this rests on), the remark on simple schedules (Wagner is the only triangle-free graph with
  ≤ 8 vertices without a simple schedule; Petersen has one). One imprecise sentence (Objection 2).
- **Theorem 10.1: verified, no error found.** Every choice is possible (Z finite by (ii′) since
  p_i ≠ p_{i′} and one precedes the other; a point of V_n cannot violate (d) because all points of
  Z lie in rows < n; (b), (c) exclude finitely many points of the infinite set P_{ν_j} ∩ V_n).
  (i′), (ii′) hold; D(p) ∩ V_n is finite; D(p_i) and N⁺(p_i) are final when used because p_i
  precedes x. Tightness, no shortcut and no triple diamond follow as written.
- **Corollary 10.2: verified.** The copy is a (not necessarily induced) subgraph; directed paths and
  triple diamonds of the copy map injectively to ones in Γ; the equivalence "Hasse orientation ⇔
  cover graph" is proved correctly in the text.
- **Fact 10.3: verified** (176 Hasse orientations of And(4), all with a triple diamond; Grötzsch
  none; Wagner 64, all with a diamond, none with a triple diamond). The literature remark matches
  [LLLT] (Theorem 7: M_m(C_n), n ≥ 3 (“n > 3” in my text extraction, a lost glyph), is a cover graph
  iff n is even; Theorem 1: χ < girth ⇒ cover graph, attributed to Aigner–Prins and first
  appearing in Pretzel–Youngs).
- **Corollary 10.4: error in one explicit detail** (Objection 1: the stated 3-colouring of And(4)
  is not proper); the claim itself (And(4) is 3-colourable, hence Theorem A applies) is true. The
  rest is correct, with the MA(ℵ₁) half resting on [Ba89] as quoted (disclosed in the note).
- **Theorem 11.1: verified** (all three parts, with the logical status: positive parts are ZFC
  theorems resting on Theorem 9.2 + the stored, independently re-checked schedules; the CH parts
  rest on Theorem 10.1 + the orientation computations, which I reproduced; the MA(ℵ₁) parts rest on
  the quoted [Ba89]). The summary "complete answer for graphs with ≤ 11 vertices" follows: "only if"
  needs only CH (triangles via Theorem 10.1, which is triangle-free; Grötzsch/And(4) via 10.2+10.3)
  and Con(ZFC) ⇒ Con(ZFC+CH); "if" is Theorem 9.2 + Fact 9.4(a),(b) (positive parts only).
- **Corollary 11.2: verified** (A ≠ ∅ reduction correct; G − A is triangle-free with ≤ 10 vertices).
- **Table of §11: verified**, every entry, plus the 108 810 / block statement and the minimal
  graph counts 1, 5, 21, 133. The column headings mean what the text says.
- **Remarks after Theorem 10.1 (literature):** consistent with the local sources: [EH71] proof of
  Theorem 1/A (well-ordering column-first, f(x) with ≤ 1 point per row, meets every earlier set of
  the family, independent in the graph so far, existence "only outlined"); [HHKK1] §4 (patterns,
  Lemma 4.2 tightness proof); [Me] README (at most one per row, almost disjoint from earlier ones,
  meets earlier patterns). Small difference in the definition of "pattern" (Objection 5).

## 3. Objections

1. **ERROR (in a stated detail; the claim survives)** — §10, Corollary 10.4, PROOF.md lines
   1180–1181: "colour i ∈ ℤ/11 by 0 if i ∈ {0, 1, 2, 3}, by 1 if i ∈ {4, 5, 6, 7} and by 2 if
   i ∈ {8, 9, 10}". With And(4) defined (lines 115–116 and 1045–1046) as the circulant with
   i ~ i ± 1, i ± 4, this colouring is not proper: 0 ~ 1, 1 ~ 2, 2 ~ 3, 4 ~ 5, 5 ~ 6, 6 ~ 7, 8 ~ 9,
   9 ~ 10 are monochromatic. (It is a proper colouring of the isomorphic circulant C₁₁(4,5); the map
   i ↦ 4i is an isomorphism C₁₁(1,4) → C₁₁(4,5).) **Fix:** "colour i ∈ {0, …, 10} by the residue of
   i mod 3" (checked: no monochromatic edge; the only wrap-around edges 10–0, 7–0, 8–1, 9–2, 10–3
   get colours 1–0, 1–0, 2–1, 0–2, 1–0), or state the interval colouring for C₁₁(4,5).

2. **MINOR** — §9, paragraph after Fact 9.4, lines 1057–1058: "for the two graphs in (b) and for 35
   of the 37 graphs in (c) the absence of a schedule also follows from Proposition 9.3(d) and
   Fact 10.3 below". Fact 10.3 concerns only the Grötzsch graph and And(4); for the 35
   twelve-vertex graphs it follows from Proposition 9.3(d) and the separate `classify`
   computation cited in the proof of Theorem 11.1. **Fix:** "… from Proposition 9.3(d) together
   with Fact 10.3 (for (b)) and the computation in the proof of Theorem 11.1 (for (c))".

3. **MINOR** — "No theorem of this note depends on such a negative statement" (line 1056) is true for
   the theorems, but Question 11.3(3) (lines 1246–1248: "the first and the third differ on exactly
   two graphs with 12 vertices"), Theorem 11.1(c)'s last sentence ("the search finds no
   schedule for them") and Corollary H ("we cannot decide the other two") do rely on the
   exhaustiveness of the search for the two `good` graphs. The claim is correct (my own two
   independent exhaustive searches confirm NONE for both), but the dependence should be stated.
   **Fix:** add "(this uses that the search is exhaustive)" to Question 11.3(3).

4. **MINOR** — §9, proof of Theorem 9.2, observation (A)/(B) (lines 911–920): the case "(I4) for a
   triple (u, w, v) in which v is the third member" is not listed. It is harmless ((I4) for such a
   triple only involves n(v), which does not change), but the list claims to enumerate what may be
   affected. Similarly, the definition of a live triple does not say that u is open, which is
   needed for S(u) in (I4) to exist; it follows because w is an open upper neighbour of u, so by
   (S1) w is picked before u. **Fix:** add both one-line remarks.

5. **COSMETIC** — §10, proof of Theorem 10.1, line 1091, and Remark (1), line 1150: the note's
   "pattern" (P ∩ V_n infinite for infinitely many n) differs from [HHKK1, §4] (countable, occupies
   infinitely many rows, infinitely many points in *each* occupied row). The note's version is
   fine (and slightly more convenient), but "the word 'pattern' … are theirs" might mention the
   variation.

6. **COSMETIC** — §9 preamble (lines 797–799) lists what §§9–11 use; the proofs also use (1.1)
   (Case α of Theorem 9.2), the definitions of 𝒯 and Θ(s, m) (Proposition 9.3(c)), the consistency
   facts Con(ZFC) ⇒ Con(ZFC + CH), Con(ZFC + MA(ℵ₁)) (Corollaries 10.4, H, Theorem 11.1 summary), and
   Lemma 7.3 is mentioned in §11. None of this is a gap; making it explicit would help.

7. **COSMETIC** — Fact 9.4 paragraph (line 1055–1056) says the search "was compared with a
   brute-force enumeration of all sequences for all graphs with at most five vertices". I did not
   run the repository's selftest; instead I confirmed that two independently written searches
   (one of which branches on all events, the other using the greedy-pick lemma) agree with each
   other on all graphs with 4–7 vertices and all triangle-free graphs with ≤ 8 vertices, and with
   the stored data. The repository's search (`scripts/schedules.py`, `find_schedule`) also looks
   exhaustive to me: its memo state (picked set, open vertices in creation order, pending
   "w before y" constraints) determines all future constraints, since (S1)/(S2) only refer to
   which vertices are open, their creation order among open vertices, and pending pick-order
   constraints; picked vertices never appear again as open neighbours. No wrong pruning found.

## 4. Things I could not check / limits

- The MA(ℵ₁) statements (Proposition 6.1(b), Corollaries 10.4, H, Theorem 11.1(b)) rest on [Ba89],
  which neither the note's authors nor I consulted. [LLT] was checked only through its quotation
  in [LLLT]. EH71 was read through an OCR text in which the definition of Z_α is garbled; the
  description "higher rows and earlier columns" is consistent with the visible proof (line 157–158
  of the OCR) but I could not read the formula itself.
- The repository's own scripts were not executed (by design); my verification is with my own code.
- Exhaustiveness of my own negative searches rests on (i) my implementation and (ii) the
  greedy-pick lemma (§5) for `my_search2.py`; the non-greedy `my_search.py` confirms the two
  11-vertex graphs NONE, but I stopped its run on the 37 twelve-vertex graphs because of memory
  growth; those 37 were confirmed with `my_search2.py` only.
- The novelty/literature claims ("we have not found cover graphs in the literature on ordinal
  partition relations") were not checked.

## 5. Details

### 5.1 Theorem 9.2, step by step (what I checked)

- Live triples: w open ⇒ u open (S1) and y open ((S2): w is picked before y). At y's creation
  w is the unique open upper neighbour of u.
- Step 1: S(u) ∩ N(c) is a slice by (I1) for the edge u w_u; ex takes values in the countable set
  of finite subsets of ω, so an uncountable constant set exists. Shrinking S(w_u) is harmless by
  (B): w_u has no open upper neighbour, hence no edge w_u z with z open upper, and no live triple
  (w_u, ·, ·). Multiple u with the same w_u: successive shrinking keeps earlier constants. S(u) for
  u ∈ L with an open upper neighbour is not touched in Step 1. A vertex w_u cannot be in L (that
  would give a triangle u, w_u, y, which (S1)+(S2) exclude: w_u would have to be picked both before
  and after y).
- Step 2: n(y) ∈ R, larger than all used rows, outside the finitely many ex(S(u)) and e_u; by
  (9.1) S(y) is co-countable in the uncountable X ∩ V_{n(y)}. The only new live triples are
  (u, w_u, y) and (I4) holds with e_u, because S(u) and S(w_u) have not changed since e_u was fixed.
- Later changes of S(u) and S(w) for a live triple (u, w, y): S(w) only shrinks (fine for (I4));
  S(u) can lose countably many points (fine by (9.2)); a (B)-type shrinking of S(u) happens only at
  a pick of an upper neighbour v′ of u (then v′, w, y would be three open upper neighbours of u —
  impossible by (S2), as in Claim 2) or in Step 1 with u = w_{u′} (impossible, u has the open upper
  neighbour w).
- Pick of v: φ(v) ∈ S(v) gives (I3) by (I2). S(u) ∩ N(φ(v)) is uncountable by (I1). Claim 1 is
  correct (if v had been created after x, (S2) would force x to be picked before v). (I4) for
  (u, v, x) with c = φ(v) gives n(x) ∉ ex(new S(u)); n(x) ∈ R and n(x) > n(u), so (9.1) applies;
  removing countably many points of S(x) is harmless by (A) even if x has open upper neighbours
  (those edges are handled by (9.2) in (A)); S(x) stays uncountable. Claim 2 is correct. Triples
  (u, v, ·) die with the pick; no live triple (v, ·, ·) or (·, ·, v) exists at the pick (v has no
  open upper neighbour; a w with w before v pending is already picked).
- End: rows pairwise different ⇒ φ injective; (I3) for all edges ⇒ embedding into Γ[X].
- Case α: (N(v) ∩ V_n)_{n∈h(v)} is a subsystem (h(v) infinite, rows uncountable ⊆ V_n), tight by
  (1.1), with independent rows; v ∉ N(v); v adjacent to the whole copy of H − x.

### 5.2 Greedy-pick lemma (used to justify `my_search2.py`)

Call an open vertex v *pickable* at moment t if all its neighbours are created, none of its upper
neighbours is open, and every w that was an open upper neighbour of a lower neighbour of v at the
creation of v is already picked. If σ is a schedule and v is pickable at t, moving the pick of v to t
gives a schedule: (S1) for edges at v holds (upper neighbours are already picked, lower neighbours
are picked after the old pick time); for creations between t and the old pick of v the only change is
that v is no longer open, which only weakens the three requirements of (S2) (if v was the w of such
a requirement, the requirement disappears); the requirement "w picked before v" at c(v) holds by
pickability. Picking makes other vertices only more pickable, and the resulting state does not
depend on the order of simultaneous picks. Hence a graph has a schedule iff it has one in which,
after every creation, all pickable vertices are picked at once — which is what `my_search2.py`
enumerates (branching over creations only).
