# Referee report E: the revised note (Erdős 597, finite case)

Repository: `~/erdos-mining/publish/erdos-597-three-colourable/` (nothing in it was modified).
Scratch: `SP/reviewE/` (proof.diff, compile_main.txt, compile_check.txt, sv.out, ie.out,
gen/ = regenerated StatementCheck, scripts/checks.py).

## Overall answer

I found no FATAL error, and no error in the mathematics the revision added. Every derivation I was
asked to attack holds:
- the chromatic-number claim for graphs on ω₁²;
- the "short argument" for K_{1,t,ℵ₁};
- the infinite-rows claim for sets of type ≥ ω₁·ω;
- the incomparability with Yu's target;
- the colouring-number remark and the complete ω-partite counterexample;
- the derivations of Theorems A and B for s = 1 in the remark after Proposition 4.2;
- Fact 7.1, Corollary E, "Why C̄₇", the 11-vertex example.

REVIEW.md is right that referee D's justification of M2 was wrong, and its replacement argument is
correct.

The attributions I could check against the scans are faithful. This covers [EH71] Theorem 5, (4.3)
and its use in Case 1, Theorem 1 and Corollary 1; [EH66] Corollary 5.6 and Col; [Er87]; [CGW]
Fact 1.1 and p. 5; Komjáth Problems 13 and 46; [HHKK1]; [HHKK2]; rpinho; White–Claude; oneski.

What remains is one editorial defect that must be fixed before publication (a placeholder in
REVIEW.md) and a set of MINOR and COSMETIC problems:
- a novelty statement that is too broad: Theorem A is symmetric in s and t;
- one citation still weaker than the text around it (Proposition 6.1(b));
- one statement about [Yu2] that no source the authors read supports, and that may have been
  moved from [Yu3] by mistake;
- a wrong formula in README.md (odd wheels without k ≥ 2);
- small inconsistencies between files.

Both Lean files compile with exactly the advertised output. The generated check equals what the
generator produces. The SHA-256 matches. Both scripts reproduce the counts.

## Objections (most severe first)

### E1. MAJOR (editorial, must fix before publishing): REVIEW.md contains a placeholder and announces a pass that is not there
- *Location:* `review/REVIEW.md`. Lines 5–6 say there was "a short confirmation pass after the
  revision". Lines 149–151 are "## Confirmation pass / CONFIRMATION_PLACEHOLDER".
- *Also:* README.md, file table, describes REVIEW.md as "four AI referees, two rounds", which does
  not mention that pass.
- *Fix:* fill in the section with what the confirmation pass actually found (e.g. this report),
  or delete the section and the sentence on lines 5–6. Then make the README file table agree.

### E2. MINOR: "the new cases are s ≥ 2" is too broad, because Theorem A is symmetric in s and t
- *Problem:* K_{s,t,ℵ₁} = K_{t,s,ℵ₁}. So K_{s,0,ℵ₁} = K_{s,ℵ₁} is classical ([EH66], as the note
  itself says), and K_{s,1,ℵ₁} = K_{1,s,ℵ₁} is the classical s = 1 case. The new instances are
  exactly those with min(s, t) ≥ 2.
- *Location 1:* PROOF.md §0 after Theorem A ("The new cases are s ≥ 2").
- *Location 2:* PROOF.md "What is new" item 1 ("the relation for K_{s,t,ℵ₁} with s ≥ 2").
- *Location 3:* README.md §1 Theorem A, §3 item 1, and the Spanish summary ("lo nuevo es s ≥ 2").
- *Same issue, cosmetic, for Theorem B:* the instances with H bipartite are 3-colourable, hence
  already in Theorem A. Instances with H edgeless are K_{s,h}, which is classical.
- *Fix:* write "s, t ≥ 2". For Theorem B, optionally write "new for s ≥ 2 and H non-bipartite".

