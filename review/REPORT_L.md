# Referee report L: confirmation pass on the revision made after referee J

Compared texts: OLD = `stage597/PROOF.md` (2,402 lines), NEW = `PUB/PROOF.md` (2,441 lines). Line numbers below refer to the NEW files unless marked otherwise.

## 1. Verdicts on J1–J12

| # | Verdict | Justification |
|---|---|---|
| J1 | RESOLVED | The directed theta (u, w₁, w₂, a, b, z; 7 edges) is Θ(2,2) with P = {u, z}, C = {w₁, w₂} and the path u–a–b–z. Proposition 9.3(c) (l. 1106–1108) gives a schedule for every Θ(s, m). |
| J2 | RESOLVED | The Hasse restriction, the existence requirement ("graphs that have Hasse orientations without triple diamond") and the use of Theorem 11.1 with Props 9.8(b) and 9.11 are now all present. The six-vertex argument is correct, but its last step is left implicit (objection 8). |
| J3 | RESOLVED | l. 1601: "two different open upper neighbours". |
| J4 | RESOLVED | l. 1826 "five distinct vertices". The proof (l. 1842–1849) now legitimately orders a, b and uses c ∉ {a, b}. |
| J5 | RESOLVED | l. 2096 "where a ≠ b". The proof of (a) needs i ≠ i′, which this gives. In (b), (L2) supplies distinct vertices. |
| J6 | RESOLVED | l. 1440–1442 adds "apart from the removal of countably many points". The parenthesis at l. 1727–1729 applies (A) to the families of bound vertices in change 3. |
| J7 | RESOLVED | l. 1805: "the third vertex of a new coupling (u, w, x) with the same partner w". |
| J8 | RESOLVED | l. 1897–1900. I found no theorem, corollary or proposition that uses either negative statement (see §3). |
| J9 | RESOLVED | l. 2275–2277 point to `data/open_14.txt` (edge column present) and `data/README.md` l. 180 (`cut -d' ' -f1`). l. 156 now cites Fact 10.7. |
| J10 | RESOLVED | l. 2308–2311: A is enlarged only when \|G\| = 11 and A = ∅. All cases checked, including the empty graph. |
| J11 | PARTLY | The four properties are now named, and "if ZFC is consistent" is correctly attached to (β) ⟹ (γ). The two equivalence claims ("≤ 13 vertices", "14 vertices") are stated without that hypothesis, and they are false without it (objection 1). |
| J12 | RESOLVED | `open_uppers` now uses `t <= picked[w]`. Every call passes t = created[y], which never equals a pick time, so no result can change. The docstring now transcribes (S1), (S2⁺)(a)–(e), (S3⁺) and (C) exactly. |

## 2. Objections

1. **MINOR — PROOF.md l. 2344–2347 (Question 11.4(2)).** The text says "For graphs with at most 13 vertices the four properties are equivalent (Theorem 11.1; …). For graphs with 14 vertices they are equivalent except possibly for the eleven graphs".
   - *Why it is wrong:* both equivalences include (β) ⟹ (δ), which needs Con(ZFC). If ZFC is inconsistent, (β) holds for the triangle and (δ) fails. Theorem 11.1 and Theorem 11.2 both carry "Assume that ZFC is consistent". The hypothesis is placed at (β) ⟹ (γ) but not at the two equivalence claims that depend on it. This is exactly what J11 asked to be made explicit ("under which hypothesis").
   - *Secondary point:* "(α) ⟹ (β) by Theorem 9.14, because the ω-forced graphs are closed …" also needs Proposition 6.1(a), to pass from "ω-forced" to "theorem of ZFC".
   - *Repair:* write "If ZFC is consistent, then for graphs with at most 13 vertices the four properties are equivalent …; for graphs with 14 vertices …". Add "and Proposition 6.1(a)" to the justification of (α) ⟹ (β).

