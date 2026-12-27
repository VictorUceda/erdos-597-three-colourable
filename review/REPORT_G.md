# Referee report G (round 3): novelty, attribution, consistency, reproducibility, hygiene

Repository: `~/erdos-mining/publish/erdos-597-three-colourable/`. Submission: `~/erdos-mining/publish/envio597/`.
Nothing in either directory was modified. All scratch files are in `reviewG2/` (`dl/` = downloads,
`scripts/` = my own code, `work/` = outputs, `venv/` = a numpy virtualenv). Python runs on the
repository used `PYTHONDONTWRITEBYTECODE=1` (or `-B`).
Date of review: 26 December 2026.

## Overall verdict

The note is in good shape on everything outside the proofs. Every documented command I ran gave the
documented output. Every number I checked agrees across `PROOF.md`, `README.md`, `data/README.md`,
`body.md` and the data files. I found no prior or concurrent work that contains the results of
§§9–11. Both Lean files compile with the advertised output. The framing as a **partial result** is
honest and consistent in all three texts.

I found **one MAJOR** problem: a factually wrong 3-colouring of And(4) in Corollary 10.4. It is
trivial to fix. There are 9 MINOR and 11 COSMETIC points, listed in Section 3.

---

## 1. What I did

### Searches (26 December 2026; queries contained only mathematical terms)

* **arXiv API** (`export.arxiv.org/api/query`):
  * `all:"partition relation" AND all:omega_1`, `all:"ordinal partition" AND all:graph` and
    `all:"partition ordinal"`. All three were rate-limited on the first pass and repeated as the
    `abs:` forms below.
  * `abs:"cover graph" AND abs:"partition relation"` (0 hits) and `all:"Erdos problem 597"`.
  * `all:"omega_1 omega" AND all:Ramsey`, `abs:"omega_1^2"` and
    `all:Baumgartner AND all:Hajnal AND all:partition`.
  * `abs:"ordinal Ramsey" AND abs:graph` and `abs:"countable ordinals" AND abs:"partition relation"`.
  * `abs:"partition relation" AND abs:ordinal` (10 hits), `abs:"partition relations" AND abs:"omega_1"`
    (0 hits), `abs:"ordinal partition"` (13 hits, irrelevant) and `abs:"partition ordinals"` (1 hit).
  * `abs:"cover graphs" AND abs:"Grotzsch"` (0 hits), `abs:Andrasfai AND abs:"cover graph"` (0 hits),
    `id_list=2608.13213` and `abs:1171 AND abs:Erdos`.
  * Nothing relevant: the hits were Isabelle formalisations of Erdős–Milner, closed ordinal Ramsey
    numbers, 2608.13213 (MA and ω₁² → (ω₁², 3)², about a different relation) and older
    partition-calculus papers.
* **Zenodo API** (`size=25`, `sort=bestmatch`): `"Erdos Problem 597"`, `"Erdős Problem 597"`,
  `"partition relation" omega_1`, `"ordinal partition" graph`, `"cover graph" ordinal`,
  `"Erdos 597"`, `"Erdős 597"`, `"omega_1 omega"`, `"partition relation" "triangle-free"` and
  `Andrasfai Grotzsch ordinal`.
  * Relevant hits: only [Yu1], [Yu2], [Yu3] and [Li], all cited.
  * Also seen: zenodo 24765433 (Yi Yu, Erdős #592, ω^β), unrelated.
* **GitHub** (`gh search repos`: "erdos 597", "erdos597", "erdos-597", "omega_1^2 partition",
  "ordinal partition relation", "partition ordinal graph", "omega forced" and "erdos 1171").
  * Uncited: `crabsatellite/erdos-597-ordinal-biclique`, which is the repository of [Li], so
    effectively cited.
  * Uncited: `vibemathing/problem-um-ep-597-…`, an empty harness with no results (I checked
    `research/records`, `result-library`).
* **GitHub** (`gh search code`: `"triple diamond" Hasse`, `"omega-forced"`, `"ω-forced"`,
  `erdos_597 Colorable`, `OrdinalGraphRamsey`, `"cover graph" ordinal`, `erdos_597.variants.finite`).
  * The first four, and `"cover graph" ordinal`, returned no hits.
  * Uncited: `miraleung/formal-conjectures-proofs`, a Lean disproof of the *infinite* `erdos_597`
    (Dec 2026).
  * Uncited: the Left to Solve reductions `Erdos597.erdos_597.variants.finite.R1` (clique case,
    proved: trivial) and `.R2` (matchings vs. the rest).
  * None of these touches the claims of the note.
* **erdosproblemaday.com**: `/problem/597`, `/report/597` and `/submissions`. The only attempt
  listed for #597 is the White–Claude working report. No #597 item is among the published
  submissions.
* **Web search**, two queries plus one on #1171. They found HHKK1, Larson's "An ordinal partition
  from a scale" (𝔡 = ℵ₁), Takahashi 1987, and Baumgartner's Ba89 abstract (MA ⇒ partition
  ordinals). Nothing on finite graph targets for ω₁·ω.