### E3. MINOR: Proposition 6.1(b) cites [EH71] for a CH statement that [EH71] proves under GCH
- *Location:* PROOF.md §6, proof of 6.1(b): "CH gives ω₁·ω ↛ (ω₁·ω, 3)² [EH71]".
- *Evidence:* EH71 p. 173, §2 "Some negative results using G.C.H.": Corollary 1 says "Assume
  G.C.H. and ρ < ω_{η+1}. Then ω_{η+1}ρ ↛ (ω_{η+1}ω_η, 3)²". Under CH alone the statement needs
  Larson's theorem (𝔡 = ℵ₁ suffices), as quoted in [CGW, Fact 1.1](3). Remark 3 and "Prior work"
  say this correctly; 6.1(b) drops it.
- *Fix:* "CH gives ω₁·ω ↛ (ω₁·ω, 3)² ([EH71] under GCH; [CGW, Fact 1.1] under 𝔡 = ℵ₁)".

### E4. MINOR: statements about Yi Yu's papers that the authors could not verify, and one that may be misattributed
- *Location:* PROOF.md "Recent work", Yu bullet.
- *What the note says:*
  - "according to the paper, result and proof were produced by AI models …";
  - "In its discussion section [Yu2] says that the general finite K₄-free problem remains open and
    that its argument does not settle K₂,₂,₂".
- *Evidence:* REVIEW.md admits that "the quotations from the papers of Yi Yu were supplied by the
  referee". Referee D's report attributes the AI-production statement to "the Zenodo records", not
  to the paper. It attributes "the full finite problem remains open" to **[Yu3]**: see REPORT_D,
  table row "Yu3: … finite problem open | Accurate", and the pre-revision PROOF, "[Yu3] states that
  the full finite problem remains open".
