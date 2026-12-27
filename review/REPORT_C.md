# Referee report C: PROOF.md, the Lean file, StatementCheck and seven_vertices.py

> Verbatim report of an AI referee (Claude Opus), 25 December 2026, on the version of the note
> before the revision described in [REVIEW.md](REVIEW.md). Line numbers and quotations refer to
> that version. Only local file paths have been shortened.

Object: the repository (PROOF.md, lean/Erdos597ThreeColourable.lean, lean/StatementCheck.lean, lean/make_statement_check.sh, scripts/seven_vertices.py). Nothing under publish/ or work/ was modified. Scratch files are in reviewC/ (indep_enum.py, checks.py, Check.lean, h783_joined.txt, lean_*.out).

## Verdict

I tried to break every step and found **no FATAL and no MAJOR problem**. Theorems A, B and C and Corollaries D and E are proved in ZFC as stated. The proofs use neither CH, MA nor the unrefereed preprints. Choice is used only in the usual ways (countable unions of countable sets, ℵ₁-recursions, dependent choice in Lemma 4.1). The Lean statement is exactly the Formal Conjectures statement with `CliqueFree 4` replaced by Mathlib's `Colorable 3`. It compiles with only the three standard axioms. The enumeration claims agree with an independent from-scratch enumeration and with nauty `geng -k`. I also looked hard for a conflict with the CH constructions of [HHKK1] and found none; details are in §1.D. All objections below are MINOR (wording, precision, documentation).

## 1. The written mathematics: step-by-step verdicts

Notation: OK means correct as written, and I checked it line by line.

### §1
- **Grid and stock order types.** OK. Lexicographic ω₁×ω₁ with the row compared first has type ω₁·ω₁ = ω₁². A stock is an ω-sum of uncountable subsets of ω₁, each of type ω₁, so its type is ω₁·ω. ω₁·ω = ω copies of ω₁ = ω×ω₁ with the ω-coordinate compared first. The orientation is right in both places, and the Lean `type_prod_lex` computations agree.
- **(1.1)** OK.
- **(1.2)** OK. A red stock is a red set of type exactly ω₁·ω, so a colouring with no such red set has a tight blue graph. *MINOR-1:* the justification given ("since a set that is uncountable in infinitely many rows contains a stock") is the direction that is **not** needed here. The fact used is "a stock has type ω₁·ω", stated in the sentence before.
- **(1.3)** OK in both directions. (⇐) A set uncountable in infinitely many rows contains a stock, so its type is at least ω₁·ω, and it is a subset of ω₁·ω. (⇒) The bound ω₁·(n₀+1)+ξ is right: the rows ≤ n₀ give at most ω₁·(n₀+1), and the countable rest is countable and comes after.

### §2
- **Lemma 2.1.** OK. Components are countable (AC). Each V_n meets uncountably many components. The recursion along e : ω₁ → N works. The arbitrary cardinality of the V_n is harmless.
- **Lemma 2.2.** OK. j(n) is well defined and < s. The maximality argument is right, including w ∈ V'_n itself. The set X = ⋃S_n is countable, and V''_n = V'_n∖X stays uncountable. Degrees into ⋃V''_n are countable as a countable union, so Lemma 2.1 gives a large independent set. S and its common neighbourhood are disjoint because there are no loops. The edge case s = 0 is fine.
- **Lemma 2.3.** OK. The maximal r_n exists because its size is ≤ k. A vertex v ∉ R has countably many "second-kind" neighbours in each Y'_m. Independence in C gives F(v) ∩ Z = ∅ (using v ∉ F(v)). *MINOR-13:* "row system with N countable" should be "N countably infinite" (row systems have infinite index sets). Only infinite N is used.