* **erdosproblems.com** was not accessed in any form.

### Sources read against the note's attributions

* [EH71] pp. 171–180 (local OCR).
* [HHKK1] full text (local).
* [Me] README (local).
* [LLLT] full text: extracted with my own PDF text extractor, `scripts/pdftxt.py`.
* `oneski` dossier, `lefttosolve2` files and NOTICE, and the commit/blob ids, via the GitHub API.

### Reproducibility runs

All runs are listed in Section 2, block C. I also wrote an **independent** Hasse-orientation program
(`reviewG2/scripts/hasse_indep.py`; it shares no code with the repository). I also ran an empirical
check of Proposition 9.3(d) on all stored schedules (`reviewG2/scripts/sched_orient.py`).

---

## 2. Findings by block

### A. Novelty and prior work

1. **§§9–11 against the literature.** I found no source with:
   * the notion of a schedule or Theorem 9.2;
   * any graph-target result for ω₁·ω beyond K_n and bipartite graphs;
   * cover graphs or "Hasse orientations" in connection with partition relations;
   * the Grötzsch/And(4) independence statements, or the ≤11/12-vertex classification.

   The arXiv and Zenodo coverage of this topic is thin, so this is a negative search, not a proof.
   The two papers most likely to contain overlapping material are [BH87] and [Ba89]. Ba89 is
   *the* paper on ω₁·ω → (ω₁·ω, ·) under MA. The note did not read either, and neither did I
   (objection 7).