2. **MINOR — PROOF.md l. 241–244 ("Prior work") and l. 1994–1997 (Remark (1) after Theorem 10.1), statements about [CGW].** I checked them against the TeX source. The section numbers are correct: §2 "Partition Relations and the Dominating Number" contains Theorem "quadruples and scales", λ² ↛ (λκ, 4)² from 𝔡_κ = κ⁺ = λ. §3 "Partition Relations from the Stick-Principle" contains κ⁺ ↛ (κ⁺, (κ:2))². "Layered recursion with scales" is accurate (s_px.tex l. 500, 510), and so is "pairwise almost disjoint" (l. 614). Two inaccuracies remain.
   - (a) "the construction for λ² ↛ (λκ, 4)² (§2 there)" uses the definite article. [CGW] has a second, different construction for the same relation, in §4 (Theorem "quadruples, the unbounding number and stick", s_px.tex l. 677–727). It is a four-layered recursion with closure sets Φ and an avoidance rule min(s_ξ ∖ Ξ). The note says nothing about it, so "as far as we can see, there is no rule like (b) or (d)" is a claim about only one of the two [CGW] constructions of this relation.
   - (b) "meet the earlier sets of a guessing sequence" is not what [CGW] require. Condition (3) (s_px.tex l. 615) is conditional: B_α ∩ d_β ≠ ∅ only if d_β is not contained in a union of fewer than κ earlier sets B_{α′}. Also, [CGW] say the proof combines Takahashi's guessing method with Todorčević's argument (l. 599–601), so "after Todorčević" credits only half of it.
   - *Repair:* "the first of the two constructions for λ² ↛ (λκ, 4)² (§2 there; we have not compared the one in §4)". "… meet every earlier set d_β of a guessing sequence that is not covered by fewer than κ earlier sets B_{α′}". "in the proof given there, which combines a method of Takahashi with an argument of Todorčević".

3. **MINOR — PROOF.md l. 1391–1394 (Fact 9.10).** The text says "Statement (b) rests on an exhaustive search over orientations, which was carried out with three programs that share no code (…, `scripts/orientc.c` and a referee's program, `review/REPORT_J.md`)".
   - *Why it is wrong:* statement (b) includes the split "1 105 of them have no Hasse orientation, and in the other 710 every Hasse orientation contains a triple diamond". J's `cycles.cpp` was run on the 1,853 graphs with ≤ 13 vertices only to test whether a Hasse orientation without triple diamond exists (`census.py`, `assert not any(cy(small))`). J tested cover versus noncover only for the 121,254 graphs with 14 vertices (`validate14`, `cover.out`). So the referee's program confirms the first sentence of (b), not the 1 105/710 split.
   - *Repair:* "… (the referee's program confirmed that none of the 1 815 graphs has such an orientation; the split into 1 105 and 710 rests on the other two)".

4. **MINOR — review/REVIEW.md l. 85–88 (bullet "Round 5").** The text says "Referee J decided the existence of schedules with sinks and couplings … none for the bad graphs".
   - *Why it is wrong:* J's SAT program was run on 2,006 bad graphs (`bad2.out`, 2,006 lines, all UNSAT). These are the triangle, the 2 + 35 + 1 815 triangle-free bad graphs with ≤ 13 vertices, and only the 153 *minimal* bad graphs with 14 vertices. It was not run on the 121,254 bad graphs with 14 vertices. The detailed section (l. 407–408) says this correctly; the summary bullet overstates it.
   - *Repair:* "none for the triangle, the 1 852 triangle-free bad graphs with at most 13 vertices and the 153 minimal ones with 14 vertices".

5. **MINOR — README.md l. 354–356 ("Who did what").** The text says "Claude Fable 5.2 …: literature search, the mathematics, the Lean formalization, the programs (except `scripts/sinkc.c`) and this text".
   - *Why it is wrong:* the revision adds the programs of `review/referee_J/` (GPT-6.3-astra, according to the third bullet and the disclosure at l. 12–14). `review/independent_enumeration.py` (referee C) was not written by this system either. The first bullet now contradicts the third.
   - *Repair:* "the programs in `scripts/` (except `scripts/sinkc.c`)".