### §3
- **Lemma 3.1.** OK. The induction is right: K′ ⊆ N(v) gives v ∉ K′ and |K| = n, and the common neighbours lie inside D′.
- **(3.1)** OK.
- **Lemma 3.2.** OK.
  - The Claim: the stabilisation S′_m ⊆ S_m with M(x) = M_m is fine, since ω has countably many finite subsets. The choice of m_j avoiding finitely many indices is fine. Forward degrees are countable because m_j ∉ M(x). Backward degrees are countable by (ii) and (3.1), since S_{m_i} lies in an earlier row. Lemma 2.1 then gives an independent stock, contradicting (iii).
  - S¹ is a stock (M(x) is infinite and the slices are uncountable). It inherits (i)–(iii): its rows are subsets of the S_m, its edges are edges of Γ[S], and any stock inside S¹ lies inside S.
  - x ∉ S¹ (no loops), so |K| = n. K ⊆ S, so K really is a clique of Γ[S], and x is joined to K′ ∪ S′.
- **Proposition 3.3.** OK, and the dichotomy is exhaustive. Either some row has no uncountable independent set (Lemma 3.1 gives (a)), or Γ↓ is tight (giving (b)), or Γ↓ is not tight. In the last case a Γ↓-independent stock S has independent rows. Every Γ[S]-edge joins two rows and is not descending, so it is ascending, and (iii) holds by tightness of Γ. Lemma 3.2 then gives a clique plus a stock joined to it, so uncountably many **common** neighbours. Case (a) is right.

### §4
- **(4.1)** OK.
- **(4.2)** OK, including the "Consequently" sentence: remove the countably many rows where Z is uncountable and the rows ≤ c.
- **Lemma 4.1.** OK.
  - The negation is stated correctly. X₀ = 𝔾′ is full. Each X_{n+1} is full by the choice of U_n.
  - Rows strictly increase because U_{n+1} ⊆ X_{n+1} and every point of E_{X_n}(U_n) is in a later row ("later" is the right direction).
  - For m < n: y ∈ U_n ⊆ X_n ⊆ X_{m+1} = E_{X_m}(U_m) has countably many neighbours in U_m, and x ∈ U_m has countably many neighbours in U_n by (4.1). Lemma 2.1 gives an independent stock in 𝔾′, which is a contradiction. The recursion uses dependent choice.
- **Proposition 4.2.** OK.
  - c = sup a_n < ω₁, and c > a_n for every n. Each U_n^i ⊆ X is a slice, so each E_X(U_n^i) is small, and Z is small by (4.2).
  - "X∖Z above c" is full, hence uncountable, so y_{i+1} can be chosen distinct from the earlier y's. Then y_{i+1} ∈ X lies in a row > a_n and is not in E_X(U_n^i), so U_n^{i+1} is uncountable.
  - S is a stock in rows a_n < c, and the y's lie in rows > c, so they are disjoint from S and adjacent to all of S. The edge case s = 0 is fine.
- **The Erdős–Hajnal remark.** OK.

### §5
- **Theorem A.**
  - Case (a): K has s+t vertices, and its common neighbours lie outside K (no loops). The three parts are disjoint and every cross pair is adjacent. OK.
  - Case (b): (Δ,(S_n)) is a tight row system. A set uncountable in infinitely many S_n contains a stock inside 𝔾′, because the S_n lie in strictly increasing rows. Lemma 2.2 applies with U = S. T ∩ C = ∅ (no loops), and y_i ∉ S (adjacent to all of S). Every cross pair is adjacent in Δ ⊆ Γ. OK.
  - s = 0 (Proposition 4.2 with s = 0) and t = 0 (Lemma 2.2 with s = 0) are fine.
  - χ ≤ 3 ⇒ G ⊆ K_{n,n,n} ⊆ K_{n,n,ℵ₁}. OK.
- **Theorem B.** OK. The case n = s+h is handled. In case (b), (Δ,(S_n)) has independent rows because Δ has no same-row edges, and the ω-forced definition applies to Δ. "G with independent A is a subgraph of K̄_{|A|} + (G − A)" is OK: map A to the apex vertices; G has no edges inside A, and every other edge is present. The equivalence of the two formulations is OK in both directions, and s = 0 is fine.

