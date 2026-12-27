# Referee report I on ADDENDUM.md (schedules with sinks)

Referee I. Material: `PROOF_snapshot.md` (§1, Lemma 2.1, §6, §§9–11), `ADDENDUM.md`, `code/`,
`graphs/`. All my code and output files are in this directory (`I/`).

## 1. Summary

I checked Lemma 9.5, Lemma 9.6, the definition of schedules with sinks, Theorem 9.7 (going through
the whole proof of Theorem 9.2 again with sinks present), the Remark, Proposition 9.8, Fact 9.9 and
the claimed consequences (new Theorem 11.1(c), new Corollary H). **I found no mathematical error
and no gap that needs a new argument.** All objections are MINOR or COSMETIC:

- the addendum says that `sinks.py examples` checks "the two sequences above"; for H₁ it checks a
  different sequence, in a different labelling (objection 1);
- the Remark's "is needed" / "cannot be dropped" should be worded as what the proof needs and as a
  statement conditional on Con(ZFC) (objection 2);
- during the sink step (I2) fails for a moment for the edges uy, so (B) is used in its
  instance-by-instance form; one sentence would make this formal (objection 3);
- Corollary H (direction (i) ⇒ (iii), and (ii) ⇒ (iii)) rests on exhaustive *negative* searches
  for orientations; this should be said as explicitly as it is in Fact 9.4 (objection 4);
- several passages of §§0, 9, 11 become obsolete and are not listed among the changes (objection 5);
- small points of presentation (objections 6–8).

Independent computation, with my own code (`sinkref.py`, `orient.py`; nothing imported or copied
from `code/`):