6. **TYPO — README.md l. 366 (section "Licence").** The text says "Text, tables and data (`README.md`, `PROOF.md`, `data/`, the reports in `review/`): CC BY 4.0."
   - *Why it is wrong:* the new `LICENSE` (l. 1–3) also puts `review/referee_J/*.log` and `*.out` under CC BY. The README does not mention them, so the two licence statements differ.
   - *Repair:* add "and the logs in `review/referee_J/`".

7. **TYPO — review/REVIEW.md l. 481–483 ("What the review does not cover").** The text says that [BH87] and [Ba89] are used "for the statements that a relation holds under MA(ℵ₁) (Proposition 6.1(b), Corollaries 10.4 and H)".
   - *Why it is wrong:* PROOF.md l. 199 lists "Proposition 6.1(b), Corollary 10.4, Theorem 11.1 and Corollary H", and Theorem 11.2(a), (c) also has an MA(ℵ₁) clause. The two lists differ.
   - *Repair:* "Proposition 6.1(b), Corollary 10.4, Theorems 11.1, 11.2 and Corollary H".

8. **TYPO — PROOF.md l. 1420–1422.** The text says "the three out-neighbours are not descendants of one another, so with five vertices all three would have the fifth vertex as an out-neighbour."
   - *Why it is incomplete:* the claim is correct. Because of the shortcut ban, every descendant of w_i lies outside {u, w₁, w₂, w₃}. So the only possible common descendant is the fifth vertex v, and it must be reached directly. But the sentence stops before the contradiction: u → w_i → v for i = 1, 2, 3 is a triple diamond. It also does not say why u is not a descendant (acyclicity).
   - *Repair:* "… as an out-neighbour, which would be a triple diamond (u is not a descendant of any w_i, the orientation being acyclic)".

9. **TYPO — PROOF.md l. 1430–1431, 1806–1807, 1877–1878, 2311–2312.** The source has ragged lines left over from the replacements, for example a line containing only "partners", and lines ending "For such" / "graphs the method of". This is harmless in rendered Markdown but inconsistent with the rest of the file. *Repair:* reflow these paragraphs.

## 3. What I verified, and what I did not

**Verified as correct.**

- *Mathematics of the new sentences:*
  - The directed theta is Θ(2,2), and its orientation is a Hasse orientation without triple diamond containing the configuration of Prop. 9.11.
  - The six-vertex lower bound is correct.
  - The "14 vertices" minimality is justified. For ≤ 13 vertices, Theorem 11.1 (ii) ⟹ (iii) is computational and needs no consistency assumption; Props 9.8(b) and 9.11 then give an orientation without the configuration. For 14 vertices, the explanation after Fact 9.16 (753 graphs) gives the existence.
  - Prop. 9.15(b) and its proof with distinct vertices.
  - Prop. 10.6(a)(iii) with a ≠ b, and its use in (b).
  - The live-triple definition.
  - The (A) parenthesis in the pick step.
  - The J7 wording.
  - The new proof of Cor. 11.3(a), including \|G\| ≤ 10, the 11-vertex case with A ≠ ∅, and the empty graph.
  - Question 11.4(2): (α) ⟹ (β), (β) ⟹ (γ) under Con(ZFC) (CH is consistent, and having an admissible order is absolute), (γ) ⟹ (δ). (δ) ⟹ (α) holds for ≤ 13 vertices by Thm 11.1 (ii) ⟹ (iii) and Prop. 9.8(a), and for 14 vertices outside the eleven graphs by the proof of Thm 11.2(a). The consistency hypothesis is needed at (β) ⟹ (γ) and nowhere else, except in the equivalence claims (objection 1).