### §6
- **Definition of ω-forced.** The §0 and §6 versions agree. OK.
- **Proposition 6.1(a).** OK in both directions. Forward: Lemma 3.1 if some row has no uncountable independent set; otherwise independent subrows and (1.1). Converse: ℵ₁-subsets, a bijection onto ω×ω₁, and the observation that tightness transfers. (b) is only quoted.
- **Theorem 6.2.**
  - Properties 1, 2 and 5: OK.
  - Property 3: OK. M is finite (otherwise a copy of H₁ whose v₁-image lies outside R). Lemma 2.3 is applied to the rows V_n ∩ R, n ∉ M, which are uncountable. ψ(H₂) ⊆ Z and F(x) ∩ Z = ∅ give φ_x(H₁) ∩ ψ(H₂) = {x}.
  - Property 4, Case α: OK. H′ is the one-sum of H with K₂ at c and then at d. Its image lies in N(v), and v is not in the image.
  - Claim 1: OK. The out-degree of n is |r_n ∩ K| and the in-degrees are finite by assumption. A locally finite infinite graph has an infinite independent set. The nested K_i and the tower property both check out (k_j ∈ K_{j−1} ⊆ K_i gives k_i ∈ r_{k_j}).
  - Claim 2: OK. No edges in either direction between T′_{j_i} and T′_{j_{i′}}, because of the symmetry of adjacency.
  - Claim 3: OK. Q_t is uncountable because y_{t+1} ∈ T_{n_{t+1}} is heavy to V_{n_t}, and we remove only a countable set.
  - Final step: OK. The image of the edge cd lies in two different rows t ≠ t′, so x_t ≠ x_{t′}. The inner vertices are distinct and lie outside ⋃Q.
- **Proposition 6.3.**
  - Θ(s,m) is well defined up to isomorphism (a, b ∈ P are interchangeable), and Θ(2,1) ≅ C₅ (checked by computer).
  - (a) Case α: OK. Θ − a is K_{s−1,m} plus the pendant path b–w–u, so it is bipartite.
  - (a) Case β: OK. Lemma 2.2 with s−1 gives S and D. t′ ≠ t. x_t ∉ ⋃Q, so |P| = s. The path x_t–z–x_{t′}–p has inner vertices outside ⋃Q, and x_{t′} ≠ x_t.
  - (b): OK. The thin-invariant survives each rule: 2-connected subgraphs cannot cross a cut vertex, and in the pentagon case minimum degree ≥ 2 forces p, q, r with all their edges. Θ(s,m) with s, m ≥ 2 is 2-connected, contains a C₅ and is not thin. I checked the degree-2 vertices and their neighbours as listed.
- **6.4.** OK. C₅ is K₂ with a pentagon glued on. For C_{2j+1}, j ≥ 3: (2j−3)+4 = 2j+1. Triangle-freeness is preserved by every rule.
- **Question 6.5.** The statements are correct (Petersen: 3-regular, so not thin).

### §7
- **Corollary D.** I checked these facts by computer (reviewC/checks.py):
  - Moser spindle as described: 7 vertices, 11 edges, ω = 3, χ = 4. {b,e} is independent, and spindle − {b,e} is the 5-cycle a–c–d–g–f.
  - M(C₅) as defined is isomorphic to the Grötzsch graph (networkx `mycielski_graph(4)`): 11 vertices, 20 edges, ω = 2, χ = 4. Removing the 5 shadow vertices leaves C₅ ∪ K₁.
  - K̄_s + C_{2k+1} (s = 1, 2, 3; k = 2, 3) has ω = 3 and χ = 4.
  - The Mycielskian argument (A = shadows; M(H) − A = H ∪ K₁, which is ω-forced by Property 2) is OK.