- Both sequences of Fact 9.9, with H₁ and H₂ built from the text, pass a literal checker of
  (S1)/(S2)/(S3); the sinks are exactly {4, 10} and {8, 9, 10}; the list in the text of "creations
  at which a lower neighbour has an open upper neighbour" is exactly right. H₁ and H₂ are
  isomorphic to the two graphs of `two_good_12.g6` (labelg); H₂ even has graph6 code
  ``K?`@F@wlEcBw`` in the text's labelling.
- Exhaustive search for schedules with sinks: all graphs with ≤ 7 vertices → exactly the
  triangle-free ones (1, 2, 3, 7, 14, 38, 107), **no graph with a triangle**; triangle-free graphs
  with 8, 9, 10 vertices → all (410, 1897, 12172); with 11 vertices → 105 069 of 105 071, the two
  exceptions being Grötzsch and And(4); the 37 graphs of `no_schedule_12.g6` → exactly H₁ and H₂;
  triangle-free graphs with 12 vertices → 1 262 145 of 1 262 180; the 35 without are exactly the
  37 graphs of `no_schedule_12.g6` minus H₁ and H₂.
- For every sequence found: literal checker passes; the creation orientation is acyclic, has no
  shortcut and no triple diamond (0 failures).
- My own orientation search confirms Fact 10.3 (Grötzsch: 0 Hasse orientations; And(4): 176 Hasse
  orientations, all with a triple diamond) and the classification of the 37 graphs (2 good,
  11 cover, 24 noncover), validated against brute force over all 2^m orientations on all
  triangle-free graphs with ≤ 7 vertices.
- Agreement with the authors' `sinks.py search` on all graphs with 5, 6, 7 vertices (counts; graph by graph for 7),
  on triangle-free graphs with 8 and 9 vertices (counts), on the two 11-vertex exceptions, and on
  the 37 graphs (graph by graph; 2 found, 35 none).
- A relaxed search shows that the clause "w_u has no open upper neighbour" of (S3) is also
  indispensable (if ZFC is consistent): without it Grötzsch and And(4) get sequences.

## 2. Verdicts

| Item | Verdict |
|---|---|
| Lemma 9.5 | verified, no error found |
| Lemma 9.6 | verified, no error found |
| Definition (schedules with sinks) | verified, no error found |
| Theorem 9.7 | verified, no error found (objection 3 is cosmetic) |
| Remark (why only sinks) | correct as heuristics; wording MINOR (objection 2) |
| Proposition 9.8(a) | verified, no error found |
| Proposition 9.8(b) | verified, no error found |
| Fact 9.9 | verified (by hand and by my own checker); the pointer to `sinks.py examples` is inaccurate for H₁ (objection 1) |
| new Theorem 11.1(c) | verified modulo the computations, which I reproduced independently |
| new Corollary H | verified modulo the computations, which I reproduced independently; dependence on negative searches should be flagged (objection 4) |

### Reasons

**Lemma 9.5.** X has the property of Lemma 9.1 and it survives the Conventions (E_{X′}(W) ⊆
E_X(W)). Y large gives infinitely many rows n > m with Y ∩ V_n uncountable; ℵ₁ points from each
give a large Y′ ⊆ Y ⊆ X of cardinality ℵ₁ in rows above m, enumerated in type ω₁. The negation of
the lemma, applied to the countable sets {y_ξ : ξ < δ} ⊆ Y, makes the recursion possible (only
countably many a_ε to avoid). W ⊆ A ⊆ X ∩ V_m is uncountable, so a slice in X. a_δ ~ y_ξ implies
ξ ≥ δ, so |N(y_ξ) ∩ W| ≤ |ξ + 1| ≤ ℵ₀; with "row of y_ξ > m" and y_ξ ∈ X this gives Y′ ⊆ E_X(W),
which is large: contradiction with Lemma 9.1. Every set is where it is claimed to be. (The finiteness
of h is used only through the existence of X.)

**Lemma 9.6.** If Y (non-good points of X) were large, Lemma 9.5 gives P ⊆ Y countable with A₀
countable. The displayed identity is an identity (A₀ = points of A without neighbour in P). For
c ∈ C, A ∩ N(c) is uncountable (hypothesis), so some d(c) ∈ P has A ∩ N(c) ∩ N(d(c)) uncountable
(P ≠ ∅ automatically since A is uncountable); pigeonhole on uncountable C gives d ∈ P good, and
d ∈ Y ⊆ X: contradiction. "Not large" means Y ∩ V_n uncountable for only finitely many n, which is
exactly the second statement (for n ∈ R or not).

**Definition.** Fine. Two consequences worth noting (both used implicitly): (S3) forces the
neighbourhood L of a sink to be independent (if u, u′ ∈ L with u lower, then w_u = u′ is
adjacent to y), and w_u has no neighbour in L other than u (a lower neighbour u″ ∈ L of w_u
would make u″ an upper neighbour of w_u which is open — excluded; an upper-side neighbour u″ ∈ L,
u″ ≠ u, would give w_{u″} = w_u — excluded by distinctness).

**Theorem 9.7.** I re-did the whole proof of Theorem 9.2 with sinks.

- *New notion of live triple.* For a schedule, the old notion ("w was open when y was created and w
  is still open"; y open by (S2)) and the new one ("w, y open upper neighbours of u, w created
  first") coincide: old ⇒ new uses (S2) at the creation of y, new ⇒ old is immediate. With sinks
  the new notion is the right one: a sink is never open between steps, and for open y the vertex
  y is not a sink, so (S2) holds at its creation.
- *Creation of a non-sink* (Steps 1, 2): uses only (S2) at y and the invariants; unchanged.
- *Pick of a non-sink v*: Claim 1 applies (S2) at the creation of the later of v, x; Claim 2 at
  the creation of the last of v, w, y; all are open at the pick of v, hence non-sinks. The
  restoration of (I1) for ux uses (I4) for (u, v, x), which must have survived the sink steps
  that happened while it was live — see the next item. If an upper neighbour z of v is a sink,
  (I2) gives S(v) ⊆ N(φ(z)), so φ(v) ~ φ(z); fine.
- *Sink step*, invariant by invariant (L = N(y), all open by (S1)):
  - choice of d: Lemma 9.6 applies to (S(u), S(w_u)) by (I1) for the edge u–w_u (u lower,
    both open); finitely many rows excluded for each u ∈ L′, finitely many by ex(S(u)) for u ∈ L,
    n(y) > all used rows so (9.1) applies; X ∩ V_{n(y)} is uncountable, finitely many
    co-countable conditions → d exists. Rows of later vertices exceed n(y): fine.
  - first step: each S(w_u) is replaced once (distinctness), it is uncountable (d good), and by (B)
    the only possibly damaged instances are (I1) for w_u–z with z an open upper neighbour of w_u
    and (I4) for (w_u, ·, ·): none exist (w_u has no open upper neighbour). Instances with w_u as
    middle vertex of a live triple, or as upper end of an (I1) edge, are "for all points" and
    survive. No S(u), u ∈ L, changes (w_u ∉ L, from non-adjacency).
  - second step: S(u) ∩ N(d) is uncountable because d is heavy to S(u) *as chosen*, and S(u) has
    not changed since the choice of d — **this is where non-adjacency of w_u and y is essential**
    (if w_{u′} = u ∈ L, the first step would have shrunk S(u) and heaviness of d would be lost;
    exactly what happens for the triangle). Damaged instances: (I1) for u–z with z open upper
    (only z = w_u, repaired by construction of the first step, since S(u) and S(w_u) are the same
    sets as in the first step and w_u ∉ L), (I4) for (u, ·, ·) (none: at most one open upper
    neighbour). Distinctness is used again here: if w_u = w_{u′}, shrinking S(u′) would damage
    (I1) for u′–w_u, whose S(w_u) was refined only for u.
  - (I2) for uy holds after the step and is preserved by later shrinking; (I3) has no new instance
    (no neighbour of y picked); no live triple is created.
  - live triples existing before the step: none has first coordinate in L (≤ 1 open upper
    neighbour) or equal to some w_u (no open upper neighbour); so (I4) survives, as needed above.
- *Subgraphs / Case α / induction*: deleting both occurrences of x keeps (S1), keeps (S2)/(S3) at
  every creation (all conditions are universal over edges and open upper neighbours, "immediately
  followed" survives); for edge deletion likewise. Case α is unchanged.
- *Use of each condition of (S3)*: "all neighbours created" — y needs no S(y) and has no upper
  neighbour whose (I3) would have to be met later; "picked immediately" — a sink is never open at
  another step, so Claims 1 and 2 and the new live-triple notion only ever see non-sinks; "≤ 1 open
  upper neighbour" — no (I4) instance (u, ·, ·) is damaged and only one (I1) edge needs repair;
  "w_u has no open upper neighbour" — first step harmless by (B); "w_u not adjacent to y" —
  heaviness of d for S(u) survives the first step, and S(w_u) is not shrunk in the second step;
  "w_u ≠ w_{u′}" — each S(w_u) refined for a single u, and (I1) for u′–w_{u′} repaired.
  I found no further condition that is silently needed.

**Remark.** The triangle sequence c(u) c(w) c(y) p(y) p(w) p(u) satisfies (S1) and every clause
of (S3) at c(y) except non-adjacency (checked by hand and by a relaxed version of my search, which
finds such sequences for triangle-containing graphs on 5 vertices when non-adjacency is dropped).
Dropping distinctness produced no sequence for any graph with a triangle on ≤ 7 vertices, nor for
Grötzsch or And(4); so the Remark's explanation of distinctness is a description of what the proof
needs, not a proof that the condition is necessary (objection 2). On the other hand, dropping the
clause "w_u has no open upper neighbour" gives sequences for Grötzsch and And(4) (§4), so this
clause is also necessary (if ZFC is consistent); the Remark could say so (objection 2).

**Proposition 9.8.** (a) as in Theorem 9.7; disjoint union: at creations in the second block all
vertices of the first block are picked. (b) Correct: pick order y, z_k, …, z₁, x by (S1); z₁ is the
unique open upper neighbour of x at c(y); k = 1 contradicts non-adjacency, k ≥ 2 gives the open
upper neighbour z₂ of z₁ (z₂ created before y and picked after y); (S2) gives the old
contradiction. Triple diamond: w₁, w₂ open at c(w₃) (picked after z, created after w₃) — two open
upper neighbours of u, violating both (S2) and (S3). Triangle: acyclic orientation of K₃ has a
shortcut.

**Theorem 11.1(c) new.** Positive part: Theorem 9.2 + Fact 9.4(c) (positive, certificate-checked)
and Theorem 9.7 + Fact 9.9 (verified). CH part: Corollary 10.2 + the (negative, exhaustive)
orientation search for the 35 graphs, which I reproduced with my own code. MA part: Prop. 6.1(b).

**Corollary H new.** (i) ⇒ (ii): Corollary 10.2 + Prop. 6.1(a) + Con(ZFC) ⇒ Con(ZFC + CH);
no computation. (iii) ⇒ (i): positive computations only (schedules/schedules with sinks for every
triangle-free graph on ≤ 12 vertices other than the 37 + H₁, H₂) and Prop. 6.1(a).
(ii) ⇒ (iii): a graph with a triangle has no Hasse orientation; the 37 graphs have no Hasse
orientation without triple diamond — **this is a negative exhaustive search** (Fact 10.3 for
Grötzsch and And(4), `orientations.py classify` for the 35). (iii) ⇒ (ii): positive certificates +
Prop. 9.3(d)/9.8(b). No step depends on a negative *schedule* search. Consistency check: all 28
triangle-free one-vertex extensions of Grötzsch and And(4) (necessarily without schedule with
sinks) are among the 35 (nauty canonical forms).

**Attempted refutation of Theorem 9.7 under CH.** The only properties of the graph Γ of Theorem
10.1 that are visible on finite subgraphs are: a row map with independent rows, and the row
orientation is acyclic, shortcut-free and triple-diamond-free. (i′) and (ii′) are properties of
infinite sets (one point per row in N⁺(x); almost disjoint N⁺'s) and impose nothing on finite
subgraphs beyond (b) and (d). A copy of a graph with a schedule with sinks built by the proof of
Theorem 9.7 has rows increasing in creation order, so its row orientation is the creation
orientation, which by Prop. 9.8(b) has the properties (ii) of Theorem 10.1. I did not find another
property of Γ, or another tight system, that a graph with a schedule with sinks would violate; in
particular configurations allowed by dropping distinctness (two sources u, u′ with two common
upper neighbours w, y) are allowed in Γ ((ii′) only asks for finite intersections).

## 3. Objections

1. **MINOR — Fact 9.9, last paragraph ("`python3 scripts/sinks.py examples` checks the two
   sequences above").** For H₂ this is true. For H₁ the script checks the word
   `0123645aa688997bb2457013` for the graph ``K?`FE`wl?{Dg``, i.e. the sequence
   `c0 c1 c2 c3 c6 c4 c5 c10 p10 p6 c8 p8 c9 p9 c7 c11 p11 p2 p4 p5 p7 p0 p1 p3` in the labelling
   of the data file, with sinks 8, 9 — not the sequence of the text (circulant labelling, sinks
   4, 10). Both sequences are valid (I checked the text's sequence with my own checker), but the
   sentence is inaccurate. *Fix:* add the circulant-labelled sequence of the text to `examples`
   (with the graph built as C₁₂(2,3)), or say that the script checks an equivalent sequence in the
   other labelling.
2. **MINOR — Remark (why only sinks).** "The condition w_u ≠ w_{u′} is needed because …" explains
   what the proof needs; no example shows the theorem would fail without it (my relaxed search
   finds no counterexample among graphs with ≤ 7 vertices, Grötzsch, And(4)). "The condition that
   w_u is not adjacent to y cannot be dropped" is true in the sense "if ZFC is consistent" (K₃ is not
   ω-forced under CH). *Fix:* "is used in the first step" / "cannot be dropped (if ZFC is
   consistent)". *Addition suggested:* the clause "w_u has no open upper neighbour" cannot be dropped
   either: without it the Grötzsch graph has the sequence
   c0 c1 c2 c3 c4 c5 c6 c8 p8 c9 c7 p7 p5 p9 p6 c10 p10 p0 p1 p2 p3 p4 (labelling of
   ``J?BD@g]Qvo?``) and And(4) one as well (§4), and both are not ω-forced under CH.
3. **COSMETIC — proof of Theorem 9.7, sink step.** Between the choice φ(y) = d and the end of the
   second step, (I2) fails for the edges uy, u ∈ L, so (B) is applied while not all invariants
   hold. (B) is true instance by instance (every instance other than the listed exceptions
   survives), so nothing is wrong, but one sentence ("(A) and (B) are statements about individual
   instances of the invariants") or the convention "y counts as picked only after the second
   step" would make it formal.
4. **MINOR — new Corollary H and the end of the "Sinks" subsection.** The implications
   (ii) ⇒ (iii) and hence (i) ⇒ (iii), and the sentence "among the triangle-free graphs with at most
   12 vertices the graphs with a schedule with sinks are exactly the graphs that have a Hasse
   orientation without triple diamond", depend on exhaustive negative searches (orientations of the
   37 graphs). Fact 9.4 is careful to separate positive (certified) from negative (search-based)
   statements; Corollary H should be equally explicit, e.g. "(ii) ⇒ (iii) relies on an exhaustive
   search (Fact 10.3 and `orientations.py classify`, checked by brute force)". (I confirmed these
   searches independently, so this is a presentation issue.)
5. **MINOR — obsolete passages not listed in "Consequences".** With the addendum, the following
   become false or outdated: the end of the paragraph after Fact 9.4 ("the remaining two graphs are
   only reported as undecided (Question 11.3)"); old 11.1(c) and the last two sentences of the proof
   of Theorem 11.1 ("The two remaining graphs … the search finds no schedule for them"); the remark
   after Theorem 11.1 (the complete answer now extends to 12 vertices, which is Corollary H);
   Questions 11.3.2 (answered: both are ω-forced in ZFC) and 11.3.3 (the class of graphs with a
   schedule with sinks and the class "Hasse without triple diamond" coincide on ≤ 12 vertices;
   the question should be reformulated); §6.5 and §0 statements of the classes. *Fix:* list these
   changes.
6. **COSMETIC — Corollary H (iii).** "35 graphs with 12 vertices" should point to the list
   (graphs tagged cover/noncover in the data file) as in Theorem 11.1(c). It may help the reader to
   say that 28 of the 35 are the triangle-free one-vertex extensions of Grötzsch and And(4)
   (I checked this with nauty), so only 7 are "new" obstructions.
7. **COSMETIC — file names.** The addendum refers to `data/no_schedule_12.txt` and
   `scripts/sinks.py`; in the material supplied they are `graphs/no_schedule_12_tags.txt`,
   `graphs/no_schedule_12.g6` and `code/sinks.py`. Harmless if the final repository uses the
   former names.
8. **COSMETIC — Definition.** It may be worth stating explicitly the two consequences of (S3)
   used in the proof: N(y) is independent, and w_u has no neighbour in N(y) other than u (see §2).
   The proof uses "w_u ∉ L" and "the w_u are pairwise different", and these two facts are exactly
   what makes the first and second steps independent.

## 4. Computations

Environment: `/opt/miniconda3/bin/python3`, nauty in `/opt/homebrew/bin`. At most 3 processes.

Files (all in `I/`):
- `sinkref.py` — graph6 reader/writer; `check_literal` (literal transcription of (S1), (S2),
  (S3) on a complete sequence: open = created strictly before and picked strictly after the
  creation of y, y excluded); `search` (DFS with memo of failed states; state = (picked set, open
  vertices in creation order); the pending "w before y" constraints of (S2) are recomputed from
  the state: an open y may be picked only if no open w with an open common neighbour u satisfies
  pos(u) < pos(w) < pos(y)); `orientation_props` (acyclicity, no shortcut, no triple diamond for
  the creation orientation). Mode `run` asserts the literal checker on every sequence found.
- `brute.py` — all sequences + literal checker, compared with `search` on all graphs with 3–5
  vertices: 0 disagreements (49 graphs).
- `fact99.py` — builds H₁ = C₁₂(2,3) and H₂ from the edge list of the text, checks the two
  sequences of the text, lists the creations at which a lower neighbour has an open upper
  neighbour, writes `H1.g6`, `H2.g6`.
- `orient.py` — backtracking search for a Hasse orientation without triple diamond (monotone
  pruning); `orient_check.py` — counts and brute-force validation; `cover_check.py` —
  cover/noncover classification of the 37 graphs.
- `relax.py` — the search with one clause of (S3) removed.
- `run_none.py`, `run12.sh` — run on `geng -t 12` split 0/2, 1/2.

Results:

```
fact99.py:
  H1 (True, [4, 10], 'ok')   orientation acyclic/no shortcut/no TD: (True, True, True)
     creations with an open upper neighbour of a lower neighbour: c2 [(0,[3])], c8 [(6,[3])],
     c4 [(6,[8])], c10 [(0,[2])], c9 [(0,[2]),(6,[8])]        -- exactly the text's list
  H2 (True, [8, 9, 10], 'ok') (True, True, True); g6 of H2 in the text labelling: K?`@F@wlEcBw
     c8 [(1,[5]),(2,[6])], c9 [(0,[4]),(2,[6])], c10 [(0,[4]),(1,[5])], c7 [(0,[4]),(1,[5]),(2,[6])]
  labelg: {H1, H2} = graphs of two_good_12.g6 (SAME_SET)

sinkref.py run (geng -q n, all graphs):
  n=1..7: total 1,2,4,11,34,156,1044; found 1,2,3,7,14,38,107; found_with_triangle 0; bad_orientation 0
sinkref.py run (geng -q -t n):
  n=8:  total=410    found=410
  n=9:  total=1897   found=1897
  n=10: total=12172  found=12172   (2 s)
  n=11: total=105071 found=105069  (77 s); bad_orientation=0
two_exceptions_11.g6: J?BD@g]Qvo? NONE, J?bFF`wN?{? NONE  (18 s)
no_schedule_12.g6 (38 min, 1 process): found=2 (K?`FE`wl?{Dg, K?`@F@wlEcBw), 35 NONE,
  bad_orientation=0. Sequence found for K?`FE`wl?{Dg:
  c0 c1 c2 c3 c6 c4 c5 c10 p10 p6 c8 p8 c9 p9 c7 c11 p11 p2 p4 p5 p7 p0 p1 p3

orient.py / orient_check.py:
  Grötzsch: Hasse orientations 0; And(4): Hasse orientations 176, without triple diamond 0
  backtracking = brute force 2^m on all 107 triangle-free graphs with <= 7 vertices (both counts)
  37 graphs: FOUND for exactly the two 'good' ones; NONE for the other 35;
  cover/noncover recomputed: 11 cover + 2 good are cover graphs, 24 noncover are not; all OK
  28 one-vertex triangle-free extensions of Grötzsch/And(4): all 28 among the 37 (all non-good)

relax.py (all graphs with 5 vertices): sequences for triangle-containing graphs exist when
  non-adjacency is dropped (e.g. DCc: c0 c1 p1 c2 p2 c3 c4 p4 p3 p0), none when distinctness or
  "w_u has no open upper neighbour" is dropped.

authors' code (code/sinks.py search), for comparison:
  geng 5,6,7: 14/34, 38/156, 107/1044 — identical graph by graph to mine for n = 7 (diff empty)
  geng -t 8, 9: 410/410, 1897/1897
  two_exceptions_11.g6: both NONE (14 s)
  sinks.py examples: see objection 1
```

Further results (completed):

```
geng -q -t 12 split 0/2 and 1/2 (run_none.py; literal checker asserted on every sequence found):
  part 0: total=537924 found=537907   (55 min)
  part 1: total=724256 found=724238   (75 min)
  together: 1 262 180 graphs, 1 262 145 with a schedule with sinks, 35 without;
  bad_orientation: 0; the 35 graphs without = (labelg) the 37 of no_schedule_12.g6 minus H1, H2.

authors' sinks.py search < no_schedule_12.g6 (28 min): 2 found, 35 NONE — identical, graph by
  graph, to my search; both of their sequences pass my literal checker (sinks [8, 9] and [8, 9, 10])
  and have acyclic, shortcut-free, triple-diamond-free creation orientations.

relax.py on graphs with 6 and 7 vertices: no triangle-containing graph gets a sequence when
  distinctness, or "w_u has no open upper neighbour", is dropped.
relax.py on Grötzsch and And(4):
  drop distinctness:                  both NONE
  drop "at most one open upper nbr" in (S3): both NONE
  drop "w_u has no open upper neighbour": BOTH GET A SEQUENCE (verified by a literal relaxed checker):
    Grötzsch J?BD@g]Qvo?: c0 c1 c2 c3 c4 c5 c6 c8 p8 c9 c7 p7 p5 p9 p6 c10 p10 p0 p1 p2 p3 p4
             (relaxed sinks [7]; fails the true definition at the creation of 7)
    And(4)   J?bFF`wN?{?: c0 c1 c2 c3 c4 c7 p7 c8 p8 c9 c10 c5 p5 p9 c6 p6 p1 p2 p10 p3 p4 p0
             (relaxed sinks [5, 6, 7]; fails the true definition at the creation of 5)
  Hence, if ZFC is consistent, the clause "w_u has no open upper neighbour" of (S3) cannot be
  dropped either (these graphs are not ω-forced under CH).
```

Not checked: I did not re-verify Fact 9.4 (schedules without sinks) as such, nor the
certificates stored by the authors in `data/`; I did not read `code/schedules.py` or
`code/orientations.py` in detail. My search for 12 vertices relies on the same kind of memoised DFS
as the authors'; its exhaustiveness is validated only by brute force on ≤ 5 vertices and by
agreement with the authors' independent implementation and with the orientation obstruction
(Prop. 9.8(b)) on all graphs tested.

## Code review of `code/sinks.py`

`check` is a faithful transcription of the definition (same reading of "open at that moment" as
mine). `find`: the conditions "≤ 1 open upper neighbour" and "w has no open upper neighbour" are
common to (S2) and (S3), so the early `continue` is correct; pending constraints are removed when
w is picked and block the pick of y; the sink branch is tried after the ordinary branch, with the
extra checks (all neighbours created; no neighbour picked is already excluded; ws distinct; ws not
adjacent to y). I found no bug. The only inaccuracy is the one in objection 1.