- *What the revision did:* it moved that statement to [Yu2] and added a location ("discussion
  section") that appears in no source in the repository.
- *My attempt:* I could not re-fetch Zenodo (HTTP 403 "unusual traffic" for all three records).
- *Same issue, smaller:* the Plasma acceptance of [HHKK1] and [HHKK2] "on the basis of reviews by AI
  models" comes from referee D. The Plasma pages are not among the sources REVIEW.md says the
  authors read, although the local Plasma copy does support it.
- *Fix:* read [Yu1]–[Yu3] and check each sentence. Until then, write "[Yu2] says that its argument
  does not settle K₂,₂,₂; [Yu3] says that the finite problem remains open (as quoted by referee D)",
  and "according to its Zenodo record" for the AI-production statement.

### E5. MINOR: README.md writes the odd wheels as K₁ + C_{2k+1} without k ≥ 2
- *Location:* README.md §1, Corollary D: "the odd wheels K₁ + C_{2k+1}".
- *Problem:* for k = 1 this is K₄, for which the relation fails under CH ([BH87]). PROOF.md has
  "(k ≥ 2)".
- *Fix:* add "k ≥ 2". The README bullet also omits K̄_s + C_{2k+1}; add it if the bullet is meant
  to summarise Corollary D.

### E6. MINOR: the credit to [HHKK2] for Proposition 4.2 understates their remark
- *Location:* PROOF.md, the parenthesis after Lemma 4.1 ("The first step of the next proof, the
  choice of one point y₁, is the remark that follows that lemma"); "Prior work" ("the first step of
  our Proposition 4.2 is the remark …"); the remark after Proposition 4.2 ("What Proposition 4.2
  adds is the iteration").
- *Evidence:* the remark after Lemma 3.1 of [HHKK2] (h584.txt, after the proof of Lemma 3.1)
  reads: "for **any countable family** of thick slices of X one can exclude one small set and
  require every remaining point above the slices to have uncountably many positive neighbors in
  each of them". The slices U_n^i of the iteration are thick slices of X. So **every** step of the
  recursion in the proof of Proposition 4.2 is that remark applied to (U_n^i)_n, not only the first.
- *What is genuinely new:* the observation that s steps give a common stock, and its combination
  with Lemma 2.2. "Prior work" phrases this fairly ("What we add is the observation …").
- *Fix:* "each step of the recursion is an application of the remark that follows their Lemma 3.1
  (the first step is also classical, [EH71, (4.3)])". In the remark after 4.2, "What
  Proposition 4.2 adds is the iteration" would better read "What is added is the observation that
  the step can be iterated".

### E7. MINOR: "follows from results of 1966–71" hides two lemmas of the note
- *Location:* PROOF.md "Prior work", third classical bullet ("**the relation for every finite graph
  that becomes bipartite after the deletion of one vertex follows from results of 1966–71**");
  README §3.
- *Evidence:* the argument needs two lemmas of the note besides [EH66] and [EH71, (4.3)]:
  - Lemma 3.1 (a finite Dushnik–Miller argument);
  - Lemma 2.3, through the remark after Lemma 2.3. Inside a set of type ω₁·ω, i.e. with ω rows,
    [EH66] applies only via the colouring number, and the note proves that a tight row system has
    Col > ℵ₀ using Lemma 2.3, which carries no classical citation.

  The derivation itself is correct, and I checked it. (Case split: either some row has no
  uncountable independent subset, and Lemma 3.1 gives K_{1+t} with ℵ₁ common neighbours; or one
  passes to independent I_a, 𝔾′ ≅ ω₁² row by row, (4.3) with μ = ω₁·ω gives a vertex whose
  neighbourhood has type ≥ ω₁·ω, hence contains a stock, and the stock is a tight row system, so
  Col > ℵ₀ and K_{t,ℵ₁} ⊆ N(v).)
- *Fix:* "follows, by a short argument using two standard lemmas (Lemmas 2.3 and 3.1), from results
  of 1966–71".

### E8. COSMETIC: lists of ingredients that disagree with each other
- PROOF.md "What is new" item 2 ("For s = 1 it follows from [EH71, (4.3)] and the definition of
  ω-forced") and item 4 ("The odd wheels need only [EH71, (4.3)] and item 3") omit Lemma 3.1. The
  remark after Proposition 4.2 correctly lists it (for the case of a row without an uncountable
  independent subset). §0 Theorem B ("a direct consequence of the neighbourhood theorem") likewise.
  *Fix:* add "and Lemma 3.1".
- PROOF.md §0, Theorem C: "The new part of Theorem C is everything beyond rule 1". That literally
  includes the trivial rules 2 and 5. Also, the one-sum closure for ω-forced graphs (rule 3) is the
  ω₁·ω analogue of Lemma 7.3, which is credited to White–Claude, although it is proved by a
  different method (Lemma 2.3 instead of a conflict graph with de Bruijn–Erdős).
  *Fix:* "The new parts are rules 3 and 4, and Proposition 6.3" and, in 6.2 Property 3, one
  sentence comparing with Lemma 7.3.
- PROOF.md "Prior work": "(1.2), (1.3) and (4.2) are theirs". (1.3) is about ω × ω₁; [HHKK2, §2]
  and [HHKK1, Lemma 2.1] are about ω₁ × ω₁. The argument is the same, but it is not literally
  theirs. *Fix:* "(1.3) is the analogue for ω₁·ω".

### E9. COSMETIC: definition of colouring number
- *Location:* PROOF.md, remark after Lemma 2.3: "The colouring number is at most ℵ₀ **if** the
  vertex set has a well-ordering …".
- *Problem:* the argument uses the converse ("otherwise take such a well-ordering"). By [EH66, §1
  and Definition 2.9], Col is the least α for which such a well-ordering with fewer than α smaller
  neighbours exists, so the statement is an "if and only if".
- *Fix:* "if and only if".

### E10. COSMETIC: small inaccuracies in REVIEW.md
- *Round-2 summary:* "Referee D showed that the case s = 1 of Theorem A **and of Theorem B** …".
  D never mentions Theorem B. The Theorem B remark is the authors' own (correct) extension.
- *D-m5 row:* "Each recent source now carries the description given by its own authors". [Li],
  Chan Tin Ping and the oneski dossier carry none, and the [Yu1] description was supplied by the
  referee (E4).
- *B4 row:* "import + verbatim copy + three examples". The copy is verbatim except for one inserted
  `set_option` line, as lean/README.md and the generator say correctly. NOTICE has the same slip
  ("which contains a verbatim copy of it").
- *C6 row:* "the script now checks … that the exception is the complement of C₇". The script prints
  that line only if the test succeeds; it does not `assert` it. The W₅ check is an assert.
  *Fix:* add an assert, or write "reports".

### E11. COSMETIC: Lean-related text
- PROOF.md §8 quotes the main statement as `OrdinalGraphRamsey ((ω_ 1) ^ 2) ((ω_ 1) * ω) G`. The
  file, README.md, lean/README.md and Formal Conjectures all have `^ (2 : ℕ)`. Copy it exactly.
- PROOF.md §8 and lean/README.md both list five "differences", but the lists differ:
  - lean/README merges PROOF's items 1 and 2;
  - lean/README adds the enumerations `e i` in `reduction`.
  Neither list mentions that `stock_sparse`/`stock_clique` assume "countably many neighbours in
  each earlier row" (`hback`) instead of "every edge ascending". Harmonise the two lists.
- lean/README.md says the main file "takes about one minute". It took 24 s here (PROOF: "about
  30 s" in the referee brief). Harmless.
- Lean file line 842: the section heading still reads "All graphs on at most five vertices",
  without "K₄-free". B6 is fixed in the docstrings but not in this heading.

### E12. COSMETIC: "cannot be proved ω-forced in ZFC"
- *Location:* PROOF.md, "Why C̄₇ is not covered", and 7.2.
- *Problem:* this is relative to Con(ZFC).
- *Fix:* add "(if ZFC is consistent)", as in the header.

## Task 3: were the objections resolved?

Caveat: `SP/herr/PROOF_antes_revision_CD.md` is **not** the text C and D read. Its §0 and §1 are
identical to the current file, and they already contain the fixes for C1, C2 and C10 and the
sentence "The case s = 1 is not new" (diff starts at line 107). Yet C quotes the old Theorem C
heading, and D's M1 presupposes that §0 credited s = 1 only to [Yu1] and [HHKK2]. So for §0 and §1
I judged against the objections' own quotations, not against the diff.

| # | Verdict | Comment |
|---|---|---|
| C1 | (a) resolved | §1: "Since a stock has order type ω₁·ω". |
| C2 | (a) | Sentence present. It proves the direction that is used. |
| C3 | (a) | Fact 7.1 bracket now complete. I re-checked it. |
| C4 | (a) | "Why C̄₇" and 7.2 reworded; correct (E12 cosmetic). |
| C5 | (a) | Corollary E proof reworded; airtight. |
| C6 | (a) | W₅ is asserted. The C̄₇ identification is printed but not asserted (E10). Docstring fixed. |
| C7 | (a) | Commit pinned; the "Not formalized" list is complete. |
| C8 | (a) | Differences 2, 4, 5 and `red_of_pattern` added; lean/README's list differs (E11). |
| C9 | (a) | lean/README rewritten; NOTICE correct. |
| C10 | (a) | "(sufficient conditions …)". |
| C11 | (a) | "the only K₄-free graph with at most seven vertices …". |
| C12 | (a) | §8 and lean/README explain examples 1 and 2 correctly. |
| C13 | (a) | "N countably infinite". |
| D-M1 | (a), with E6 | s = 1 now credited to [EH71, (4.3)] in §0, Prior work, the remark after 4.2, What-is-new. The HHKK2 credit for the iteration is still understated (E6). |
| D-M2 | (d) resolved, with a correct correction | REVIEW is right: D's pigeonhole fails with ω rows (row n may use colour n). The complete ω-partite graph with uncountable parts is tight with χ = ℵ₀. The colouring-number replacement is correct and matches [EH66, Cor. 5.6]. The new "classical" wording now hides Lemma 2.3 (E7, minor). |
| D-M3 | (a) | The rpinho bullet matches its README verbatim in substance. |
| D-M4 | (b) partly | Prior work and Remark 3 are correct. Proposition 6.1(b) still cites [EH71] alone for the CH statement (E3). |
| D-m1 | (a) | BH87 via Er87 pp. 223–224, Ko25 Pr. 13, CGW p. 5 (checked). |
| D-m2 | (a) | "for every μ < ω₁²" (checked on p. 181). |
| D-m3 | (a) | Lemma 2.3 is called "a standard argument". (1.2) and (1.3) are credited (E8: (1.3) is an analogue). |
| D-m4 | (a) | The new wording matches [HHKK2] Lemma 3.1's proof (recursion for the first assertion, thinning for the second). |
| D-m5 | (b) | HHKK1, HHKK2, rpinho and White are labelled from their own text. Yu1's label is second-hand and attributed to "the paper" (E4). [Li] and Chan Tin Ping are unlabelled. |
| D-m6 | (a) | Said. |
| D-m7 | (a) | Both places. |
| D-m8 | (a) | Remark 2. |
| D-m9 | (a) | Header: "if ZFC is consistent", and Ba89 not consulted. |
| D-m10 | (a) | Chan Tin Ping mentioned (date and "different final step" match the Plasma page). |
| D-m11 | (a) | Prior work and 6.4. The new 6.4 paragraph is correct. |
| D-m12 | (a) | "no finite graph". |

**REVIEW.md tables.**
- Rounds 1–2: the "Action" column is accurate except for the B4 "verbatim" wording, the C6 "checks"
  wording, the D-m5 "each recent source" wording, and the round-2 summary's mention of
  "Theorem B" (E10).
- A3, A4, A5, A6, A8, A9, A11, B5 and B6: the present note does contain what is claimed (B6 only
  partly, see E11).
- The confirmation-pass section is a placeholder (E1).

## Verified

- **New mathematics.**
  - Uncountable chromatic number of graphs on ω₁² without an independent set of type ω₁·ω.
  - The K_{1,t,ℵ₁} argument (see E7).
  - A set of type ≥ ω₁·ω in lex ω₁ × ω₁ is uncountable in infinitely many rows. My own proof: the
    countable-row stretches have type ≤ ω₁ each, so finitely many uncountable rows give type
    ≤ ω₁·(2k+1). This is also stated in [HHKK1, Lemma 2.1] and [HHKK2, §2], so the citation in
    the remark after 4.2 is correct.
  - Yu's T (an apex over ℵ₁ disjoint copies of K_{m,ℵ₁}) is incomparable with K_{s,t,ℵ₁}:
    - T ⊄ K_{s,t,ℵ₁}: any independent ℵ₁-set of K_{s,t,ℵ₁} lies in the big part, so the m-sides
      would form ℵ₁ disjoint non-empty subsets of the finite parts;
    - K_{2,2,ℵ₁} ⊄ T: T minus its apex is bipartite, but K_{2,2,ℵ₁} minus any vertex contains a
      triangle.
    Both hold for either reading of "for every m".
  - The two uses of "tight"; (1.2); (1.3).
  - The colouring-number remark: Lemma 2.3 applies with F(v) = earlier neighbours, Z is large, and
    v ∉ F(v) gives independence.
  - The ω-partite counterexample.
  - The remark after 4.2:
    - 𝔾′ ≅ ω₁² maps each I_a onto a row, so the paraphrased (4.3) applies;
    - Theorem A for s = 1 via (4.3), Lemma 3.1 and Lemma 2.2;
    - Theorem B for s = 1 via (4.3), Lemma 3.1 and the definition.
  - The 6.4 paragraph; Fact 7.1; Corollary E.
  - "Why C̄₇": α(C₇²) = 2, independent pairs are {i, i+3}, and the triangle {i+4, i+5, i+6}
    avoids them.
  - The 11-vertex example: computer check `scripts/checks.py`; no independent set meets all
    triangles, χ = 4, K₄-free. The same check confirms C₇².
  - Remarks 1–3; Corollary D (Moser spindle, M(C₅) decompositions); Question 7.4.
- **Attributions** (read on the scans and texts):
  - [EH71] Theorem 5 (p. 181): ω_{ζ+1}^{(t+1)(k+1)} → (μ, t+2)² for μ < ω_{ζ+1}^{k+2}.
  - [EH71] (4.3) (p. 182).
  - Case 1 of the proof of Theorem 5 (pp. 182–183: t = 1, β = ω_{ζ+1}^{k+1}, (3) and (4), then
    (4.3) with tp Y = ω_{ζ+1}^{k+2}). With ζ = k = 0 the note's paraphrase is faithful.
  - The Lemma's proof is indeed omitted on p. 182 ("we omit it").
  - [EH71] Theorem 1 and Corollary 1, under GCH (p. 173).
  - [EH66] §1 definition of the colouring number, Theorem 3.1 (Chr ≤ Col), Corollary 5.6
    ("If Col(G) > ω then G contains an [[i, ω₁]] graph for every i").
  - [Er87] pp. 223–224.
  - [CGW] p. 3, Fact 1.1(3) (Larson, 𝔡_κ = κ⁺), and p. 5 (BH87, Ba89).
  - Komjáth Problems 13 and 46.
  - [HHKK1]:
    - Lemma 2.1 and Proposition 5.3;
    - Lemma 6.1, where the order and parts match Remark 1;
    - Theorem 7.1 = [1, Thm 3.5(a)];
    - Corollary 1.3, "relative to the consistency";
    - the date of 12 Nov and the ChatGPT acknowledgement.
  - [HHKK2]: §2 (thick rows, the σ-ideal), Lemmas 2.1–2.3, Lemma 3.1 with its proof and the remark,
    11 Nov, Codex.
  - rpinho README (quoted content accurate); White–Claude ("first missing cases", 27 July 2026).
  - oneski ("Proposed follow-up, unverified in Lean"; H2 text).
  - Plasma page for HHKK2 (accepted 22 Dec; Chan Tin Ping formalization of 19 Nov, "direct
    argument").
- **Lean** (formal-conjectures HEAD = 39b095d9…, toolchain v4.36.0, tree clean).
  - `lake env lean Erdos597ThreeColourable.lean`: 24 s, exit 0, exactly the four
    `depends on axioms: [propext, Classical.choice, Quot.sound]` lines.
  - `StatementCheck.lean`: 2 min 5 s, exit 0, the same four lines, **no warnings**.
  - Regenerating with a copy of the generator in `SP/reviewE/gen/` gives a byte-identical
    `StatementCheck.lean`. The diff against the main file is the import line, the `set_option`
    line and the three examples.
  - SHA-256 of the main file = `56c8d054…b1bc9c`, as quoted.
  - All declarations named in §8 and in the lean/README map exist, with the stated roles (I read
    their statements). The four public statements are as quoted (modulo E11 on `^ 2`).
  - The FC statement and the `OrdinalGraphRamsey` definition are as quoted.
  - No `sorry`, `axiom`, `native_decide` or `set_option` in the main file.
  - What the examples establish:
    - example 1: FC's type ⇒ our type, so the conclusions agree definitionally;
    - example 2: in FC's context, `G.Colorable 3` ⇒ FC's conclusion via our theorem, which pins
      the hypothesis;
    - example 3: FC's type ⇒ the five-vertex corollary.
- **Scripts.**
  - `seven_vertices.py` (1.3 s) prints 1, 2, 4, 10, 29, 120, 685 (total 851); 3-colourable 832
    (119 + 667 + …); χ = 4: 1 + 18 = 19; the 6-vertex one asserted to be W₅; one exception,
    identified as the complement of C₇.
  - `independent_enumeration.py` (6 s) gives the same numbers.
  - These agree with PROOF.md, README.md and both docstrings.

## Not checked

- [Yu1]–[Yu3] themselves: Zenodo returned 403 for all three records. Hence E4.
- [BH87], [Ba89] (unavailable).
- The Lean proofs line by line: I relied on the kernel, after checking the statements.
- The upstream blob `de093fa3` and NOTICE's commit.
- Whether ω₁·ω → (ω₁·ω, C₅)² or the wheel W₅ appears anywhere in the older literature (the novelty
  of items 3–4 of "What is new"). I found nothing in Komjáth's list, [Er87] or [EH71], but did not
  search further.
- The theorem-number details of [EH66] Theorem 5.5 (garbled OCR). Corollary 5.6 itself is stated
  without extra hypotheses.