- **Fact 7.1.** OK. Using the networkx atlas, I checked that the non-bipartite triangle-free graphs on ≤ 6 vertices are exactly C₅, C₅∪K₁, C₅ + pendant edge and Θ(2,2), and that the "two neighbours" case is isomorphic to Θ(2,2). *MINOR-3:* the bracket omits two trivial points: why a non-bipartite graph has a 5-cycle (a shortest odd cycle has length 5 because 3 < length ≤ 6), and that on 5 vertices G = C₅.
- **Corollary E.** The deduction is airtight. If G has a triangle, the independent set A that meets all triangles is non-empty, so G − A has ≤ 6 vertices and is triangle-free. If G is triangle-free with 7 vertices, a single vertex is used. Fact 7.1 then makes G − A ω-forced, and Theorem B applies (s = 0 is allowed). *MINOR-5:* the parenthetical "(Graphs with at most six vertices are also covered: A may be empty …)" is confusing. Suggested wording: "if A = ∅ (G triangle-free with ≤ 6 vertices), use Theorem B with s = 0".
- **C̄₇.** OK. Computer check: the exception is isomorphic to the complement of C₇, which is isomorphic to C₇² (by hand, i ↦ 2i maps differences {±1,±2} to {±2,±3}). ω = 3, χ = 4, α = 2, and no independent set meets all triangles. The "Why C̄₇ is not covered" paragraph is right; singletons are covered since {i} ⊆ {i, i+3}.
- **7.2 and the 11-vertex example.** OK. Computer check: 11 vertices, ω = 3, χ = 4, no independent set meeting all triangles. The argument "must contain both hubs" is right. *MINOR-4:* "not covered by Theorem B directly" (and "Why C̄₇ is not covered") should say "not covered by Theorem B with any ω-forced graph known in ZFC". Under MA(ℵ₁) every finite graph is ω-forced, so Theorem B covers these graphs there. What fails in ZFC is that G − A contains a triangle, and such a graph cannot be shown ω-forced in ZFC (CH).
- **Lemma 7.3 and the Appendix.** OK.
  - Fat sets have a subset of type ω₁², and (†) follows.
  - 𝔾∖R is not fat, so I is uncountable.
  - Double thinning gives Y_a, r_a, I′ and ρ.
  - The choice of a_η: P_ξ ∩ ρ = ∅, so only countably many rows are excluded.
  - Conditions (1)–(3) each exclude countably many points. In (3), every y ∈ P_ξ lies outside r_{a_η}: by the choice of a_η if y came earlier, and by (2) otherwise.
  - (1)+(3) give F(x) ∩ Z = ∅ for x ∈ Z. Z is fat: there are uncountably many distinct rows a_η, each holding the uncountable set {z_ξ : e(ξ) = η}.

### §0 Remarks and consistency with [HHKK1]
- **Remark 1** describes [HHKK1] accurately (h783 checked):
  - Prop. 5.3: no copy of F = K_{2,2,2} with parts {x,p}, {y,z}, {q,w} whose six image rows strictly increase in the order x<y<p<q<z<w.
  - Lemma 6.1: a finite K₄-free H₀ in which every linear order contains an order-preserving copy of F.
  - The 3-colourability argument is correct: an octahedron has independence number 2, so in any proper 3-colouring the colour classes are exactly the parts. With interval colour classes, x<y<p forces y into the class of x, which is impossible.
- **Remark 2** is correct. K_{s,t,ℵ₁} has no K_{ℵ₀,ℵ₀}: both infinite sides would meet the independent ℵ₁-part. Remark 3 is OK (quoted).

### 1.D Attempted refutation of Theorem A via [HHKK1]
- **CH graph G (§4 of [HHKK1]).** Every edge joins (a,b) and (r,s) with a < r < s < b, so in the note's terms **all edges are descending**. Each vertex has at most one neighbour in each later row (Lemma 4.1(ii)). G is K₄-free (Prop. 5.4), so case (a) of Proposition 3.3 with n = 4 cannot happen. Theorem A therefore produces K_{2,2,ℵ₁} through case (b), which forces a definite shape:
  - C ⊆ S_n lies in **one** row a_n.
  - T must lie in rows **after** a_n: a vertex of T in an earlier row would have uncountably many neighbours in a later row, contradicting Lemma 4.1(ii).
  - y₁, y₂ lie in rows > c.