2. **Attributions checked and confirmed:**
   * **[EH71] Theorem 1/A.** Points are well-ordered column-first. f(x) ⊆ earlier columns and
     higher rows, with ≤ 1 point per row. f(x) meets every earlier set of the relevant family and
     is independent in the graph built so far. The existence of f(x) is "only outlined" (p. 174:
     "We only outline the proof of (3)"). GCH is assumed; for η = 0 only 2^ℵ₀ = ℵ₁ is used.
     Corollary 1 and condition (c) are as quoted. All of this matches Remark (1) after
     Theorem 10.1, "Prior work" and README §3.
   * **[HHKK1].**
     * "Pattern" is their definition, verbatim in substance.
     * Lemma 4.2 is the tightness proof, essentially identical to the note's.
     * Their rule (iii) excludes p_j ∈ N⁺(p_i), i.e. independence. So "rule (b) strengthens
       independent to not reachable" is an accurate description of what is added.
     * Proposition 5.3 (ordered octahedron, order x, y, p, q, z, w), Lemma 6.1 (H₀), Lemma 2.1,
       Theorem 7.1 = Baumgartner [Ba89, Theorem 3.5(a)], the date (12 November 2026) and the
       ChatGPT acknowledgement are all as quoted.
     * Missing from the note: HHKK1 itself attributes its construction to "the nested-interval
       method of Baumgartner–Hajnal [BH87] and Chen–Garti–Weinert [CGW]". The note's account of
       the lineage of the recursion omits this (objection 6).
   * **[Me]** (README). The CH side is a recursion with "at most one per row, almost disjoint from
     every earlier Γ, and meeting every earlier pattern above x", adapted from HHKK1. This matches
     the note. The author is "Stone Mele with Claude", consistent with "S. Mele … written with
     Claude". The repository was created on 1 Dec and last pushed on 6 Dec: "1–6 December" is
     acceptable.
   * **[LLLT].** Confirmed:
     * Ore [10], NP-completeness (Brightwell [3], Nešetřil–Rödl [9]);
     * Pretzel [11]: d_min = 0 ⇔ cover graph;
     * Theorem 1 (χ < girth ⇒ cover graph; "obtained in Aigner and Prins [1] and first appeared in
       Pretzel and Youngs [12]");
     * Theorem 7 (M_m(C_n) is a cover graph iff n is even, quoted from Lih et al. [8]);
     * bibliographic data of [LLT] and [Pr85] as in LLLT's reference list.

     So body.md's "(Ore, Pretzel, Brightwell, Nešetřil–Rödl)" is supported. Not used by the note:
     LLLT **Theorem 8** says M_m(G) is a cover graph iff G is bipartite (objection 8).
   * **`oneski` dossier.** The quoted H2 text is verbatim ("first handle three-colourable graphs by
     seeking three disjoint blue parts"). It is marked "Proposed follow-up, unverified in Lean",
     with verification dated 2026-12-20.
   * **`lefttosolve2`.** Blob `de093fa30c2598f063cf82548c71fad1d21ee87c` at commit `1331c7ed…`
     (25 Dec 2026) is confirmed. The repository has a NOTICE file (objection 4).
   * **Creation and push dates.** `rpinho` (1–2 Dec), `ChanTinPing` (19 Nov) and `Ghuffy1`
     (12 Nov) are consistent with the text.
   * **Formal Conjectures.** Commit `39b095d…` and toolchain v4.36.0 are confirmed in the local
     checkout. The statement of `erdos_597.variants.finite` is quoted verbatim.
3. **Status and modesty.** The note says in all three texts that it is a PARTIAL result and that the
   finite case is not settled. It says that independence of the universal statement rests on
   [HHKK1], which is unrefereed and not used, and that MA-side statements rest on [Ba89], which was
   not read. It credits the method of §§3–4 to HHKK2 and the s = 1 case to EH66/EH71/Yu1. I found
   no overclaim in README.md or body.md relative to PROOF.md. Every claim of "first" is hedged
   ("to our knowledge"). The headline README claim (finite 3-colourable graphs, ZFC, Lean) is
   exactly what is formalized.

### B. Internal consistency

**Checked and consistent:**

* **Totals.** 2 896 268 / 3 005 078 / 108 810, and 1 / 24 / 1 263 / 107 522. The sums of the
  table rows are correct.
* **Graph counts.** 851 / 832 / 19, and 166 / 685 / 6 431 / 103 164 / 2 894 632.
* **3-colourable counts.** 165 / 667 / 6 024 / 88 500 / 2 109 828.
* **Schedules.** 105 071 (2 NONE) and 1 262 180 (37 NONE). The 35 + 2 split is 24 noncover +
  11 cover + 2 good. 14 651 graphs with ≤10 vertices; 1 381 863 = 14 651 + 105 069 + 1 262 143
  schedules (body.md). 176 Hasse orientations of And(4). 1 + 5 + 21 + 133 minimal graphs.
* **Graph identities.**
  * The two NONE graphs on 11 vertices, `J?BD@g]Qvo?` and `J?bFF`wN?{?`, are canonically
    isomorphic (nauty `labelg`) to my own constructions of the Grötzsch graph M(C₅) and of
    C₁₁(1, 4).
  * `K?`FE`wl?{Dg` ≅ C₁₂(2, 3).
  * `K?`@F@wlEcBw` has 23 edges.
  * `GhdHKc` is exactly the Wagner graph with the labelling i ~ i ± 1, i + 4, so the schedule in
    data/README and in PROOF §9 is for the stated labelling.
  * `FUzro` ≅ C̄₇.
* **Theorem labels.** A–I in README/body correspond to PROOF §0 and to the numbered results (F =
  9.2, G = 10.1/10.2, H = 11.1, I = 11.2).
* **Line counts and checksum.** 1106 lines for the main Lean file (`wc -l`). The SHA-256 matches
  lean/README and body.md.
* **What is formalized.** The "not formalized" lists agree (README §2, PROOF §8, lean/README,
  body.md). The Lean header docstring does not mention §§9–11, and lean/README states explicitly
  that they are not formalized.

**Discrepancies:** see objections 1, 2, 3, 10, 13, 14 and 19.

### C. Reproducibility

All commands were run from the repository root. Times are wall-clock on a loaded 8-core machine.

| Command (as documented) | Documented | Observed |
|---|---|---|
| `python3 scripts/seven_vertices.py` | counts, W5, C̄₇; ~1 s; needs numpy | identical output, 1.6 s. Needs numpy, as documented: none of the three system Pythons here had it; I used a venv |
| `python3 review/independent_enumeration.py` | same counts; ~10 s | identical, 5.8 s |
| `python3 scripts/schedules.py examples` | schedules for C5, C7, Petersen, Wagner; none for Grötzsch, And(4) | as documented, plus K3: none; PROOF's Wagner schedule is valid; 13 s |
| `… check < data/schedules_n01-10.txt` | 14651 / 14651 / 0 / 0 | identical, 0.6 s |
| `gunzip … n11 \| … check` | 105071 / 105069 / 2 / 0 | identical, 4.7 s |
| `gunzip … n12 \| … check` | 1262180 / 1262143 / 37 / 0; ~1 min | identical, 65 s |
| `geng -t 10 \| … count` | all with a schedule | 12172 / 12172 / 0, 2 s |
| `python3 scripts/orientations.py examples` | Grötzsch 0; And(4) 176, all with a triple diamond | identical (also C5 20, C4 6, Wagner 64, Petersen 1320), 0.3 s |
| `python3 scripts/orientations.py brute` | same; "some minutes" | identical, **18 s** (Python 3.15) |
| `cut … no_schedule_12.txt \| grep -v '^#' \| … classify` | 2 good / 11 cover / 24 noncover | identical, line by line equal to the tags in the file |
| `geng -k 8 \| python3 scripts/transversals.py minimal` | 6431 graphs, 24 without | identical |
| data/README nauty checks for n = 11, 12 and ≤10 (shortg, pickg -T0, geng -t) | 105071 ×3; 1262180 ×3; 14651 | identical; every n = 11 line starts with `J`, every n = 12 line with `K` |
| Regeneration n ≤ 10 (`search --compact`) | | byte-identical to the stored file minus its 3 header lines |
| Regeneration n = 11; "about a minute" | | 64 s; identical to the stored file as a set of lines |
| Regeneration n = 12, part `geng -t 12 3/8`; "two CPU hours" in 8 parts | | 14 min 47 s (so ≈ 2 CPU h in total); 169 260 lines, all present verbatim in the stored file; 1 NONE (`K?`@eDgdN_Fg`, in the list of 37) |
| Regeneration K₄-free n = 7, 8, 9 (`transversals.py minimal`) | | graph lists and tags identical; totals identical |
| `geng -k 10 i/7 \| transversals.py`, all 7 parts; "about seven minutes" | | 6 min 15 s; totals exactly 2894632 / 2109828 / 2787110 / 107522; list of 107 522 graphs identical to the stored file |
| Second pass `minimal` over the 107 522 graphs | 133 minimal | tag distribution identical to the stored file; 133 minimal graphs identical to `minimal_no_transversal.txt` |
| `schedules.py selftest` (not in README) | PROOF: compared with brute force for ≤ 5 vertices | 0 disagreements for n = 1…5; 1, 2, 7, 41, 388 labelled graphs with a schedule (= labelled triangle-free graphs); 4 min 24 s |
| `count --simple`, n ≤ 8 | only the Wagner graph lacks a simple schedule | confirmed (`GCrb`o` ≅ Wagner); Petersen has a simple schedule |

**Independent recomputation** (my own code, `hasse_indep.py`):

* Grötzsch: 0 Hasse orientations.
* And(4): 176 Hasse orientations, 0 without a triple diamond.
* Wagner: 64 Hasse orientations, every one with a diamond (Remark (2) after Theorem 10.1 confirmed).
* C₁₂(2, 3): 240 Hasse orientations, all without a triple diamond.
* The classification of all 37 graphs agrees with the stored tags and edge counts.
* The two "good" graphs have at most 2 common neighbours for any pair of vertices, as claimed.
* **Prop. 9.3(d) checked empirically.** For all 14 651 + 105 069 stored schedules (n ≤ 11),
  orienting lower → upper gives a Hasse orientation without a triple diamond (0 violations).

**Lean.** Neither file contains `sorry`, `axiom`, `native_decide`, `unsafe`, `implemented_by`,
`extern`, `macro`, `notation` or `opaque`.

* `lake env lean …/Erdos597ThreeColourable.lean` gives exactly the four documented axiom lines
  (`propext`, `Classical.choice`, `Quot.sound`) and nothing else. It took 2 min 59 s (documented:
  "about half a minute").
* `StatementCheck.lean` gives the same four lines, no warnings, in 4 min 48 s ("a few minutes").
* **Statements.**
  * `erdos_597_finite_of_colorable_three` is the Formal Conjectures statement with `CliqueFree 4`
    replaced by `Colorable 3`.
  * `erdos_597_finite_of_card_le_five` is the Formal Conjectures statement plus
    `Fintype.card W ≤ 5`.
  * Examples 1–3 of StatementCheck do what PROOF §8 says.
* **StatementCheck is a verbatim copy.** It equals the main file apart from the import line and the
  inserted `set_option` (which comes with an extra blank line).

### D. Hygiene

* No absolute paths of this machine, user names or e-mail addresses other than
  victoruceda2@gmail.com, in any file outside `review/` (also none in body.md, links.txt and
  tools.txt).
* `review/REPORT_E.md` mentions `~/erdos-mining/…` and `SP/…`. This is acceptable, and REVIEW.md
  explains `SP`.
* No employer, no secrets, no `.DS_Store`.
* `scripts/__pycache__/` contains 5 `.pyc` files. One of them, `orientations.cpython-314.pyc`,
  appeared during this review (01:00:02) from a run that was not mine; I suppress bytecode in all
  my runs. They are covered by `.gitignore`, but they must not be uploaded if the repository is
  published other than by `git push`.
* `envio597/enviar.sh` contains the author's address. It is not in links.txt and not in the
  repository: fine.
* body.md: 15 501 characters (≤ 20 000). tools.txt: 351 characters (≤ 400).
* links.txt: all four repository links use `VictorUceda/erdos-597-three-colourable` with branch
  `main` and existing paths (PROOF.md, lean/Erdos597ThreeColourable.lean, review/REVIEW.md). The
  other three links (two Hexagon, one DOI) match the reference list. The repository returns 404
  today, as expected.
* AI disclosure: clear in README, PROOF, body and tools. The inaccuracies are objections 2, 3
  and 18.
* Licences: objections 4 and 5.

---

## 3. Numbered objections

### MAJOR

1. **Wrong 3-colouring of And(4).**
   * **Location:** PROOF.md §10, Corollary 10.4, lines 1180–1181: "colour i ∈ ℤ/11 by 0 if
     i ∈ {0, 1, 2, 3}, by 1 if i ∈ {4, 5, 6, 7} and by 2 if i ∈ {8, 9, 10}".
   * **Problem:** with the note's own definition (i ~ i ± 1, i ± 4), the edges 0–1, 1–2, 2–3,
     4–5, 5–6, 6–7, 8–9 and 9–10 are monochromatic. The interval colouring is correct only for the
     representation i ~ i ± 4, i ± 5, i.e. after multiplying by 4. The conclusion (And(4) is
     3-colourable, so Theorem A applies) is true. But an explicitly false certificate in the
     section that is claimed as new will be spotted at once.
   * **Fix (verified by computer):** "colour i by i mod 3 for 0 ≤ i ≤ 9, and 10 by 1". Every
     neighbour of 10 (that is, 9, 0, 3, 6) has colour 0.

### MINOR

2. **tools.txt disclosure out of date.**
   * **Location:** `envio597/tools.txt`.
   * **Problem:** "Four separate Claude Opus runs refereed it". REVIEW.md lists five referees
     (A–E), plus round 3. "the enumeration script" (singular) predates `schedules.py`,
     `orientations.py` and `transversals.py`.
   * **Fix:** give the true number of referee runs after round 3, and say "the programs (four
     Python scripts)". The text stays well under 400 characters.
3. **Wrong date in REVIEW.md.**
   * **Location:** review/REVIEW.md, lines 5–6.
   * **Problem:** "There were three rounds, all on 25 December 2026". Round 3 is taking place on
     26 December 2026.
   * **Fix:** correct the date when the `@@ROUND3_…@@` placeholders are filled.
4. **Apache-2.0 §4(d): upstream NOTICE not carried over.**
   * **Location:** `NOTICE`.
   * **Problem:** `lefttosolve2/open-math-agents` has a NOTICE file: "Left to Solve
     (https://lefttosolve.com) Copyright 2026 Guillaume Baud and the Left to Solve contributors".
     A derivative work must carry the attribution notices of the upstream NOTICE. The repository's
     NOTICE names the repository, the blob and the licence, but not this copyright line.
   * **Fix:** add the upstream NOTICE line verbatim under the lefttosolve2 entry.
5. **Licence coverage unclear.**
   * **Location:** `LICENSE`, `README.md`.
   * **Problem:**
     * LICENSE assigns CC BY 4.0 to "Text, tables and data (README.md, PROOF.md, review/)". `data/`
       and `data/README.md` are not named.
     * `review/independent_enumeration.py` (code) falls under CC BY by that wording.
     * There is no URL for CC BY 4.0.
     * README.md never mentions the licence.
   * **Fix:** list `data/` explicitly, put `review/*.py` under Apache-2.0, add the CC BY 4.0 URL,
     and add a one-line "Licence" section to README.
6. **Lineage of the CH construction incomplete.**
   * **Location:** PROOF Remark (1) after Theorem 10.1, "Prior work" (bullet on the Erdős–Hajnal
     graph), README §3 and body.md "THE CONSTRUCTION".
   * **Problem:** [HHKK1, §1] states that its negative construction "uses the nested-interval
     method of Baumgartner–Hajnal [BH87] and Chen–Garti–Weinert [CGW]". The note traces the
     recursion only to EH71 → HHKK1 → Mele. CGW is even cited elsewhere in the note.
   * **Fix:** add one sentence, e.g. "[HHKK1] attributes its construction to the nested-interval
     method of [BH87] and [CGW] (the latter proves Larson's theorem under 𝔡 = ℵ₁)". Check, if
     possible, whether the CGW construction already has an (ii′)-type almost-disjointness rule.
7. **Novelty of C, F, G conditional on two unread papers.**
   * **Location:** README §3 "Claimed as new", PROOF "What is new" items 3, 6–8, and body.md
     "WHAT IS NEW".
   * **Problem:** [BH87] and [Ba89] are the standard sources on α → (α, ·) for ω₁·ω and partition
     ordinals. The note says it could not consult them, but only in connection with their use in
     remarks. It does not say that this limits the novelty claims for the ω₁·ω results (C, F, G,
     H). I could not access them either.
   * **Fix:** add to the novelty disclaimer: "[BH87] and [Ba89], which study partition relations for
     ω₁·ω, were not available; we cannot exclude that they contain graph-target results overlapping
     Theorems C, F or G."
8. **Missed consequence of a cited source.**
   * **Location:** PROOF "Prior work: Cover graphs", Fact 10.3 discussion, and "What is new"
     item 7.
   * **Problem:** [LLLT, Theorem 8] says that M_m(G) is a cover graph iff G is bipartite. With
     Corollary 10.2 this gives at once an infinite family of triangle-free graphs that are not
     ω-forced under CH: every M(G) with G non-bipartite triangle-free, e.g. M(C_{2k+1}). For each
     of them, ω₁² → (ω₁·ω, ·)² still holds in ZFC by Corollary D whenever G is ω-forced. The note
     mentions only the Grötzsch graph, and as stated it undersells the separation phenomenon of the
     Consequences paragraph.
   * **Fix:** add a sentence after Corollary 10.4, citing [LLLT, Theorem 8].
9. **"Prior work" omits two Erdős #597 artefacts.**
   * **Problem:** `miraleung/formal-conjectures-proofs` (Lean disproof of the infinite
     `erdos_597`, Dec 2026) and the Left to Solve reductions of `erdos_597.variants.finite` (R1:
     clique case, proved; R2: matchings / the rest) are not mentioned. Neither affects any claim.
     The infinite disproof is relevant to Remark 2 ("fails in general [HHKK1], [Yu3]").
   * **Fix:** optionally one clause each in "Recent work". This is listed as minor only because a
     hostile reader may ask why the Left to Solve finite-case entries are not mentioned while
     their EH proof is.
10. **Misattribution in a sentence about negative statements.**
    * **Location:** PROOF Fact 9.4, final paragraph: "for the two graphs in (b) and for 35 of the 37
      graphs in (c) the absence of a schedule also follows from Proposition 9.3(d) and Fact 10.3".
    * **Problem:** Fact 10.3 covers only the two 11-vertex graphs. For the 35 graphs it is the
      `classify` computation of the proof of Theorem 11.1.
    * **Fix:** "… from Proposition 9.3(d), Fact 10.3 and the computation in the proof of
      Theorem 11.1".

### COSMETIC

11. **Timings.**
    * README §4: `orientations.py brute` "(some minutes)". It took 18 s here (Python 3.15);
      "under a minute to a few minutes" would be safer.
    * lean/README: "about half a minute" for the main file. It took 3 min here, presumably cold
      caches; say "half a minute to a few minutes".
12. **Header lines in the data files.**
    * `data/no_transversal_n07-09.txt` says "Output of: geng -k N | python3 scripts/transversals.py
      minimal". The actual output has a `without: ` prefix and no `# N = ` prefix, so the file was
      reformatted.
    * `schedules_n01-10.txt` has three header lines that the regeneration command does not produce.
    * **Fix:** say "(reformatted)" or "with a header added".
13. **README §4 comment.** `geng -t 10 | … count  # redo the search (Fact 9.4)` redoes only
    Fact 9.4(a), for 10 vertices; smaller graphs follow by adding isolated vertices. Say
    "(Fact 9.4(a))" and point to data/README for (b) and (c).
14. **`selftest` not documented.** The brute-force comparison quoted in PROOF Fact 9.4
    (`schedules.py selftest`, 0 disagreements, ~4.5 min) is not listed in README §4. Add it.
15. **`count --simple` label.** For graphs without a *simple* schedule it prints "no schedule:".
    Print "no simple schedule:".
16. **Ambiguous "theirs" in body.md.** In "WHAT IS NOT MINE", third bullet: "That ω-forced graphs
    are triangle-free under CH is theirs" follows the sentence about Mele, so "theirs" is
    ambiguous. Write "is due to Erdős and Hajnal (under GCH; Larson: 𝔡 = ℵ₁ suffices)".
17. **"one inserted line".** NOTICE, `make_statement_check.sh` and lean/README say StatementCheck is
    verbatim "except for one inserted `set_option` line". The generator inserts a blank line and the
    `set_option` line. This is harmless but literally two lines.
18. **Model names.** tools.txt names "Claude Fable 5.2" as the author model and REVIEW.md
    "Claude Opus" as the referees; README and PROOF say only "Claude (Anthropic)". Use the same
    model names in README §6 as in tools.txt, for consistency of the disclosure.
19. **README file table.** `review/REPORT_*.md` is described as "the verbatim reports of the second
    and third rounds". REPORT_E is the confirmation pass of round 2. Fill in accurately when the
    round 3 reports are added.
20. **[LLLT] citation.** It is cited only as arXiv:1202.5720 (2012). If a journal version exists,
    cite it; I did not check.
21. **`scripts/__pycache__/`.** It is present in the directory (gitignored). Delete it before
    publishing, in case the upload is not done with git.

---

## 4. What I could not check

* [BH87] and [Ba89]: no access. Whether they contain graph-target results for ω₁·ω is open (see
  objection 7).
* [EH66], [Er87], [Ko25], [CGW] and [HHKK2]: not re-read in this round. They were checked by
  referees D and E. The same applies to EH71 p. 182, i.e. (4.3), which I saw only as images and
  did not re-read.
* [Yu1]–[Yu3] content: only the Zenodo titles and dates confirmed.
* Whether [LLLT] appeared in a journal.
* General web coverage is limited to the two search queries listed above. Hexagon, Plasma and the
  Palomar registry were not searched in this round.
* The mathematical correctness of §§9–11 (Theorem 9.2, Theorem 10.1) was out of scope. I only
  checked data-level consequences (Prop. 9.3(d) on stored schedules) and the computer facts.
* The full 12-vertex search was not repeated: one part of eight was regenerated, and the
  certificates for all 12-vertex graphs were checked.
