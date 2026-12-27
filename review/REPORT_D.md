# Referee report D: novelty, prior work, citations

> Verbatim report of an AI referee (Claude Opus), 25 December 2026, on the version of the note
> before the revision described in [REVIEW.md](REVIEW.md). Line numbers and quotations refer to
> that version. Only local file paths have been shortened.

Note reviewed: `PROOF.md` (Erdős 597, finite case). Review date: 25 December 2026.
Downloaded material is under the referee's scratch directory (renyi/, hex/, arxiv/, epad/, palomar/, gh_*/, oma/, oneski/).

## Overall answer

**No prior source I could find contains Theorem A for s ≥ 2 (K_{2,2,ℵ₁}, K_{2,2,2}, all finite 3-colourable graphs), Theorem B for non-bipartite H, Theorem C (pentagon gluing, C₅ and the other odd cycles ω-forced, Θ(s,m)), Corollary D (any 4-chromatic graph) or Corollary E.** No objection is FATAL. Three sources say explicitly that K_{2,2,2} was still open:
- Yu2 (Zenodo 24765683): "the argument does not settle K_{2,2,2}".
- Yu3 (Zenodo 24765879): its positive theorem "does not yield K_{2,2,2}".
- The oneski dossier (20 Dec 2026): lists "first handle three-colourable graphs" only as an unverified proposed follow-up.

Every earlier positive ZFC result is about a 3-colourable target, including the infinite T⁺ of Yu2 (it has an explicit 3-colouring). So the 4-chromatic claim survives.

**Two classical attributions are missing, and they are the most important corrections:**
- The s = 1 step ("some vertex is joined to a stock") is the neighbourhood theorem (4.3) of [EH71].
- The bipartite case of Lemma 2.2 / rule 1 of 𝒯 is a consequence of the Erdős–Hajnal theorem on graphs of uncountable chromatic number.

Taken together, these make the s = 1 case of Theorem A, and therefore Yu1's finite corollary, a short consequence of 1966–71 results. Several minor inaccuracies and asymmetries also need fixing.

## Objections

### MAJOR