- Any octahedron taken from this copy has its C-part in a single row, and its parts are consecutive in the row order. Prop. 5.3 forbids only six distinct rows in the interleaved order, so it does not apply.
- I checked the selection constraints. Lemma 5.1 puts the y's before the t's in Γ(c). Lemma 5.2 requires e_{r_y}(a_n) < e_{r_y}(r_t). These are acyclic and give no contradiction. W₅ = K₁ + C₅ (Theorem B) with the hub on top gives monotone constraints e_{r_y}(lower) < e_{r_y}(higher), also consistent.
- **ZFC graph G\* (§3 of [HHKK1]).** It visibly contains K_{2,2,ℵ₁}, e.g. {(3,50),(4,40)}, {(1,100),(2,99)}, {(0,b) : b > 100}. It also contains large cliques with uncountable common neighbourhoods. This is consistent with "every nonempty induced subgraph has a vertex of countable degree", since the vertices in the big part have finite degree inside the copy.
- **Other negative results.**
  - CH ⇒ ω₁·ω ↛ (ω₁·ω,3)²: consistent, since every graph shown ω-forced is triangle-free, and Theorem A really needs ω₁ rows (Lemma 4.1 fails with ω rows).
  - ω₁² ↛ (ω₁·ω,4)²: consistent, since K_{s,t,ℵ₁} is K₄-free.
  - ω₁² ↛ (ω₁·ω,K_{ℵ₀,ℵ₀})² (CH): consistent, since K_{s,t,ℵ₁} contains no K_{ℵ₀,ℵ₀}, and the proof of Proposition 4.2 breaks for infinite s (a decreasing ω-sequence of uncountable sets can have countable intersection).
- **Conclusion: no contradiction found.**

## 2. Does the note say what it proves?
- Theorems A–C and Corollaries D–E are stated precisely, and the proofs prove exactly these statements. No hidden CH/MA. [BH87]/[Ba89] are used only in Remarks, Proposition 6.1(b) and the "best possible" sentence in Question 6.5, as the note says. "ZFC" is justified everywhere it is written.
- The §0 counts are confirmed independently: 1, 2, 4, 10, 29, 120, 685 (851 in all); 832 three-colourable; 19 of chromatic number 4 (1 on six vertices, which is W₅: degrees 5,3,3,3,3,3 and 10 edges; 18 on seven); exactly one exception, C̄₇.
- *MINOR-10:* the heading "Theorem C (which graphs are ω-forced)" reads like a characterisation, but it gives sufficient conditions only.
- *MINOR-11:* "the smallest K₄-free graph for which we do not know the answer" (Question 7.4) is true by number of vertices: it is the unique undecided K₄-free graph on ≤ 7 vertices. Say "on the fewest vertices", since "smallest" could be read as "fewest edges", which I did not check for 8+ vertices.
- *MINOR-6:* lines 501–503 say "the same script confirms … the wheel W₅". The script reports counts only and does not identify W₅. It does identify C̄₇ via the printed edge list. I verified independently that the 6-vertex graph is W₅.

## 3. The script
- **Code review.** No bugs found.
  - The K₄-filter, the triangle masks, the independence test (r ≥ 2) and the 3-colouring (fixing c[0]=0 is a valid symmetry reduction) are all correct.
  - The orbit computation (the sum of distinct powers of 2 equals the OR) is correct.
  - Non-3-colourable graphs are asserted to be 4-colourable, and the assertions pass.
  - *MINOR-6b:* the docstring criterion says "G − A … has at most six vertices", but the code does not enforce this (A = ∅ is accepted for triangle-free 7-vertex graphs). This is harmless because PROOF replaces A by a single vertex, but the docstring should match.