- *Use of the two negative statements:* I searched the whole note for "no schedule with sinks", "found no", "finds no", "758", "769", "further ones". No theorem, corollary or numbered proposition uses them. Fact 10.7, Thm 11.2(a) and Cor. 11.3(b) use only the positive certificates. The uses are Theorem F ("758 further ones"), Fact 9.16(c) itself, and the remarks after Theorems 11.1 and 11.2. So the reworded sentence is accurate.
- *Cross-references:* no broken references. Fact 10.7, Prop. 9.3(c), Prop. 6.3, Question 11.4(2) and "Theorem 11.2 (see its proof)" all exist and say what is claimed. No `@@`, `TODO`, `XXX` or `FIXME` in PROOF.md or README.md.
- *Attributions to referee J* in PROOF.md and REVIEW.md, checked against REPORT_J.md and the logs:
  - SAT: 2,006 UNSAT in `bad2.out`; 758 SAT and 11 UNSAT in `positives.out`; 769 UNSAT in `simple.out`; And(4) SAT without (C) in `noc.out`; the 11 UNSAT are exactly the `NONE` rows.
  - `small.py`: it asserts that SAT and `couplec` agree on 13,598 graphs (`small.log`).
  - `compare.log`: total 268,038.
  - `census.log`: minimal graphs 1/2/3/34/153, 4,170 deletions, 58,840 cover and 62,414 noncover; all 121,254 fail (`validate14` asserts).
  - `orders.log`: 2,566 orientations, 2,531 linked, 753 graphs, 1,296 extensions none admissible, 128,015 graphs.
  - `k4.log`: reproduces both last columns of the table after Cor. 11.3.
  - `supplement.log`: part 43, 133 missed.
  - I re-ran `literal.py` (read-only, output in this folder): 758 sequences, 988 couplings, 269 sinks, open orders OK. 758 × 14 = 10,612 deletions.
  - REPORT_I does cover only graphs with ≤ 12 vertices, as REVIEW.md now says.
- *REVIEW.md:* the introduction (models per referee, five rounds, 25–26 December), the Summary row J, rows G2, G3, G6, G16 and G20, and table J1–J12 with the paragraph after it are accurate, apart from objections 4 and 7. G20 was checked against the live arXiv record: "9 pages, accepted by Ars Combinatoria on May 13, 2010", no journal reference.
- *[CGW] section numbers* (§2, §3) and the descriptions, apart from objection 2.
- *`couplings.py`:*
  - The docstring matches the definitions at PROOF l. 918, 1195–1199 and 1444–1472.
  - Every call to `open_uppers` uses a creation time, so the `<=` change cannot affect any result.
  - `selftest` last line: `selftest: passed`.
  - `check < data/couplings_14.txt` last line: `lines: 769   valid: 758   of these with a coupling: 758   lines marked NONE: 11   invalid: 0`.
- *README and LICENSE:* `review/referee_J/` exists with `sat.cpp`, `literal.py`, `cycles.cpp` and `reproduce.sh`. `sat.cpp` includes `<cadical.hpp>` and is linked against `libcadical.a` in `reproduce.sh`, so "needs the CaDiCaL library" is right. The LICENSE globs (`*.py, *.c, *.cpp, *.sh` for code; `*.log, *.out` for logs) cover every file in the folder. `data/open_14.txt` has the edge column, with values 29/30/31 and 2–18 orientations as in Thm 11.2(c).

**Not checked.** I did not re-run the SAT solver, `cycles.cpp`, the census part or `orders.py`. I relied on the stored logs and on J's report for those, except `literal.py`, which I re-ran. I did not check the submission form (G2, G16). I did not read the §4 construction of [CGW] closely enough to decide whether it has a rule like (b) or (d). I did not re-verify the parts of the proof of Theorem 9.14 that the revision left unchanged.

FATAL 0, MAJOR 0, MINOR 5, TYPO 4