**M1. The s = 1 case of Prop. 4.2 / Theorem A is Erdős–Hajnal 1971 (4.3). The note credits it to [HHKK2] and to Yu1.**
- *Location:* §4, the parenthesis after Lemma 4.1 ("the choice of one point y₁, is the remark that follows that lemma in [HHKK2]"); the sentence after Prop. 4.2; Prior work, Yu1 bullet ("it is prior to this note").
- *Evidence:* [EH71] p. 182 (Rényi scan https://www.renyi.hu/~p_erdos/1971-15.pdf, sha256 b69fdc5c…, matching the White report).
  - Theorem (4.3): if tp I(x) < μ for every x, with μ < ω_{ζ+1}^{r+2} (plus a side condition (ii)), then there is Y with tp Y ≥ ω_{ζ+1}^{s+1} and [Y]² ∩ I = 0.
  - p. 183, proof of Theorem 5, Case 1 (t = 1, k = 0): "(3) and (4) imply by (4.3) the existence of a Y … tp Y = ω_{ζ+1}^{k+2} > μ with [Y]² ∩ I = 0".
  - Consequence: in ZFC, every graph on ω₁² with no independent set of type ω₁·ω has a vertex whose neighbourhood has order type ≥ ω₁·ω, i.e. contains a stock.
  - `rpinho/erdos-597-books` README (commit 1d61507e, 2 Dec 2026) uses exactly this: "The book family B_m is a routine corollary of the neighbourhood theorem (4.3) in Erdős–Hajnal 1971 (p. 182)".
  - With Lemma 2.2 applied inside that stock, this gives K_{1,t,ℵ₁}, i.e. the s = 1 case of Theorem A and Yu1's finite corollary.
- *Fix:* say that the case s = 1 (a vertex joined to a stock) is the classical Erdős–Hajnal neighbourhood argument [EH71, (4.3) and the proof of Theorem 5]. Make clear that the new ingredient is the iteration to s ≥ 2, inside the descending graph, using the full/small machinery of [HHKK2]. In the Yu1 bullet add: "for finite graphs this case also follows quickly from [EH71, (4.3)] together with Lemma 2.2."

**M2. Lemma 2.2 (complete bipartite graphs) and rule 1 of 𝒯 are not attributed to the classical Erdős–Hajnal theorem.**
- *Location:* Lemma 2.2; Theorem C(1); Property 1 in the proof of Thm 6.2.
- *Evidence:*
  - Erdős–Hajnal, *On chromatic number of graphs and set-systems*, Acta Math. Acad. Sci. Hungar. 17 (1966) 61–99 (scan https://static.renyi.hu/~p_erdos/1966-07.pdf, not reread here): a graph of uncountable chromatic number contains every finite bipartite graph, indeed K_{n,ℵ₁}.
  - The Plasma reviewer records the same point: `research/erdos_1171/evidence/verify/connections_problem_597_graph_targets_review` F7: "the classical theorem of Erdős and Hajnal that a graph of uncountable chromatic number contains K_{n,ℵ₁} for every finite n would give ZFC instances … a graph with no such independent set has uncountable chromatic number".
  - Why it applies: a tight row system (Γ, (V_n)) has uncountable chromatic number. In a countable colouring, each row has a colour class that is uncountable in it, and one colour serves infinitely many rows.
  - So "every finite bipartite graph is ω-forced" (and `rpinho`'s C₄) follows directly from EH66.
- *Fix:* after Lemma 2.2 add: "The second sentence also follows from the theorem of Erdős and Hajnal [EH66] that a graph of uncountable chromatic number contains K_{n,ℵ₁}, since (Γ,(V_n)) tight implies χ(Γ[U]) > ℵ₀. The first sentence is the form we need." Add [EH66] to the references. I could not verify the exact theorem number in EH66 (scan not reread): cite it as a result of the paper, or check the scan first.

**M3. The C₄, K₄ − e and book results are presented as `rpinho`'s new Lean results. The repository itself says they are known corollaries of [BH87] and [EH71].**
- *Location:* Prior work, rpinho bullet; "What is new", list "(K₃, block graphs, C₄, K₄ − e, books, …)".
- *Evidence:* rpinho README:
  > "Status: Lean-checked, and known. The diamond (K4−e) and C4 cases follow in two lines from the ZFC relation ω₁² → (ω₁ω, 3, 3)² of Baumgartner and Hajnal … in a blue graph with no K4−e, blue triangles are edge-disjoint, so the blue edges split into two triangle-free colours. The book family B_m is a routine corollary of the neighbourhood theorem (4.3) in Erdős–Hajnal 1971 … So this is not a new mathematical result."
- *Fix:* "The relation for C₄ and K₄ − e follows in two lines from [BH87], and for the books K_{1,1,m} from [EH71, (4.3)]. Both observations, with a Lean proof, are in `rpinho/erdos-597-books` (1–2 December 2026)." Also note that White's report (27 July) still listed C₄ and K₄ − e as open. That is the reason they look new, but they were derivable from 1987 results.

**M4. Statements about [Ba89] cannot be checked by the authors, and one of them is misattributed.**
- *Location:* Prior work, first bullet ("the same paper records that CH ⇒ ω₁·ω ↛ (ω₁·ω, 3)² (Erdős–Hajnal)"); Remark 3 ("Erdős–Hajnal, see [Ba89]"); Prop. 6.1(b).
- *Evidence:* the note says it has not had access to [Ba89], so "the same paper records" is a claim about unread content.
  - The negative relation is attributed to [EH71] itself by Chen–Garti–Weinert, arXiv:1801.00238v1 p. 3: "Starting from GCH, Erdős and Hajnal [971EH] proved κ⁺κ ↛ (κ⁺κ, 3)² for all cardinals κ". Their [971EH] is *Ordinary partition relations for ordinal numbers*, i.e. the note's [EH71]. With κ = ω this is CH ⇒ ω₁·ω ↛ (ω₁·ω, 3)².
  - Baumgartner's MA theorem is confirmed by CGW p. 5: "Baumgartner proved in [989Ba] that ZFC + MAℵ1 implies that ω1ω −→ (ω1ω,n)2 for all natural numbers n". HHKK1 §7 cites "[1, Theorem 3.5(a)]", and Ghuffy1/erdos-597 RELATED_WORK.md says the chapter was inspected ("Theorem 3.5(a), printed pages 14–15").
- *Fix:* "CH implies ω₁·ω ↛ (ω₁·ω, 3)² (Erdős–Hajnal [EH71]; see [CGW, p. 3])", and drop "the same paper records". For MA, cite "[Ba89, Thm 3.5(a)], as quoted in [HHKK1, Thm 7.1] and [CGW, p. 5]". Add [CGW] = W. Chen, S. Garti, T. Weinert, Israel J. Math. 235 (2020) 13–38.

### MINOR

**m1. [BH87] can be cited through sources the authors actually hold.**
- *Location:* Prior work bullet 1.
- *Evidence:*
  - [Er87] p. 223: "During this meeting Baumgartner and Hajnal proved, assuming the continuum hypothesis ω₁² ↛ (ω₁ω,4)²". p. 224: "They also proved ω₁² → (ω₁ω,3,3)²."
  - Komjáth's survey (arXiv version, local copy `e597/lit/komjath_p78.txt`), Problem 13: "Baumgartner and Hajnal in [11] showed that CH implies ω₁² ↛ (ω₁ω, 4)², but ω₁² → (ω₁ω, 3, 3)² holds in ZFC".
  - The current wording is defensible, but it is better to cite [Er87, pp. 223–224] and [Ko25, Problem 13 and Problem 54] than "HHKK and Plasma".

**m2. Primary source of the triangle relation.**
- [EH71] Theorem 5 (scan p. 181) with ζ = 0, k = 0, t = 1 gives ω₁² → (μ, 3)² for **every μ < ω₁²**, so the citation is correct.
- Komjáth (Problem 13) and Erdős–Hajnal 1974, p. 274 (per White's 1171 report) attribute ω₁² → (ω₁α, 3)² (α < ω₁) to Erdős–Hajnal 1970, Acta Math. Hungar. 21, 369–392. The Plasma wiki page says this 1970 attribution "is not borne out there".
- *Fix:* optionally add "(stated in [EH71, Thm 5] for all μ < ω₁²)". No change is required.

**m3. Lemma 2.3 and (1.3) are uncredited standard arguments.**
- Lemma 2.3 is a standard free-set argument for finite set mappings; compare Erdős–Hajnal–Milner as quoted in [EH71] p. 182. White's one-sum proof solves the same problem with a conflict graph and de Bruijn–Erdős.
- (1.2)/(1.3) ("type ω₁·ω iff infinitely many uncountable rows") is [HHKK2] §2 ("A set contains an inherited copy of B if and only if it has infinitely many thick rows") and [HHKK1] Lemma 2.1.
- *Fix:* add "(standard; cf. [HHKK2, §2], [HHKK1, Lemma 2.1])", and call Lemma 2.3 "a standard free-set lemma".

**m4. The Lemma 4.1 credit should be more precise.**
- In [HHKK2] Lemma 3.1, the recursion that builds a colour-0 stock is the proof of the *first* assertion; the second assertion is then derived via Lemma 2.1. The note's proof is that first-step recursion applied directly to the second property.
- "With a shorter proof" is fair but slightly self-favouring. Suggested: "our proof applies their argument for the first assertion directly to the second."

**m5. AI-assistance labels are applied asymmetrically.**
- HHKK1 is labelled "ChatGPT-assisted". That is correct: "The authors acknowledge assistance from OpenAI's ChatGPT …".
- HHKK2 gets no label, but it acknowledges "OpenAI's Codex and AI research agents". The Plasma page adds: "The Hexagon entry … says no part was checked and understood by a human."
- Yu1 is labelled "AI-assisted". The Zenodo records actually say the paper "was produced by AI models (Claude Opus 5.5, gpt-6.2-…) in an automated pipeline", "AI-reviewed, not formalized in Lean; no human peer review". "AI-generated (author-directed)" is more accurate than "AI-assisted".
- *Fix:* label all of them consistently, or none (and disclose the note's own AI assistance in the same way).

**m6. Acceptance status is reported asymmetrically.** The note says HHKK1 was "accepted by the Plasma registry on 22 December 2026" but presents HHKK2 only as a claim. Plasma `E1171/claims/2026_11_18_howe_huffman_kohlmeyer_kruer`: "status: accepted … Plasma AI accepted the written proof on 22 December 2026 UTC", after GPT-6 review and grading. Say so, and in both cases say that the "acceptance" was an AI review, not human refereeing.

**m7. Yu2 is understated.** Yu2 proves the relation for the ℵ₁-vertex graph T⁺ (apex plus ℵ₁ copies of K_{m,ℵ₁} plus gadgets); the seven-vertex graph is a corollary. In "What is new", "T⁺" is listed among *finite* results covered by Theorem A. Replace it with "the seven-vertex graph of [Yu2]".

**m8. Remark 2 omits earlier positive infinite instances.** Positive instances of the infinite question already exist:
- Yu1's T (apex over ℵ₁ copies of K_{m,ℵ₁}),
- Yu2's T⁺,
- Yu3's ⊔_{α<ω₁} F_α,
- classically K_{n,ℵ₁}, via EH66 and the uncountable-chromatic-number argument.

Add "(as are the targets of [Yu1]–[Yu3] and, classically, K_{n,ℵ₁})".

**m9. "Status of the question" is missing two qualifications.** Independence should read "relative to Con(ZFC)", as in HHKK1 Cor. 1.3. The MA side of HHKK1 rests on Baumgartner's theorem, which neither the note's authors nor the Plasma review read (Plasma: "Baumgartner's chapter and the cited theorem number were unavailable for direct checking"). Otherwise the wording ("unrefereed", "If that is accepted") is fair.

**m10. The Lean-attribution pointer and an earlier formalization.**
- Prior work points to `lean/README.md` and `NOTICE` "for the exact attribution". You told me these files are stale, but NOTICE is in fact current and correct: blob de093fa30c2598f063cf82548c71fad1d21ee87c is the live blob of `proofs/Erdos597.erdos_597.variants.erdos_hajnal.lean`, and the repository licence is Apache-2.0.
- The note does not mention that the [HHKK2] lemmas it formalizes (nested reduction, backward incidence) were already formalized in Lean 4 by Chan Tin Ping (`ChanTinPing/Erdos_1171_Lean`, Nov 2026; files `Nested.lean`, `Incidence.lean`, `Thinning.lean`). If that code was not used, say "independently of".
- I could not check commit 1331c7ed (GitHub API returned 500 on the commit listing).

**m11. Related context worth one sentence in Theorem C / Q6.5.** By Erdős–Hajnal–Shelah (cited in [Er87] p. 224: "An old result of Hajnal, Shelah and myself shows this for three-chromatic graphs"), uncountably chromatic graphs contain all sufficiently long odd cycles. So tight row systems contain long odd cycles C_{2k+1} with k ≥ k₀(Γ). The ω-forcedness of *every* C_k with k ≥ 4, uniformly, is therefore the new part. This does not affect novelty; it shows which part is new.

**m12. Wording of the 4-chromatic claim.** "No graph of chromatic number 4" should say "no *finite* graph". Infinite targets (T⁺, the F_α) are also 3-colourable, so the stronger reading is also true. I tried to refute the sentence and could not: every positive ZFC graph-target result found (EH71/EH70 K₃; BH87 → C₄, K₄ − e; EH71 (4.3) → books; White's block graphs; Yu1–Yu3; HHKK2, which is multicolour and not a graph target) concerns 3-colourable targets.

## Task 2: accuracy table (statements about others)

| Statement in PROOF.md | Verdict |
|---|---|
| EH71 Thm 5 gives ω₁² → (ω₁ω,3)² | Accurate (scan p. 181; in fact gives all μ < ω₁²) |
| BH87: ZFC (3,3); CH ⇒ ↛ (ω₁ω,4)² | Accurate (Er87 pp. 223–224; Komjáth Pr. 13/54; CGW p. 5) |
| Ba89: MA ⇒ ω₁ω → (ω₁ω,n)² | Accurate (CGW p. 5; HHKK1 Thm 7.1 = [Ba89, 3.5(a)]) |
| "the same paper [Ba89] records CH ⇒ ω₁ω ↛ (ω₁ω,3)²" | Not verifiable (source unread); the result is [EH71] per CGW p. 3 — M4 |
| Bibliographic data [EH71],[Er87],[BH87],[Ba89],[Ko25] | All correct (Crossref: 10.1007/bf02029142; 10.1090/conm/065/891250; …/891246; 10.1007/bfb0097328; 10.1017/bsl.2025.1, vol. 31 no. 3, 418–461) |
| White–Claude report (27 July 2026): block graphs via disjoint-union and one-sum closure | Accurate; Lemma 7.3 attribution fair (their proof uses de Bruijn–Erdős; the note's appendix differs) |
| rpinho (1 Dec 2026): Lean C₄, K₄ − e, books | Accurate but incomplete — M3 |
| Yu1 (1 Dec 2026): vertex plus ℵ₁ copies of K_{m,ℵ₁}; finite corollary | Accurate; "AI-assisted" understates (m5); classical route (M1) |
| Yu2 (3 Dec 2026): seven-vertex graph, 3-colourable | Accurate but understated (m7) |
| Yu3: infinite targets; finite problem open | Accurate; also says explicitly that it does not yield K_{2,2,2} |
| Li (Sept 2026): infinite targets | Accurate (published 9 Sep 2026; conditional on Baumgartner's relation) |
| HHKK1: Thms 1.1, 1.2, Cor. 1.3, Prop. 5.3, Lemma 6.1, date 12 Nov, ChatGPT, Plasma acceptance 22 Dec | All accurate (text checked) |
| HHKK2: Lemmas 2.1–2.3, 3.1, remark, terminology, date 11 Nov | Accurate; m3/m4 refinements; also accepted by Plasma (m6) |
| "Neither [HHKK1], [HHKK2] nor [Yu1]–[Yu3] states the relation for K_{2,2,2} or 3-colourable graphs" | Accurate (Ghuffy1 tex mentions K_{2,2,2} only as the ordered obstruction F; Yu2/Yu3 say it is not settled) |
| oneski quotation (20 Dec), "unverified, without proof" | Accurate ("Proposed follow-up, unverified in Lean") |
| Left to Solve Lean file, blob, licence | Accurate |
| "Theorem A contains all positive ZFC results listed": all 3-colourable | True for the finite ones; replace "T⁺" with the seven-vertex graph (m7) |

## Task 3: claim type

"Partial result" is the right description, and the title is accurate. Nothing in the header claims a solution of the finite case. The header states that the independence of the universal statement depends on the unrefereed [HHKK1]. Suggested small edits: "independent of ZFC (relative to Con(ZFC))" (m9), and "first *finite* graphs of chromatic number 4" (m12).

## Sources searched

| Source | Reached? | Result |
|---|---|---|
| GitHub repo search ("erdos 597", erdos597, erdos-597, "erdos 1171", omega_1^2, "ordinal partition", OrdinalGraphRamsey) | yes | Known repos, plus `lean4human/L4H-20261217-…FiniteGraphsWithoutFourCliques` (17 Dec; problem registry only, no proof), `vibemathing/problem-um-ep-597…` (template, no content), `ChanTinPing/Erdos_1171_Lean` (Lean for HHKK2; no graph targets) |
| gh code/commit search | yes | Nothing on 3-colourable graphs; `lefttosolve2` added reduction R2 plus proof R2.H1 on 25 Dec (finite matchings only, trivial) |
| Ghuffy1/erdos-597 (README, RELATED_WORK, tex, tree) | yes | No 3-colourable or tripartite positive statement; last commit 1 Dec |
| rpinho/erdos-597-books | yes | Says the C₄/K₄ − e/books results are known (BH87, EH71 (4.3)) — M3 |
| crabsatellite, ssmele | yes | Infinite/biclique only; no new commits since 6 Dec |
| lefttosolve2/open-math-agents | yes | Erdos597 files: erdos_597, baumgartner R1.H2/H3, erdos_hajnal (de093fa3), finite R1.H1, finite R2.H1 (25 Dec, matchings) |
| oneski/left-to-solve-dossiers | yes | finite dossier unchanged since 20 Dec |
| plasma-ai/erdos (E0597, E1171, research/erdos_1171) | yes | No commits after 22 Dec 2026; HHKK2 accepted 22 Dec; F7 remark (EH66) |
| google-deepmind/formal-conjectures | yes | 597.lean last touched 21 Dec (OrdinalGraphRamsey moved); 1171.lean untouched since 23 Oct |
| miraleung, 1337isnot1337, rjwalters/lean-genius, thisisanameforsure | yes | Nothing relevant (disproof or axiomatized stubs) |
| Zenodo API ("Problem 597", combined OR query, ω₁² / three-colourable) | yes | Yu1, Yu2, Yu3, Li, Yu's 1171/592 notes; nothing newer than 3 Dec on 597 |
| Zenodo Yu1/Yu2/Yu3 .tex | yes | Statements as above; Yu2/Yu3 say K_{2,2,2} not settled |
| Hexagon abs 2611.00783, 2611.00584 | yes | Only v1 of each (v2 returns 404) |
| Hexagon search (597, ordinal, partition relation, 1171, omega_1^2, tripartite) | yes | Nothing new on 597/1171 (2612.05042 ordinal product graphs and 2612.00709 are unrelated) |
| arXiv API (several queries); Golshani 2608.13213; CGW 1801.00238 (full text) | yes | No positive graph-target results; CGW confirms BH87, Ba89 and the EH71 negative relation |
| erdosproblemaday problem/597, report/597, problem/1171, report/1171 | yes | 597 pages byte-identical to the earlier copies; nothing new |
| Palomar (entry …000080; recent.json; feed) | partly | Only entry 80 (Baumgartner variant); no site search available |
| Rényi scans 1971-15 (EH71), 1987-28 (Er87) | yes | Read pp. 181–183 and 223–224 |
| Komjáth survey (local arXiv copy), Hajnal–Larson Handbook (local, garbled OCR) | partly | Komjáth Pr. 13/54 read; Handbook OCR unusable |
| BH87, Ba89, EH66 full texts | **no** | Not reachable / not reread; EH66 theorem number unverified |
| erdosproblems.com | **not fetched** (robots policy) | — |
| General web search | yes | No folklore K_{n,n,n} statement found |