- **Output.** Run on 2026-12-25, 1.2 s:
```
n = 1: K4-free graphs up to isomorphism: 1; 3-colourable: 1; chromatic number 4: 0; without independent set meeting all triangles: 0
n = 2: ... 2; 2; 0; 0
n = 3: ... 4; 4; 0; 0
n = 4: ... 10; 10; 0; 0
n = 5: ... 29; 29; 0; 0
n = 6: K4-free graphs up to isomorphism: 120; 3-colourable: 119; chromatic number 4: 1; without independent set meeting all triangles: 0
n = 7: K4-free graphs up to isomorphism: 685; 3-colourable: 667; chromatic number 4: 18; without independent set meeting all triangles: 1
    exception: 14 edges, degrees [4, 4, 4, 4, 4, 4, 4], 360 labelled copies (automorphism group of order 14)
      edges:     [(0, 3), (0, 4), (0, 5), (0, 6), (1, 2), (1, 4), (1, 5), (1, 6), (2, 3), (2, 5), (2, 6), (3, 4), (3, 6), (4, 5)]
      non-edges: [(0, 1), (0, 2), (1, 3), (2, 4), (3, 5), (4, 6), (5, 6)]
total number of K4-free graphs on at most 7 vertices: 851
```
  The non-edges form the 7-cycle 1-0-2-4-6-5-3-1, so the exception is C̄₇.
- **Independent re-derivation** (reviewC/indep_enum.py, written from scratch: vertex extension plus a brute-force canonical form, backtracking colouring, direct search for an independent set meeting all triangles; 6 s):
  - n=1..7: K₄-free classes 1, 2, 4, 10, 29, 120, 685 (total 851).
  - 3-colourable: 1, 2, 4, 10, 29, 119, 667 (total 832). χ = 4: 0, 0, 0, 0, 0, 1, 18. All are 4-colourable.
  - The only graph without an independent set meeting all triangles is one 7-vertex graph, isomorphic to C̄₇ = C₇² (networkx check).
  - Cross-check: `geng -k -u n` (nauty) gives 1, 2, 4, 10, 29, 120, 685. I believe this is OEIS A052450, but I quote it from memory.

## 4. The Lean file
- **Forbidden constructs.** Grep finds no `sorry`, `admit`, `axiom` declarations, `native_decide`, `unsafe`, `opaque`, `implemented_by`, `macro`, `notation`, `syntax`, `elab`, `set_option` or `attribute`.
  - There are two `private instance`s: `Countable V` and `Infinite V`, for V = ω.ToType. Both are true and are instances of subsingleton classes, so they cannot change any meaning.
  - `private abbrev W/V` and `private def Pattern/HasTri/HasClique/Thick/nxt` appear only in proofs. In the public theorems the binder `W : Type` shadows the private `W`. The `pp.explicit` print of `erdos_597_finite_of_colorable_three` mentions only `OrdinalGraphRamsey`, `Ordinal.omega 1`, `omega0`, `HPow`/`HMul` and `G`. The universe is `Type` = `Type 0`, as in Formal Conjectures. Nothing redefines Mathlib or Formal Conjectures notions.
- **What is proved, in plain words.** For every finite type W and every simple graph G on W that has a proper colouring with 3 colours (Mathlib `G.Colorable 3 := Nonempty (G.Coloring (Fin 3))`): for every pair of complementary graphs red and blue on the ordinal (ω₁)² (as a type), either some red clique has order type ω₁·ω, or there is an injective map W → (ω₁)² sending G-edges to blue edges. This is `Erdos597.erdos_597.variants.finite` with `G.CliqueFree 4` replaced by `G.Colorable 3`. Confirmed.
- **Compilation of Erdos597ThreeColourable.lean** (`lake env lean`, 28 s, exit 0). Output, exactly:
```
'ThreeCol597.erdos_597_finite_of_colorable_three' depends on axioms: [propext, Classical.choice, Quot.sound]
'ThreeCol597.erdos_597_finite_of_apex_bipartite' depends on axioms: [propext, Classical.choice, Quot.sound]
'ThreeCol597.exists_apex_of_card_le_five' depends on axioms: [propext, Classical.choice, Quot.sound]
'ThreeCol597.erdos_597_finite_of_card_le_five' depends on axioms: [propext, Classical.choice, Quot.sound]
```
- **Compilation of StatementCheck.lean** (95 s, exit 0). There are 14 style-linter warnings ("This file has more than one module docstring", at lines 316, 539, 541, 563, 639, 684, 737, 749, 818, 843, 1109 and others), no errors, and the same four axiom lines.
  - StatementCheck.lean is in sync with the main file: the diff consists of the import plus the three generated examples only.
  - Toolchain: leanprover/lean4:v4.36.0 (this matches §8). Formal Conjectures commit 39b095d9 (22 Dec 2026).
- **Remark on StatementCheck.** Example 1 (FC ⇒ ours) pins the *conclusion* definitionally. Taken alone it would also accept a stronger hypothesis such as `Colorable 0`. Example 2 (literal `G.Colorable 3` ⇒ FC's conclusion, written in FC's own context) together with the explicit print fixes the hypothesis. *MINOR-12:* §8 could say this.
- **§8 against the file.** All the named lemmas exist and play the roles claimed (row_clique = 3.1, stock_sparse/stock_clique = 3.2, reduction = 3.3, lemmaAB = 4.1, tops = 4.2, max_heavy/heavy_or_pat = 2.2, sparse_in = 2.1, core/tri_or_pattern = Theorem A). The two differences are described accurately. *MINOR-8:* other small differences are not mentioned:
  - Formal case (a) is only "a 3N-clique exists", and `stock_clique` returns only the clique (no stock joined to it).
  - Lemma 2.2 is applied to an auxiliary graph E″ in which both endpoints must be joined to the s top points.
  - lemmaAB assumes "no same-row edges + countable forward degrees" rather than "descending".
  - (1.2) corresponds to `red_of_pattern`.
- *MINOR-7:* the "not formalized" paragraph should also list the **infinite form of Theorem A** (K_{s,t,ℵ₁}), Lemma 2.3, Proposition 6.1 and Remark 2. It should also pin the Formal Conjectures commit (hence the Mathlib version).
- *MINOR-9:* PROOF line 136 points to `lean/README.md` and `NOTICE`, which are stale. Make sure they are rewritten.

## Objections (all MINOR)
1. §1, (1.2): the "Since …" clause gives the irrelevant direction; the fact needed is "a stock has type ω₁·ω".
2. §1: "tight" is used both for graphs on 𝔾′ and for row systems. The two agree here, but it is worth one sentence.
3. Fact 7.1: say why there is a 5-cycle (a shortest odd cycle has length 5) and handle the 5-vertex case (G = C₅).
4. §7.2 and the "Why C̄₇" paragraph: "not covered by Theorem B" should read "not covered with any ω-forced graph known in ZFC" (under MA everything is covered).
5. Corollary E: the parenthetical about A = ∅ is confusing; reword.
6. Lines 501–503: the script does not identify W₅. The script docstring's "≤ six vertices" is not enforced in the code (harmless).
7. §8: list the infinite form of Theorem A, Lemma 2.3 and Proposition 6.1 among the unformalized results; pin the Formal Conjectures/Mathlib commit.
8. §8: mention the further minor formal/paper differences listed in §4 above.
9. Line 136: refers to stale lean/README.md and NOTICE.
10. Theorem C heading suggests a characterisation.
11. Question 7.4: "smallest" should be "on the fewest vertices".
12. §8: StatementCheck example 1 fixes only the conclusion; example 2 is what fixes the hypothesis.
13. Lemma 2.3: "N countable" should be "N countably infinite".

## Not checked
- The statements of [BH87], [Ba89] and [EH71], which are only quoted. Lemma 7.3's attribution and the whole "Prior work" and novelty section, apart from the mathematical remarks above.
- The correctness of [HHKK1] and [HHKK2] themselves. I read [HHKK1] §§3–6 for the consistency check, and [HHKK2] Lemmas 2.2–3.1 only to compare them with §§3–4 of the note.
- The Lean proofs line by line, including the finite lemmas at lines 849–1030. I relied on kernel checking after verifying the statements, definitions and the absence of escape hatches.
- Whether "To our knowledge no graph of chromatic number 4 had been shown…" is true in the literature.
- The 8-vertex graphs (relevant only to the reading of "smallest" in Question 7.4).
