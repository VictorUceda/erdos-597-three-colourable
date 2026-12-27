# Adversarial review and what changed because of it

All referees were separate runs of AI models: Claude Opus (Anthropic) for referees A–G, I and
K–N, and GPT-6.3-astra (OpenAI, run in Codex) for referees H, J and O. Each was given the text, the
Lean files, the scripts and the sources we had, was asked to break the proofs and the novelty
claims, and **was not told any verdict**. No human expert has refereed this note. There were five
rounds, on 25 and 26 December 2026. Rounds 1 and 2, and a confirmation pass by a fifth referee
after the revision, concern the part of the note that is now §§0–8 and the Appendix. Rounds 3, 4
and 5 concern §§9–11, which were written afterwards and grew between the rounds: round 3 saw the
schedules of Theorem 9.2, the construction under CH and the census up to 12 vertices; round 4 the
schedules with sinks; round 5 the complete note, in particular the schedules with sinks and
couplings, the admissible orders and the graphs with 13 and 14 vertices. The corrections made
after round 5 were examined in two confirmation passes, by referees L and M. Finally referees N
and O compared what the note says about the three notes of Yi Yu with the sources of those
notes.

The verbatim reports are in [`REPORT_C.md`](REPORT_C.md) and [`REPORT_D.md`](REPORT_D.md) (round 2;
they refer to the text as it was before the revision described below), [`REPORT_E.md`](REPORT_E.md)
(the confirmation pass), [`REPORT_F.md`](REPORT_F.md) and [`REPORT_G.md`](REPORT_G.md) (round 3),
[`REPORT_H.md`](REPORT_H.md) and [`REPORT_I.md`](REPORT_I.md) (round 4),
[`REPORT_J.md`](REPORT_J.md) and [`REPORT_K.md`](REPORT_K.md) (round 5),
[`REPORT_L.md`](REPORT_L.md) and [`REPORT_M.md`](REPORT_M.md) (the confirmation passes after
round 5), and [`REPORT_N.md`](REPORT_N.md) and [`REPORT_O.md`](REPORT_O.md) (the two checks of
the passage on the notes of Yi Yu).
Every report refers to the text as it was when the referee read it; in particular its
line numbers are those of that version. The reports mention paths on the machine where the
referees ran: `SP` is a scratch directory, `stage597`, `PUB` and
`~/erdos-mining/publish/erdos-597-three-colourable/` are working copies of this repository, and
`ronda4`, `ronda5` and `envio597` are working directories. None of them is part of this
repository. (In `REPORT_F.md` the full path of the scratch directory was abbreviated to `SP`;
nothing else in the reports was changed.)
`independent_enumeration.py` is the enumeration that referee C wrote from scratch, and
`check_yu.py` is the script of referee N.
[`referee_J/`](referee_J/) contains the programs that referee J wrote, with the logs of their
runs; in its `reproduce.sh` and `literal.py` the relative path to the data was adapted to this
repository, and nothing else was changed. [`referee_K/`](referee_K/) contains the programs that
referee K wrote; the section on referee K below says how they were prepared for publication.

## Summary

| Referee | Scope | Errors in the mathematics | Other findings |
| --- | --- | --- | --- |
| A | first version: the infinite combinatorics | none | 2 serious (uncited recent work), 9 minor |
| B | first version: finite part, table, Lean | none | 6 minor |
| C | §§0–8: every proof, Lean, script | none | 13 minor |
| D | §§0–8: novelty, prior work, citations | not in scope | 4 major (attribution), 12 minor |
| E | §§0–8 after the revision: the added mathematics, the attributions, whether C and D were answered | none | 1 major (editorial), 11 minor or cosmetic |
| F | §§9–11 as of round 3 (schedules, Theorem 10.1 under CH, small graphs): every proof, all stored schedules, every count | none in the proofs; one wrong explicit detail (the 3-colouring of And(4) in Corollary 10.4) | 3 minor, 3 cosmetic |
| G | §§9–11 as of round 3: novelty, attributions, internal consistency, reproducibility, hygiene | not in scope | 1 major (the same 3-colouring), 9 minor, 11 cosmetic |
| H | schedules with sinks (Lemmas 9.5, 9.6, Theorem 9.7, Proposition 9.8, Fact 9.9) and the resulting statements for 12 vertices | none in that material; the 3-colouring of And(4) again (the text it was given predated the round-3 corrections) | 3 minor, 1 cosmetic |
| I | the same as H | none | 4 minor, 4 cosmetic |
| J | the complete note; in depth the schedules with sinks and couplings (Lemmas 9.12, 9.13, Theorem 9.14, Proposition 9.15), the admissible orders, the census of 14 vertices, Theorem 11.2 and Corollary 11.3 | "no gap in Theorem 9.14"; one false side remark (J1) and three statements whose literal reading needs "distinct" (J3–J5) | 10 minor, 2 typos in all |
| K | the computational part of §§9–11: the programs and data for couplings, orientations, admissible orders and the census of 14 vertices; Lemmas 9.12, 9.13 and 10.5 | "no counterexample and no wrong count"; one statement whose literal reading needs "distinct" (K2, the same as J4) | 1 major (a program cited in the text was missing from the copy it read), 6 minor, 1 typo |
| L | confirmation pass after J's report: the corrections to the note, to the README, to `scripts/couplings.py` and to this file | none; J1–J10 and J12 resolved, J11 only partly (L1) | 5 minor, 4 typos |
| M | final confirmation pass: every change made after the reports of K and L (the note, the README, `data/README.md`, the new programs and data), and the new commands, which it ran | none ("no error in a theorem, a proof, a count or a data file"); K1–K8 and L1–L9 resolved, L6 only partly (M6) | 5 minor, 7 typos |
| N | what the note and the README say about the three notes of Yi Yu, [Yu1]–[Yu3], compared with the TeX sources of those notes | none ("no false mathematical statement"); [Yu1] and [Yu3] were understated in three places | 4 minor, 6 typos |
| O | the same passage as N, in the same version (before the corrections made after N's report) | none ("no reason in these sources to dispute the claimed advance for s, t ≥ 2"); the same understatements as N | 4 minor, 6 typos |

Every objection was acted on or answered; the tables below say how. The main consequences were:

- **Round 1** led to a different and stronger note. Referee A found the preprints [HHKK1], [HHKK2]
  and [Yu1], which the first version did not cite. [Yu1] already contained the main corollary of
  the first version (graphs that become bipartite after deleting one vertex). Reading [HHKK2] then
  gave the method for Theorem A. The first version was never published.
- **Round 2** corrected the attribution. Referee D showed that the case s = 1 of Theorem A and
  the bipartite case of Theorem C follow from theorems of Erdős and Hajnal of 1966–71, and that
  the repository `rpinho/erdos-597-books` itself calls its results known. (The same holds for
  Theorem B with s = 1; that remark is ours.) The note now says so in §0, in "Prior work" and in
  two remarks (after Lemma 2.3 and after Proposition 4.2), and the list "What is new" was cut
  down accordingly.
- **The confirmation pass** found no error in the revised text and twelve smaller points, among
  them that the new cases of Theorem A are s, t ≥ 2 (not s ≥ 2), and that every step of the
  recursion in Proposition 4.2, not only the first, is a remark of [HHKK2].
- **Round 3** found no error in the proofs of §§9–11 and one false certificate: the 3-colouring of
  And(4) in Corollary 10.4 was not proper for the labelling used. It is now "i mod 3". The round
  also led to these changes. The sentence after Fact 9.4 now says correctly which computation
  excludes schedules for which graphs. "Prior work" and the remark after Theorem 10.1 now say that
  [HHKK1] traces its construction to [BH87] and [CGW], and what we found in [CGW]. The novelty
  statement now says that the missing papers [BH87] and [Ba89] limit the claims for items 3, 6, 7
  and 8. A remark after Corollary 10.4 uses [LLLT, Theorem 8] to give an infinite family
  M(C_{2k+1}) of graphs for which the relation on ω₁·ω is independent of ZFC. Two further
  Problem 597 repositories are now mentioned. Outside the text, the upstream copyright line was
  added to `NOTICE`, the licence coverage was clarified, and the README now documents more
  commands, with corrected timings.
- **Round 4** found no error in the schedules with sinks. The sentence on `scripts/sinks.py
  examples` was false for H₁; the script now checks the sequence printed in Fact 9.9, in the
  circulant labelling. The remark after Theorem 9.7 was reworded. It now says that the condition
  w_u ≠ w_{u′} is what the proof uses, and it cites referee H's sketch under CH of the limit of
  the proof. It also says that the other two conditions on w_u cannot be dropped if ZFC is
  consistent, with referee I's sequence for the Grötzsch graph as the example. The proof of
  Theorem 9.2 now says that (A) and (B) concern individual instances of the invariants, and that
  the invariants are asserted only between steps. The creation and pick of a sink count as one
  step. The passages that Fact 9.9 had made obsolete were rewritten: Fact 9.4, Theorem 11.1,
  Corollary H, the questions and the legend of `data/no_schedule_12.txt`. The proof of Theorem 11.1
  now cites Proposition 6.1(a) and (b), keeps the `classify` computation, and has a paragraph on
  which statements rest on exhaustive negative searches.
- **Round 5** found no gap in the proof of Theorem 9.14 and no error in the census of 14 vertices.
  Referee J decided the existence of schedules with sinks and couplings with a program of its own
  that encodes the definitions as a satisfiability problem: none for the triangle, for the 1 852
  triangle-free graphs with at most 13 vertices that have no Hasse orientation without triple
  diamond, or for the 153 minimal such graphs with 14 vertices; one for each of the 758 graphs;
  none for the eleven graphs of `data/open_14.txt`; and none without couplings for any of the
  769. With a second program, based on another criterion, J re-tested every list
  of graphs without a Hasse orientation without triple diamond and every test for minimality
  (1, 2, 3, 34 and 153 minimal graphs with 3, 11, 12, 13 and 14 vertices). The corrections: the
  underlying graph of the directed theta is Θ(2, 2), not a graph of 𝒯; "distinct" was added to the
  definition of a live triple, to Proposition 9.15(b) and to Proposition 10.6(a); the sentence "no
  theorem depends on these negative statements" was made precise; Question 11.4(2) now names its
  four properties; and the two passages that cited a referee's program for the orientation
  searches now cite the report in which that program was actually run on the graphs concerned.
- **Referee K** (round 5, programs and data) re-derived the computational statements of §§9–11
  with programs of its own and found no wrong count. Its objections were about what the reader
  can repeat and about what has to be trusted. As a result the note now says what the census of
  14 vertices rests on (on `geng`, whose count agrees with the OEIS, and on a run whose
  262 914 179 sequences were checked but are not stored), the repository gives the numbers of
  that run for each of its 512 parts, the commands for the graphs with 15 vertices of Fact 10.7
  are documented, the self-test of the checker for couplings covers condition (C) and (S2⁺)(e),
  and four points on which the definition of couplings was silent are settled in a paragraph
  after it. K's own exhaustive search confirms that eleven graphs have no schedule with sinks
  and couplings. While answering K we found two wrong running times in our documentation (the
  census took about three hours, not one; the search for couplings takes minutes, not hours).
- **The confirmation pass after round 5** (referee L) found that the corrections had resolved
  J's objections except one: in Question 11.4(2) the hypothesis "ZFC is consistent" was still
  missing at the two statements of equivalence. It also found that our new sentences about [CGW]
  described only one of the two constructions of that paper for λ² ↛ (λκ, 4)² and simplified a
  condition, and that Fact 9.10 and the summary above attributed slightly more to referee J's
  programs than J had run. All of this was corrected.
- **The final confirmation pass** (referee M) found no error in a theorem, a proof, a count or a
  data file, and that the objections of K and L had been resolved, one of them only partly. It
  repeated 14 further parts of the census of 14 vertices, among them the largest one, and
  compared `scripts/couplings.py` with a checker of its own on more than 700 000 sequences. Its
  objections: three running times in `data/README.md` were wrong or missing; a paragraph did not
  say that Theorem 11.2(b) also depends on the completeness of the census; the notes on
  `sinkc.c` had become out of date; and points of wording. All were corrected.
- **The check of the passage on the notes of Yi Yu** (referee N) found no false statement, but
  three places where the note said less than those notes contain. The target of [Yu1] contains
  K_{1,t,ℵ₁}, so the whole case s = 1 of Theorem A is there, and not only its finite form. [Yu3]
  has a positive theorem too, whose target contains that of [Yu1] and has only 3-colourable
  finite subgraphs. And Step 2 of the proof in [Yu1] proves directly the statement that we quote
  from [EH71, (4.3)]. "Prior work", the paragraph after Theorem A, remark 2 of §0, the remark
  after Proposition 4.2, the bibliography and the README were corrected accordingly.
- **A second check of the same passage** (referee O, a run of the other AI system) read the same
  version as N; its report arrived after the corrections made for N, and it may not be
  independent of N's report (see below). It found no false statement either, and ten points,
  nearly the same as N's. Seven had been corrected already. The other three were corrected now:
  the notes of Yi Yu say that they are not formalized "in Lean", and not that there is no
  formalization; Step 1 of [Yu1] is stated for m ≥ 1; and the octahedron is a finite subgraph of
  the first new case K_{2,2,ℵ₁}, and not "the first" of the cases s, t ≥ 2.

## Round 1: the first version

The first version (not published) proved the relation for K₁ + H with H in the class 𝒯, and for
graphs with a vertex meeting all triangles; it also had a section on finite Ramsey graphs for the
triangle, which tried to reach further graphs through the relation ω₁² → (ω₁·ω, 3, 3)² of
Baumgartner and Hajnal, and a Lean proof for graphs K_{1,s,t}. Of that version, the present note
keeps §2, §6 (Theorem 6.2 and Proposition 6.3) and the Appendix. The section on finite Ramsey
graphs was dropped: Theorem A covers its targets directly.

### Referee A (infinite part)

Verified line by line, and found correct: Lemmas 2.1–2.3, (1.1), (1.2), Theorem 6.2 (all five
properties, with Claims 1–3 of the pentagon gluing), Proposition 6.3 (a) and (b), the cycles of
6.4, and the Appendix. Found no contradiction with the CH construction of [HHKK1].

| # | Objection | Action in the present note |
| --- | --- | --- |
| A1 (serious) | [Yu1] is not cited; it gives the relation for K₁ + K_{s,ℵ₁} and for graphs made bipartite by deleting a vertex. | Cited. That case is no longer claimed (and by round 2 it is classical). |
| A2 (serious) | [HHKK1] and [HHKK2] are not cited; the framing of the open problem is out of date. | Both cited; "Status of the question" rewritten; the method of [HHKK2] is credited for §§3–4. |
| A3 | The side claim about the infinite graph K₁ + K_{s,ℵ₁} has a gap when a row has no uncountable independent set. | Theorem A is now stated as "contains K_{s,t,ℵ₁}"; that case is case (a) of Proposition 3.3, where Lemma 3.1 gives a clique with uncountably many common neighbours. |
| A4 | "ω-forced" is the same as ω₁·ω → (ω₁·ω, H)²; say so. | Proposition 6.1(a). |
| A5 | The step "some vertex is joined to a set of type ω₁·ω" should be attributed to [EH71, (4.3)], with a page reference. | Done after reading the scan of [EH71] (p. 182): "Prior work" and the remark after Proposition 4.2. |
| A6 | Appendix, condition (2): must include the row chosen at the same step. | "(including a_η)". |
| A7 | A lemma of the first version referred to "the proof of Lemma 2.3" although only its first paragraph was used. | That lemma is not in the present note. |
| A8 | Lemma 2.2: say what happens for s = 0. | "For s = 0 take S = ∅." |
| A9 | The claim about chromatic number 4 needs "in ZFC". | Added (Corollary D). |
| A10 | The bipartite statement may be folklore. | It is classical: [EH66, Corollary 5.6], see round 2, D-M2. |
| A11 | (1.2): say that a set uncountable in infinitely many rows contains a stock. | Said in §1. |

### Referee B (finite part, table, Lean)

Found nothing fatal or serious. Its objections B1–B3 concerned the section on finite Ramsey graphs
(an imprecise citation of Nešetřil–Rödl, a novelty claim that ignored Reiher–Rödl–Schacht and
Bikov, and the unread primary text of [BH87]). That section is not in the present note, and
[BH87] is now quoted only through sources we read ([Er87], [Ko25], [CGW]) and is not used in any
proof.

| # | Objection | Action in the present note |
| --- | --- | --- |
| B4 | `StatementCheck.lean` proved only "Formal Conjectures statement ⇒ a typed-out copy of our statement" and did not contain our theorem. | It is now generated from the main file (import + a copy that is verbatim except for one inserted `set_option` line + three examples), so the examples refer to the theorems actually proved, in both directions (§8). |
| B5 | §8 overstated which lemmas are formalized. | §8 rewritten for the new Lean file: correspondence, five differences, and the list of what is not formalized. |
| B6 | A docstring said "all graphs on at most five vertices" without "K₄-free". | Corrected in the Lean file. |

Referee B also counted the K₄-free graphs with its own generator: 1, 2, 4, 10, 29, 120, 685 (and
6431 on eight vertices), in agreement with `scripts/seven_vertices.py`.

## Round 2: the present note

### Referee C (mathematics, Lean, script)

Verdict: "no FATAL and no MAJOR problem". The referee checked every step of §§1–7 and of the
Appendix (see `REPORT_C.md` for the list, including the edge cases s = 0 and t = 0), compiled both
Lean files (exit code 0, the three standard axioms only), read the statements of the public
theorems and searched the file for escape hatches (`sorry`, `axiom`, `native_decide`, `unsafe`,
notation or macro definitions: none), re-derived the enumeration with a program written from
scratch and with nauty (`geng -k`), and tried to refute Theorem A with the CH graph and the ZFC
graph of [HHKK1] (§1.D of the report: in the CH graph all edges are descending and every vertex
has at most one neighbour in each later row, so any K_{2,2,ℵ₁} has its ℵ₁-part in one row and its
parts in consecutive blocks of rows, which [HHKK1, Proposition 5.3] does not forbid).

| # | Objection (all minor) | Action |
| --- | --- | --- |
| C1 | (1.2): the "since" clause gave the direction that is not needed. | Now "Since a stock has order type ω₁·ω". |
| C2 | "tight" is used for graphs on 𝔾′ and for row systems. | §1 has a sentence showing that the two uses agree. |
| C3 | Fact 7.1: why is there a 5-cycle, and the case of five vertices. | Both added. |
| C4 | "Not covered by Theorem B" should say "in ZFC": under MA(ℵ₁) everything is ω-forced. | "Why C̄₇ is not covered" and 7.2 reworded. |
| C5 | Corollary E: the parenthesis about A = ∅ was confusing. | Proof reworded. |
| C6 | The script did not identify W₅; its docstring promised "at most six vertices" without enforcing it. | The script now asserts that the 6-vertex graph of chromatic number 4 is W₅ and that the exception on seven vertices is the complement of C₇; docstring corrected. |
| C7 | §8: list the infinite form of Theorem A, Lemma 2.3 and Proposition 6.1 as not formalized; pin the Formal Conjectures commit. | Done. |
| C8 | §8: three further differences between the formal and the written proof. | Listed (differences 2, 4, 5) and `red_of_pattern` = (1.2) added to the correspondence. |
| C9 | A pointer to stale files `lean/README.md`, `NOTICE`. | `lean/README.md` rewritten; `NOTICE` was already correct (confirmed by referee D). |
| C10 | The heading of Theorem C read like a characterisation. | "(sufficient conditions for a graph to be ω-forced)". |
| C11 | Question 7.4: "smallest" is ambiguous. | "the only K₄-free graph with at most seven vertices for which we do not know the answer". |
| C12 | §8: example 1 of the statement check pins the conclusion only; example 2 pins the hypothesis. | Said in §8 and in `lean/README.md`. |
| C13 | Lemma 2.3: "N countable" should be "countably infinite". | Corrected. |

The 14 linter warnings that the referee saw when compiling `StatementCheck.lean` ("more than one
module docstring") are gone: the generator inserts one `set_option` line after the imports.

### Referee D (novelty, prior work, citations)

Verdict: no prior source found that contains Theorem A for s ≥ 2 (the octahedron, K_{s,t,ℵ₁},
finite 3-colourable graphs), Theorem B for non-bipartite H, the non-bipartite part of Theorem C,
Corollary D or Corollary E; three sources say explicitly that K₂,₂,₂ was open ([Yu2], [Yu3], the
`oneski` dossier). Nothing fatal. The sources searched are listed at the end of `REPORT_D.md`.

Before acting on the report we read the sources ourselves: the scans of [EH71] (pp. 173, 176–177,
181–183), [EH66] (definitions, 3.1 and Corollary 5.6) and [Er87] (pp. 223–224); [CGW] (pp. 3–5);
Komjáth's survey (Problems 13, 44, 46, 53–54); the two preprints of Howe et al.; the README files
of `rpinho/erdos-597-books` and `ChanTinPing/Erdos_1171_Lean`. The quotations from the papers of
Yi Yu were at first supplied by the referee; after the confirmation pass (E4) we read the three
notes ourselves, in the TeX sources deposited on Zenodo.

| # | Objection | Action |
| --- | --- | --- |
| D-M1 (major) | The case s = 1 of Proposition 4.2 and Theorem A is the neighbourhood theorem (4.3) of [EH71]; the note credited it to [HHKK2] and [Yu1]. | Accepted. §0 (after Theorems A and B), "Prior work" (first and third bullets), the remark after Proposition 4.2, and items 1, 2 and 4 of "What is new". |
| D-M2 (major) | The bipartite case of Lemma 2.2 follows from the Erdős–Hajnal theorem on graphs of uncountable chromatic number [EH66]. | Accepted, **with a correction**. The referee's justification, "a tight row system has uncountable chromatic number", is false for systems with ω rows: the complete ω-partite graph with uncountable parts is tight and has chromatic number ℵ₀. What is true, and proved in the remark after Lemma 2.3, is that a tight row system has *colouring number* greater than ℵ₀, and [EH66, Corollary 5.6] is stated for the colouring number. For graphs on ω₁² (ω₁ rows) the argument with the chromatic number is correct and is the one given in "Prior work". |
| D-M3 (major) | C₄, K₄ − e and the books were presented as new Lean results of `rpinho`; that repository says they are known corollaries of [BH87] and [EH71]. | "Prior work" now says exactly that. |
| D-M4 (major) | A sentence about the content of [Ba89], which we have not read; and CH ⇒ ω₁·ω ↛ (ω₁·ω, 3)² is due to [EH71]. | The negative relation is now cited as [EH71, Theorem 1 and Corollary 1] (read in the scan; stated there under GCH) with Larson's theorem via [CGW, Fact 1.1]; [Ba89] is cited only through [HHKK1, Theorem 7.1] and [CGW, p. 5], and the header says that we could not consult it. |
| D-m1 | Cite [BH87] through sources actually held. | [Er87, pp. 223–224], [Ko25, Problem 13], [CGW, pp. 3–5]. |
| D-m2 | [EH71, Theorem 5] gives all μ < ω₁². | Said. |
| D-m3 | Lemma 2.3 and (1.2)/(1.3) are standard and uncredited. | Lemma 2.3 is headed "a standard argument"; (1.2), (1.3) are credited to [HHKK2, §2] and [HHKK1, Lemma 2.1]. |
| D-m4 | The credit for Lemma 4.1 should be more precise; "with a shorter proof" is self-favouring. | Reworded: our proof applies directly to the second assertion the recursion that [HHKK2] uses for the first. |
| D-m5 | Labels for AI assistance were applied to some papers and not to others. | The recent sources whose authors describe the use of AI ([HHKK1], [HHKK2], [Yu1], `rpinho`, White and Claude, and later [Me]) carry that description, and the note has a "Disclosure" paragraph about itself. |
| D-m6 | [HHKK2] was also accepted by the Plasma registry; in both cases by AI review. | Said. |
| D-m7 | [Yu2] is about an infinite graph T⁺; the seven-vertex graph is a corollary. | Corrected in both places. |
| D-m8 | Remark 2 omitted earlier positive infinite instances. | Remark 2 now mentions K_{n,ℵ₁} (classical) and [Yu1]–[Yu3]. |
| D-m9 | Independence is relative to the consistency of ZFC; the MA side rests on a theorem we did not read. | Header reworded. |
| D-m10 | `NOTICE` is correct; mention the earlier Lean formalization of [HHKK2] by Chan Tin Ping. | Mentioned in "Prior work", `README.md` and `lean/README.md`. Our file was written without using or reading that code. |
| D-m11 | Context: graphs of uncountable chromatic number contain all long odd cycles (Erdős–Hajnal–Shelah). | "Prior work" and a paragraph in 6.4, which also says that odd cycles are not new for the relation on ω₁². |
| D-m12 | "No graph of chromatic number 4" should be "no finite graph". | Corrected. |

One further point, found while checking D-M1 against the scan: the bound on μ in hypothesis (i) of
the theorem with conclusion (4.3) is hard to read in the scan, and the referee and we read it
differently. The note therefore quotes the theorem in the form in which it is applied in the proof
of [EH71, Theorem 5] (Case 1), where there is no ambiguity: μ < ω₁² for a graph on ω₁².

## Confirmation pass (referee E)

After the revision a fifth referee received the revised note, the reports of round 2 and the
repository, and was asked to check the mathematics that the revision had added, to check the
attributions against the scans and texts, and to say for every objection of round 2 whether it
had really been answered. Verdict: "no FATAL error, and no error in the mathematics the revision
added"; both Lean files compiled with exactly the advertised output, and the two enumeration
programs reproduced the counts. The table of round-2 objections in `REPORT_E.md` marks all of them
as resolved, two of them only partly (D-M4, D-m5); these are E3 and E4 below.

| # | Objection | Action |
| --- | --- | --- |
| E1 (major, editorial) | This file announced a confirmation pass but contained a placeholder instead of it. | This section; the README now describes the reviews correctly. |
| E2 | "The new cases are s ≥ 2" is too broad: Theorem A is symmetric in s and t, and K_{s,1,ℵ₁} is the classical case. | "s, t ≥ 2" in §0, in "What is new" and in the README. Theorem B is now said to be new for s ≥ 2 and H not bipartite. |
| E3 | Proposition 6.1(b) cited [EH71] alone for a statement under CH; [EH71] assumes GCH. | "[EH71] under GCH; [CGW, Fact 1.1] under 𝔡 = ℵ₁". Section 10 now contains a self-contained proof under CH (Theorem 10.1). |
| E4 | Sentences about the notes of Yi Yu that we had not verified, one of them possibly attributed to the wrong note. | We read [Yu1]–[Yu3] in the TeX sources on Zenodo. Both sentences are in the notes: the discussion section of [Yu2] says that the general finite problem remains open and that its argument does not settle K₂,₂,₂, and [Yu3] says the same about its own theorem; the bullet now gives both. "According to the paper" became "according to the abstract and the 'Provenance' section of the paper". A sentence was added on Step 1 of [Yu1], which contains the bipartite case of our Lemma 2.2. |
| E5 | README: the odd wheels were written K₁ + C_{2k+1} without k ≥ 2 (k = 1 is K₄). | Corrected; K̄_s + C_{2k+1} added. |
| E6 | The credit to [HHKK2] for Proposition 4.2 was understated: every step of the recursion, not only the first, is the remark after their Lemma 3.1. | Reworded in "Prior work", after Lemma 4.1 and after Proposition 4.2: what is added is the observation that the step can be iterated and combined with Lemma 2.2. |
| E7 | "Follows from results of 1966–71" hides two lemmas of the note. | "by a short argument using two standard lemmas (Lemmas 2.3 and 3.1)". |
| E8 | Lists of ingredients that disagreed with each other; "everything beyond rule 1" is too much; (1.3) is an analogue of a statement of [HHKK2], not that statement. | Lemma 3.1 added where it was missing; "the new parts are rules 3 and 4 and Proposition 6.3"; a sentence comparing Property 3 with Lemma 7.3; "(1.3) is the analogue of (1.2) for ω₁·ω". |
| E9 | Colouring number: "if" should be "if and only if". | Corrected. |
| E10 | Four inaccurate sentences in this file; `NOTICE` said "verbatim copy". | Corrected (round-2 summary, rows B4, C6 and D-m5; `NOTICE`). `seven_vertices.py` now asserts that the exception is the complement of C₇. |
| E11 | §8 quoted `^ 2` instead of `^ (2 : ℕ)`; the lists of differences in §8 and in `lean/README.md` disagreed; the compile time; a heading in the Lean file without "K₄-free". | All four corrected. The two lists are now the same six items (the new ones: the enumerations `e i` in `reduction`, and the hypothesis `hback`). The heading is a comment; the file was recompiled and the SHA-256 in `lean/README.md` updated. |
| E12 | "Cannot be proved ω-forced in ZFC" is relative to the consistency of ZFC. | "(if ZFC is consistent)" added in both places. |

## Round 3: §§9–11 (referees F and G)

Both referees are runs of Claude Opus (25–26 December 2026). Each received §§9–11 as they were
then: schedules and Theorem 9.2, the construction under CH (Theorem 10.1) and the small graphs.
Referee F checked the mathematics and the computations. Referee G checked novelty, attributions,
consistency, reproducibility and hygiene.

### Referee F (mathematics and computations)

Verdict: "no error in any proof"; "one wrong explicit statement" (the 3-colouring of And(4)) and
a few imprecisions. F re-derived Lemma 9.1, (9.1), (9.2), Theorem 9.2 (every invariant at every
creation, pick and clean-up), Proposition 9.3, Theorem 10.1 and the corollaries of §§10–11. F
checked the literature remarks against [EH71], [HHKK1], the README of [Me] and [LLLT]. All of F's
programs are its own:

- a literal checker of (S1)/(S2), run on **all** stored schedules: 14 651, 105 069 and 1 262 143
  valid; 0, 2 and 37 marked NONE; 0 invalid;
- a comparison with nauty, which showed that each data file contains every triangle-free graph
  exactly once;
- two exhaustive schedule searches. They agree on all small graphs, find no schedule for the
  Grötzsch graph, for And(4) and for all 37 twelve-vertex exceptions, and confirm that the Wagner
  graph is the only triangle-free graph with at most 8 vertices without a simple schedule;
- an orientation search, validated by brute force, which reproduced Fact 10.3 and the
  classification of the 37 graphs (24 noncover, 11 cover, 2 good);
- a C program that reproduced every entry of the table of §11, the minimal graphs (1, 5, 21, 133)
  and the statement about blocks.

| # | Objection | Action |
| --- | --- | --- |
| F1 (error in a stated detail) | Corollary 10.4: the 3-colouring of And(4) by blocks {0–3}, {4–7}, {8–10} has monochromatic edges for i ~ i ± 1, i ± 4. | Corollary 10.4 now colours i by i mod 3 and says that the edge differences 1, 4, 7, 10 are not divisible by 3. |
| F2 | After Fact 9.4: Fact 10.3 concerns only the two 11-vertex graphs, not the 35 twelve-vertex graphs. | Now "from Proposition 9.3(d), together with Fact 10.3 (for (b)) and the computation in the proof of Theorem 11.1 (for (c))". |
| F3 | "No theorem depends on such a negative statement", but Question 11.3(3), Theorem 11.1(c) and Corollary H relied on the search being exhaustive for the two `good` graphs. | Those statements were replaced after round 4: both graphs have schedules with sinks (Fact 9.9). The paragraph after Fact 9.4 says that for these two graphs the absence of a schedule rests on the search alone, and is used only to say that Theorem 9.7 covers more graphs than Theorem 9.2. |
| F4 | Proof of Theorem 9.2: the list in (A) omits (I4) for triples (u, w, v); the definition of a live triple does not say that u is open. | (A) now treats triples (u, w, v): only the row n(v) is mentioned. The definition of a live triple now says that u is open, by (S1). |
| F5 (cosmetic) | Theorem 10.1: "pattern" differs slightly from [HHKK1, §4]. | Remark (1) after Theorem 10.1 states the difference and says that it does not affect the argument. |
| F6 (cosmetic) | The preamble of §9 does not list everything §§9–11 use. | The preamble now lists (1.1), 𝒯, Θ(s, m), Proposition 6.1, Theorems A and B, Lemma 7.3, and the consistency of CH and of MA(ℵ₁). |
| F7 (cosmetic) | F did not run `schedules.py selftest`; it judged the repository's search exhaustive. | No action needed (a comment). The selftest is listed in the README; referee G ran it. |

### Referee G (novelty, attribution, consistency, reproducibility, hygiene)

Verdict: "in good shape on everything outside the proofs"; framing as a partial result "honest and
consistent". G searched arXiv, Zenodo, GitHub (repositories and code), erdosproblemaday.com and
the web on 26 December 2026; the queries are listed in `REPORT_G.md`. G found no source containing
the results of §§9–11. G checked the attributions to [EH71], [HHKK1], [Me] and [LLLT], the
`oneski` dossier, the Left to Solve blob and the Formal Conjectures commit, and confirmed them. G
checked every number across the texts and data files. G ran every documented command and got the
documented output. It regenerated the data for n ≤ 11, one eighth of n = 12 and the whole K₄-free
census for 10 vertices, and ran `schedules.py selftest`. G wrote an independent Hasse-orientation
program; it reproduced Fact 10.3 and the classification of the 37 graphs. G checked
Proposition 9.3(d) on all stored schedules with n ≤ 11. G compiled both Lean files and got the
advertised output, and searched them for escape hatches (none).

| # | Objection | Action |
| --- | --- | --- |
| G1 (major) | Corollary 10.4: the 3-colouring of And(4) is wrong (= F1). | As F1. |
| G2 | The disclosure in the submission form gives an outdated number of referees and says "the enumeration script". | The disclosure of the submission was rewritten: it names the two AI systems and says what each did. |
| G3 | REVIEW.md says that all rounds were on 25 December; round 3 took place on 26 December. | Corrected in the introduction of this file: five rounds, on 25 and 26 December 2026. |
| G4 | Apache-2.0 §4(d): the upstream `NOTICE` line of `lefttosolve2/open-math-agents` is not reproduced. | `NOTICE` now reproduces it verbatim. |
| G5 | Licence coverage: `data/` is not named, `review/*.py` falls under CC BY, there is no URL, and the README has no licence section. | `LICENSE` names `data/`, puts `review/*.py` under Apache-2.0 and gives the CC BY 4.0 URL; the README has a "Licence" section. |
| G6 | The lineage of the CH construction omits that [HHKK1] attributes it to the nested-interval method of [BH87] and [CGW]. G also asked whether the construction of [CGW] already has a rule like (ii′). | "Prior work" (bullet on the Erdős–Hajnal graph) and Remark (1) after Theorem 10.1 now say this, and say that we could not consult [BH87]. For the second question we read the constructions of [CGW] (after round 5): the recursion for λ² ↛ (λκ, 4)² in its §2 has, as far as we can see, no rule like (b) or (d); a rule of almost disjointness like (ii′) occurs in its §3, where sets B_α ⊆ α are chosen pairwise almost disjoint so as to meet the sets of a guessing sequence. Both places of the note now say so. |
| G7 | The novelty claims are conditional on [BH87] and [Ba89], which were not read. | Said at the beginning and at the end of "Prior work": we cannot exclude overlap with items 3, 6, 7 or 8 of "What is new". |
| G8 | [LLLT, Theorem 8] (M(G) is a cover graph iff G is bipartite) gives with Corollary 10.2 an infinite family. | Remark "an infinite family" after Corollary 10.4: H = M(C_{2k+1}), k ≥ 2, with the theorem quoted and not verified, checked by computer for k = 2, 3. Also in "Prior work: Cover graphs". |
| G9 | "Prior work" omits `miraleung/formal-conjectures-proofs` and the Left to Solve reductions of the finite case. | Both are now in "Recent work". |
| G10 | After Fact 9.4: the wrong reference to Fact 10.3 (= F2). | As F2. |
| G11 (cosmetic) | Timings in the README ("some minutes") and in `lean/README.md` ("about half a minute"). | Now "under a minute to a few minutes" and "between half a minute and a few minutes". |
| G12 (cosmetic) | The header lines of two data files do not match the commands' output. | `data/README.md` says that `schedules_n01-10.txt` has three header lines and that `no_transversal_n07-09.txt` was reformatted. |
| G13 (cosmetic) | README: "redo the search (Fact 9.4)" only redoes Fact 9.4(a). | Now "redo the search of Fact 9.4(a)"; the README refers to `data/README.md` for the rest. |
| G14 (cosmetic) | `schedules.py selftest` is not documented. | It is listed among the README commands. |
| G15 (cosmetic) | `count --simple` prints "no schedule:" for graphs without a simple schedule. | It now prints "no simple schedule:". |
| G16 (cosmetic) | "theirs" is ambiguous in the submission text. | The sentence of the submission was reworded; it now names Erdős and Hajnal. |
| G17 (cosmetic) | "one inserted line": the generator inserts two lines. | `NOTICE`, `lean/README.md` and `make_statement_check.sh` now say: a blank line and a `set_option` line. |
| G18 (cosmetic) | Model names differ between the README and the submission form. | The README now names Claude Fable 5.2 (author), Claude Opus (referees A–G, I, K) and GPT-6.3-astra (referees H, J). |
| G19 (cosmetic) | The README file table describes the reports inaccurately. | The table now lists the reports by round. |
| G20 (cosmetic) | [LLLT] is cited as an arXiv preprint only; cite a journal version if there is one. | The arXiv record says "accepted by Ars Combinatoria" and gives no journal reference. The entry in the list of references now says this, and that we read the arXiv version. |
| G21 (cosmetic) | `scripts/__pycache__/` is present. | It is no longer in the directory. |

## Round 4: schedules with sinks and Theorem 11.1 (referees H and I)

Referee H is GPT-6.3-astra (OpenAI, run in Codex); referee I is a run of Claude Opus (26 December
2026). Both received the note as it stood before the round-3 corrections, plus an addendum: the
subsection "Schedules with sinks" (Lemmas 9.5 and 9.6, the definition, Theorem 9.7 with the remark
after it, Proposition 9.8, Fact 9.9), and new versions of Theorem 11.1(c) and of Corollary H for
graphs with at most 12 vertices. Neither saw Fact 9.10, the subsection on couplings, the admissible
orders of §10, Theorem 11.1 in its present form (13 vertices, 40 minimal graphs) or Theorem 11.2.
These were added later.

### Referee H

Verdict: "No mathematical error or proof gap found in the new results." H verified Lemmas 9.5 and
9.6, the definition, Theorem 9.7 (every invariant at every kind of step, and the role of each
clause of (S3)), the remark, Proposition 9.8, Fact 9.9, the new Theorem 11.1(c) and the new
Corollary H. H also checked that the graph of Theorem 10.1 is no counterexample. As a stress test
it sketched a tight rich system under CH in which no point is good for two slices A₀, A₁ at once.
This confirms the limitation stated in the remark and does not refute Lemma 9.6. H's programs are
its own (Python standard library and nauty):

- a check of both printed sequences;
- an exhaustive enumeration of all legal words and graphs with at most 5 vertices, which found no
  orientation violations;
- a search for schedules with sinks. It reproduced the counts for every graph with at most
  7 vertices and every triangle-free graph with 8–10 vertices, found none for the two 11-vertex
  graphs, and found sequences for exactly 2 of the 37 twelve-vertex graphs; for those two its
  ordinary-only search found none;
- an orientation search over a different search space, which reproduced Fact 10.3 and the
  classification of the 37 graphs;
- an independent proof of positive coverage for all triangle-free graphs with 12 vertices. It
  used ordinary schedules for 475 graphs (maximal graphs and one-edge deletions from the 37) and
  closure under subgraphs.

| # | Objection | Action |
| --- | --- | --- |
| H1 | Fact 9.9: `sinks.py examples` does not check the printed sequence for H₁; it checks a different word in another labelling. | `sinks.py examples` now checks the two printed sequences, with H₁ built as the circulant graph, and also checks the sequences in the labelling of `data/`, with the relabelling map; Fact 9.9 says so. |
| H2 (error, outside the new material) | Corollary 10.4: the 3-colouring of And(4) is wrong. | Already corrected after round 3 (F1); the text given to H predated that correction. |
| H3 | The proofs of the new Theorem 11.1(c) and Corollary H omit the citation of Proposition 6.1 and would drop the `classify` computation; say what rests on positive and what on negative computations. | The proof of Theorem 11.1 cites Proposition 6.1(a) and (b) and keeps the `classify` paragraph with the 24 + 11 breakdown and `data/no_schedule_12.txt`. A paragraph after it, "What the computations are, and how they were checked", separates certified positive statements from exhaustive searches over orientations. |
| H4 | Integration: passages calling the two graphs undecided, the answered Question 11.3(2), the question of inclusions and the `good` legend in the data file would become obsolete; statements about ordinary schedules should keep the 37 exceptions. | Rewritten: Fact 9.4 and Theorem F keep the 37 exceptions for schedules; Theorem 11.1 and Corollary H are now stated up to 13 and 14 vertices; Questions 11.4 no longer ask about the two graphs; the legend of `data/no_schedule_12.txt` says that the two `good` graphs have schedules with sinks. |
| H5 (cosmetic) | "Two further conditions" leaves the immediate pick implicit; "long before" is vague; say that the invariants are checked at the boundaries of steps. | The opening of "Schedules with sinks" now names all the conditions. The remark after Theorem 9.7 no longer says "long before". The proofs of Theorems 9.2 and 9.7 say that the invariants hold after each step and that the creation and pick of a sink are one step. |

### Referee I

Verdict: "no mathematical error and no gap that needs a new argument". I re-did the whole proof of
Theorem 9.2 with sinks present, checked the role of each clause of (S3), and tried to refute
Theorem 9.7 under CH. I's programs are its own and import nothing from the repository:

- a literal checker of (S1)/(S2)/(S3), validated by brute force on 3–5 vertices, and a search;
- a check of both sequences of Fact 9.9, including the list of creations given there;
- an exhaustive search for schedules with sinks on all graphs with at most 7 vertices (none with
  a triangle) and on all triangle-free graphs with 8–12 vertices: 105 069 of 105 071 with 11
  vertices, 1 262 145 of 1 262 180 with 12. The 35 without one are the 37 exceptions minus H₁
  and H₂;
- an orientation search, validated by brute force on all triangle-free graphs with at most
  7 vertices, which reproduced Fact 10.3 and the classification of the 37 graphs;
- a nauty check that the 28 triangle-free one-vertex extensions of the Grötzsch graph and And(4)
  are among the 35;
- a comparison with the authors' `sinks.py search`, graph by graph where possible;
- relaxed searches, which showed that the clause "w_u has no open upper neighbour" cannot be
  dropped: without it the Grötzsch graph and And(4) get sequences.

| # | Objection | Action |
| --- | --- | --- |
| I1 | Fact 9.9: for H₁, `sinks.py examples` checks a different sequence in another labelling (= H1). | As H1. |
| I2 | Remark after Theorem 9.7: "w_u ≠ w_{u′} is needed" describes what the proof needs; "cannot be dropped" holds only if ZFC is consistent; the clause "w_u has no open upper neighbour" cannot be dropped either. | The remark now says that distinctness "is used in the first step", that this would show "a limit of this proof, not that the condition is necessary". It says that the other two conditions cannot be dropped "if ZFC is consistent", with the triangle and with I's sequence for the Grötzsch graph. |
| I3 (cosmetic) | During the sink step (I2) fails for a moment, so (B) is used instance by instance. | The proof of Theorem 9.2 says that (A) and (B) are statements about individual instances; the proof of Theorem 9.7 treats the creation and pick of a sink as one step. |
| I4 | Corollary H and the end of "Schedules with sinks" rest on exhaustive negative searches over orientations; say so as in Fact 9.4. | Said at the end of "Schedules with sinks" ("rests on the exhaustive searches over orientations"), in the paragraph after the proof of Theorem 11.1, and in Corollary H ("(ii) ⇔ (iii) … rests on … computer searches"). |
| I5 | Passages made obsolete by the addendum are not listed: the paragraph after Fact 9.4, old Theorem 11.1(c) and its proof, the remark after Theorem 11.1, Questions 11.3(2) and (3), §0 and §6.5. | All rewritten (see H4); §6.5 now says that for graphs with at most 13 vertices the graphs with a schedule with sinks are all those provably ω-forced. |
| I6 (cosmetic) | Corollary H(iii): point to the list of the 35 graphs; 28 of them are one-vertex extensions of the Grötzsch graph and And(4). | Corollary H and Theorem 11.1 point to the data files. Remark (1) after Theorem 11.1: 28 of the 35 contain the Grötzsch graph or And(4), and the other 7 contain one of three minimal graphs. |
| I7 (cosmetic) | File names in the addendum (`data/…`, `scripts/…`) differ from those in the material supplied (`graphs/…`, `code/…`). | No action needed: the repository uses the names of the text. |
| I8 (cosmetic) | State the two consequences of (S3) used implicitly: N(y) is independent, and w_u has no neighbour in N(y) other than u. | Stated, with proof, after the definition of schedules with sinks. |

## Round 5: couplings, admissible orders and the census of 14 vertices (referees J and K)

Referee J is GPT-6.3-astra (OpenAI, run in Codex); referee K is a run of Claude Opus. Both ran on
26 December 2026 and received the complete note, the scripts and the data as they were before the
corrections listed here (the version of `PROOF.md` with 2 402 lines, to which their line numbers
refer), and no verdict. J was asked to break the proof of Theorem 9.14 and everything that
depends on it; K was asked to break the programs and the data. K's report arrived after the
corrections for J's report had been made and examined by referee L, so some of K's objections
had already been dealt with; the table for K says which.

### Referee J

Verdict: "I found no gap in Theorem 9.14 under the intended distinct-vertex convention";
0 fatal, 0 major, 10 minor, 2 typos. J went through Lemmas 9.12 and 9.13, every step of the proof
of Theorem 9.14 (the creation with Steps 1, 1′ and 2, the pick with its three changes and Claims
1 and 2, the sink step, and which instances of the invariants can change at each of them),
Propositions 9.11, 9.15 and 10.6, Lemma 10.5 and the ten-vertex example, and the logic of
Theorem 11.2, Corollary 11.3 and §0. J's programs are its own; they are in
[`referee_J/`](referee_J/), and `reproduce.sh` there lists the commands. After the programs had
been copied into this repository we ran `reproduce.sh` again from a copy of the repository (about
eleven minutes); the logs it wrote are identical to those of J's own run.

- `sat.cpp` encodes the definition of a schedule with sinks and couplings as a satisfiability
  problem (solver: CaDiCaL). It was written before J read `scripts/couplings.py` and
  `scripts/couplec.c`. Results: unsatisfiable for the triangle and for all 2 + 35 + 1 815 + 153
  listed graphs without a Hasse orientation without triple diamond; on the 769 graphs of
  `data/couplings_14.txt`, satisfiable for 758 and unsatisfiable for 11, which are exactly the
  eleven graphs of `data/open_14.txt`; with couplings forbidden, unsatisfiable for all 769;
  without condition (C), satisfiable for And(4). On all 13 598 graphs with at most 8 vertices the
  two decision procedures (J's and `scripts/couplec.c`) agree.
- `literal.py` is a literal checker of the definition. All 758 stored sequences pass (988
  couplings and 269 sinks in all), and so do the 10 612 sequences obtained from them by deleting
  one vertex (Lemma 9.13). `compare.py` compared it with `scripts/couplings.py` on 268 038
  sequences, most of them mutations of stored ones and random words: no disagreement.
  `interactions.py`, `supplement.py` and `stress.py` test hand-built sequences in which couplings
  share a partner, a pair or a trigger, and sequences that violate one clause each.
- `cycles.cpp` decides the existence of a Hasse orientation without triple diamond by another
  criterion (in a Hasse orientation every chordless cycle has at least two edges in each
  direction). Results: none of the 121 254 graphs of `data/no_orientation_14.g6.gz` has such an
  orientation (58 840 of them are cover graphs), and neither has any of the 1 853 listed graphs
  with at most 13 vertices; the minimal ones are 1, 2, 3, 34 and 153 graphs with 3, 11, 12, 13
  and 14 vertices, the same graphs as in the data files; for the 153 graphs each of the 4 170
  graphs obtained by deleting one edge has such an orientation, and the 4 137 edges named in
  `data/critical_14.txt` are confirmed. `scripts/critical.py`, run by J, reproduced the 4 290
  graphs.
- `orders.py`: the 769 graphs have 2 566 Hasse orientations without triple diamond in all,
  between 2 and 24 each; 2 531 of them contain a vertex with three out-neighbours any two of
  which have a common descendant, and for 753 graphs all of them do; every one of the 2 566 is
  induced by an admissible order. The ten-vertex orientation of §10 has 1 296 linear extensions,
  none admissible. Of the 173 190 triangle-free graphs obtained from the 769 by adding a vertex
  joined to at least two vertices, 128 015 have such an orientation, and all of these have an
  admissible order.
- The census: `geng` generates 263 036 202 graphs; J repeated part 43 of the 512 parts of the
  search for schedules with sinks (475 137 graphs: 475 004 sequences, all valid, and 133 graphs
  without one, namely 131 of the 121 254 and 2 of the 769).
- `k4.c` reproduced the last two columns of the table after Corollary 11.3.
- J read `scripts/couplec.c`, `scripts/couplings.py`, `scripts/admissible.py`,
  `scripts/admissible.c`, `scripts/orientations.py` and `scripts/critical.py` and found no unsound
  pruning and no error apart from J9 and J12.

| # | Objection | Action |
| --- | --- | --- |
| J1 | The underlying graph of the directed theta is Θ(2, 2), which is not in 𝒯 (Proposition 6.3(b)); the note said that it was a graph of 𝒯. | Corrected: "the graph Θ(2, 2) of Proposition 6.3; it has a schedule (Proposition 9.3(c))". |
| J2 | "The smallest configuration of this kind" is true only among Hasse orientations (with a shortcut there is one on five vertices); "graphs in which every Hasse orientation without triple diamond contains …" must require that such orientations exist; "the smallest ones have 14 vertices" uses Theorem 11.1 and Proposition 9.11 as well as Fact 9.16. | The paragraph before the definition of couplings was rewritten with these three points, and with the argument for six vertices. |
| J3 | Definition of a live triple in the proof of Theorem 9.14: w and y must be different. | "two different open upper neighbours". |
| J4 | Proposition 9.15(b) must say "five distinct vertices", as (L2) does; for a = b the literal statement is false. | Added. |
| J5 | Proposition 10.6(a)(iii) needs a ≠ b; for a = b the literal statement fails in the graph Γ itself. | "where a ≠ b" added; part (b) applies (iii) to distinct points only. |
| J6 | The ban on thinning S(x) and S(u) must allow the removal of countably many points; and in change 3 of the pick the families of the vertices that are still bound must be intersected with the new sets, as (A) prescribes. | Both are now said: in the introduction to couplings, and in a parenthesis after the three changes. |
| J7 (typo) | Remark after Theorem 9.14: in a coupling (u, w, x) the bound vertex x is the third vertex, not the second. | Corrected. |
| J8 | "No theorem of this note depends on these two negative statements" needs qualification: "758 further ones" in Theorem F uses them. | Reworded: the partition relations and the classification of Theorem 11.2 do not depend on them; they enter only into the words "758 further ones" and into the remarks that compare the methods. The passage now also reports J's confirmation of both statements. |
| J9 | Proof of Theorem 11.2(c): `admissible.c -a` does not print the numbers of edges, and it must be given the graph6 codes only. §0 cited Theorem G for the admissible orders of the eleven graphs. | The proof now refers to `data/open_14.txt` for the numbers and to `data/README.md` for the command, which already passed the first column only. §0 cites Fact 10.7. |
| J10 | Corollary 11.3(a): "we may assume A ≠ ∅" is impossible for the graph without vertices. | The proof now enlarges A only when G has 11 vertices. |
| J11 | Question 11.4(2): which "three properties" coincide, and under which hypothesis? Being ω-forced is not absolute. | The question now names four properties (α)–(δ), with "is a theorem of ZFC" in place of "ω-forced", "if ZFC is consistent" where it is needed, and (α) stated for the blocks. |
| J12 (typo) | `scripts/couplings.py`: the comment of a helper says "open just before time t", but its test is strict at the pick. | The helper now tests t ≤ pick, as the comment says. It is called at creations only, so no result changes (self-test and data checked again). The description of (S2⁺) at the head of the file now lists (a)–(e) as the note does. |

Three further changes follow from J's computations. The explanations of Fact 9.16, the proof of
Theorem 11.2(b) and Fact 10.7 now mention the confirmations. The paragraph after the proof of
Theorem 11.1 and Fact 9.10 said that the orientation searches for the graphs with at most 13
vertices had been run with three programs, the third being that of a referee, and cited
`REPORT_I.md`; but referee I had run its program on graphs with at most 12 vertices only (we found
this when auditing the earlier rounds). Both passages now cite `REPORT_J.md`: J's `cycles.cpp` was
run on all these graphs (for Fact 9.10 see L3 below). Finally Question 11.4(3) asked whether the graphs with a schedule with
sinks are closed under the deletion of edges, which is Proposition 9.8(a); the question now asks
this only for schedules with sinks and couplings.

J states the limits of its review: it did not repeat the other 511 parts of the census of 14
vertices, nor the positive searches up to 13 vertices; it trusted the SAT solver and nauty; and
it did not check the external attributions, nor the proofs of Theorems A and B beyond what
Corollary 11.3 uses.

### Referee K

Verdict: "I found no counterexample and no wrong count. Every computational claim I could re-run
came out exactly as stated"; 0 fatal, 1 major, 6 minor, 1 typo. K had no objection to Lemma
9.12, Lemma 9.13 or Lemma 10.5, whose proofs it checked line by line. K's programs are its own;
they are in [`referee_K/`](referee_K/), and `reproduce.sh` there lists the commands with the
outputs that K obtained, under the numbers V1–V13 of the report.

- `kcheck.py` is a checker for schedules with sinks and couplings that K wrote from the
  definition before reading `scripts/couplings.py`. It accepts the 758 stored sequences. The two
  checkers were compared on 106 120 mutations of these sequences and on 148 700 random
  sequences: no disagreement. `lemma_test.py` looked for a valid sequence that violates Lemma
  9.12, Lemma 9.13 or Proposition 9.15(b): among all sequences respecting (S1) for the
  triangle-free graphs with 3, 4 and 5 vertices and for the connected ones with 6 and (up to a
  cap, reached for 6 of the 59 graphs) with 7 vertices, about 78 million sequences of which
  24.5 million are valid; and among 801 000 random sequences for the connected ones with 8
  vertices. It found none.
- `ksearch.c` is an exhaustive search for schedules with sinks and couplings that K wrote
  without reading `scripts/couplec.c`. On the 769 graphs it finds a sequence for 758 and none for
  11, the eleven graphs of `data/open_14.txt`; `scripts/couplec.c`, run by K, reproduces
  `data/couplings_14.txt` byte for byte. After a random renumbering of the vertices `couplec`
  again finds a sequence for each of the 758 graphs and none for the eleven (three renumberings
  each). As Proposition 9.15(b) requires, `ksearch` finds nothing for graphs without a Hasse
  orientation without triple diamond: the triangle, the 2 + 35 graphs with 11 and 12 vertices,
  the 40 minimal graphs with at most 13 vertices, 33 of the 153 minimal graphs with 14 vertices
  and 260 of the 1 815 graphs with 13 vertices.
- No schedule with sinks for the 769 graphs: `couplec -s` finds none; for 753 of the graphs K's
  `korient.c` confirms that every Hasse orientation without triple diamond contains the
  configuration of Proposition 9.11, and for the other 16 K's own search finds none. On 2 545
  graphs with at most 13 vertices `scripts/sinkc.c`, `couplec -s` and `ksearch -s` agree.
- `korient.c` enumerates the Hasse orientations without triple diamond; it agrees with a brute
  force over all orientations on 209 small graphs. None of the 121 254 graphs of
  `data/no_orientation_14.g6.gz` has such an orientation, and 62 414 of them are not cover
  graphs; the graphs none of whose vertex-deleted subgraphs is without such an orientation are
  exactly the 4 290 of `data/critical_14.txt` (computed without `labelg` and without the list of
  1 815 graphs, unlike `scripts/critical.py`); exactly 153 of them are minimal, the graphs of
  `data/minimal_obstructions_14.txt`, and for each of the other 4 137 the deletion of the edge
  named in the file leaves a graph without such an orientation. The columns of
  `data/minimal_obstructions_14.txt` and of `data/open_14.txt` are right, and what Remark (2)
  after Theorem 11.2 says about the eleven graphs is confirmed (ten of them are maximal, and the
  eleventh is one of these with an edge deleted).
- Admissible orders: the creation orders of the 758 sequences are admissible; K's own test of
  (L1) and (L2) agrees with `scripts/admissible.py` on 167 550 random orders, and
  `scripts/admissible.c` agrees with a brute force over all n! orders on 1 662 graphs. K gives a
  short proof that the search of `admissible.c` over sets of vertices is a correct decision
  procedure for a fixed orientation. The ten-vertex orientation of §10 has 1 296 linear
  extensions, none admissible. Fact 10.7 for 15 vertices was reproduced: 173 190 graphs, 128 015
  with a Hasse orientation without triple diamond, an admissible order for each. Lemma 10.5 was
  tested on 20 000 random one-sums (with a control that does fail).
- K read `scripts/couplec.c` and `scripts/couplings.py` against the definition and found no
  pruning beyond what the definition allows and no deviation.

| # | Objection | Action |
| --- | --- | --- |
| K1 (major) | `scripts/sinkplain.c`, which Fact 9.16(c) and the README cite as one of three programs that find no schedule with sinks for the 769 graphs, is not in the repository. | The file was missing from the copy that K read; it is in `scripts/`. Compiled from there, it finds no schedule with sinks for any of the 769 graphs (about five minutes; the command is in `data/README.md`). |
| K2 | Proposition 9.15(b) does not say that the five vertices are distinct; for a = b the directed theta is a counterexample to the literal statement. | This is J4, corrected after J's report: "five distinct vertices". |
| K3 | Proof of Theorem 11.2(c): `scripts/admissible.c -a` does not print the number of edges. | This is J9, corrected after J's report: the proof refers to `data/open_14.txt` for the numbers. `data/README.md` now says where each column of that file comes from. |
| K4 | Fact 9.16(a) and its uses in Theorem 11.2(a), Fact 10.7 and Corollary 11.3(b): "does not depend on a search being exhaustive" hides what does have to be trusted. The sequences are not stored and the number of graphs was not compared with an independent source; so the statement rests on `geng` having produced all graphs, on the run having given a checked sequence for every graph outside the 122 023, and on `orientc.c` for the graphs it calls bad. | Said plainly, in the explanation of Fact 9.16, in a paragraph after the proof of Theorem 11.2 (now called "What parts (a) and (b) rest on", see M1), and in the README. The number of graphs, 263 036 202, is the term for 14 vertices of the sequence A345246 of the OEIS, which we had not looked up before (the numbers of triangle-free graphs with 11, 12 and 13 vertices are in A006785). The new file `data/census_14_parts.txt` gives, for each of the 512 parts, the numbers that our run produced, and `data/README.md` shows how to repeat a part; we repeated part 43 from the repository as published, with the same numbers. For the graphs that `orientc.c` calls bad there are now the confirmations by J and by K. |
| K5 | "That the 11 graphs have no schedule with sinks and couplings rests on `scripts/couplec.c` alone" is out of date: `ksearch.c` gives the same answer. The two are independent implementations of the same kind of search, not independent methods. | The explanation of Fact 9.16 now mentions the second search and says that it is of the same kind, and the README lists it; J's encoding as a satisfiability problem is the confirmation by another method. |
| K6 | The README and `data/README.md` do not cover the new material: commands with expected outputs and running times for the checks of the stored sequences and orders and for the searches on the 769 graphs; the generation of the graphs with 15 vertices of Fact 10.7; how `data/open_14.txt` and `data/minimal_obstructions_14.txt` were made; and that `couplec` writes its words in base 16. | Most of these commands had been added after J's report. Added now: `scripts/extend.py` and the commands for Fact 10.7, with their outputs (173 190 graphs; 128 015 with an admissible order, 45 175 without a Hasse orientation without triple diamond); how the two files were made; the note on base 16; and running times that we measured again. Two of the old ones were wrong: `couplec` needs six or seven minutes for the 769 graphs, not "some hours" (and up to 3.4 GB of memory, not 1 GB), and the census of 14 vertices took about three hours on eight cores, not "about an hour" (the logs of the run show this; a part takes two or three minutes). The note, the README and `data/README.md` now give the corrected times. |
| K7 | The self-test of `scripts/couplings.py` has no case for (C) at the pick of the partner, for the end of a coupling just after that pick, or for (S2⁺)(e); in particular it does not contain the And(4) sequence of the remark after Theorem 9.14. | Added: the directed theta with b picked before w₁ (rejected because of (C) and of nothing else, and accepted when (C) is switched off; in the valid sequence b is picked immediately after w₁); the And(4) sequence (rejected at the pick of the vertex 10, whose neighbour 5 is bound; accepted without (C), with one coupling and one sink); and two sequences on six vertices that are rejected only by the first and only by the second half of (e), the first being the one K proposed. For this the checker got an option that switches (C) off. The remark in the note now says that the self-test checks the sequence. |
| K8 (typo) | Four points on which the definition of a schedule with sinks and couplings is silent: whether a coupling starts at a creation at which (S2⁺) fails; whether (C) applies to the pick of a sink; whether the two couplings in (e) may be the same; and to which moment "bound" refers at a pick. None changes which sequences are valid. | A paragraph "Four remarks on how this definition is to be read" after the definition settles the four points in the way in which `scripts/couplings.py` and K's checker read it. |

K's programs were run by K while it wrote the report; for publication K gathered them in one
folder with `reproduce.sh` (some short checks that K had typed as fragments are now modes of
`kmisc.py`). For this repository the comments of `reproduce.sh` and the descriptions at the head
of the programs were translated into English; no command and no code was changed (the C files
compile to the same assembly as before, and the Python files have the same syntax tree apart from
the documentation strings). The other comments in the programs, and some of their messages, are
in Spanish, the working language of the project. From a copy of the repository we ran again the
preparation and the sections V1, V2, V4, V5, V9, V10, V12 and V13 of that script, and V11 without
the brute force over all orders: every output is the one stated in the script. `couplec`,
`couplec -s`, `sinkplain` and `orientations.py linked` on the 769 graphs, and the commands for
the graphs with 15 vertices, we ran again with our own programs, as `data/README.md` describes
them, with the stated results. The sections V3, V6, V7 and V8, which take longer, we did not run
again.

K states what it did not do or finish: the generation of the 263 036 202 graphs and the run
behind Fact 9.16(a) (see K4); `ksearch` on the remaining 120 of the 153 minimal graphs with 14
vertices and on the remaining 1 555 of the 1 815 graphs with 13 vertices; `ksearch -s` on more
than 303 of the 769 graphs (the rest is covered by Proposition 9.11 and `couplec -s`); `ksearch`
on the renumbered copies of the eleven graphs; a comparison of `ksearch` with `couplec` on all
small graphs; and Theorem 9.14 itself, which it left to referee J.

### Confirmation pass after J's report (referee L)

Referee L is a run of Claude Opus (26 December 2026). It received J's report, the note before and
after the corrections listed above (the versions of `PROOF.md` with 2 402 and with 2 441 lines;
its line numbers refer to the second one), the corrected README, `LICENSE` and
`scripts/couplings.py`, the programs and logs of J, and a draft of this file; and no verdict. It
was asked whether each of J1–J12 is resolved and whether the corrections introduced new errors.

Verdict: J1–J10 and J12 resolved, J11 partly (L1); 0 fatal, 0 major, 5 minor, 4 typos. L checked
the mathematics of every new sentence; searched the note for uses of the two negative statements
of J8 and found none in a theorem, corollary or numbered proposition; checked the
cross-references; compared what the note and this file say about J's computations with J's
report and logs; re-ran `literal.py` and the checks of `scripts/couplings.py`; and compared the
statements about [CGW] with the source of that paper, and the statement about [LLLT] with the
arXiv record.

| # | Objection | Action |
| --- | --- | --- |
| L1 | Question 11.4(2): the two statements of equivalence (at most 13 vertices; 14 vertices) include (β) ⟹ (δ), which needs the consistency of ZFC; and (α) ⟹ (β) also uses Proposition 6.1(a). | "Assume that ZFC is consistent" now precedes the two statements, and Proposition 6.1(a) is cited. |
| L2 | The sentences about [CGW]: that paper has a second construction for λ² ↛ (λκ, 4)², in its §4, which the note did not mention; in [CGW, §3] the sets B_α meet only those guessing sets that are not covered by fewer than κ of the earlier sets; and [CGW] say that this proof combines a method of Takahashi with an argument of Todorčević. | We read the construction of §4. "Prior work" now describes both constructions: in both a new point is chosen so as not to be adjacent to certain points chosen before, and neither has, as far as we can see, a rule like (b) or (d). The remark after Theorem 10.1 now states the condition and the attribution as [CGW] do. |
| L3 | Fact 9.10: the referee's program confirmed that none of the 1 815 graphs has a Hasse orientation without triple diamond, but it was not used for the division into 1 105 and 710 graphs. | Said so; the division rests on the two programs of `scripts/`. |
| L4 | This file, summary of round 5: J's satisfiability program was not run on all "bad graphs", but on the triangle, on the 1 852 triangle-free ones with at most 13 vertices and on the 153 minimal ones with 14 vertices. | Corrected. |
| L5 | README, "Who did what": "the programs (except `scripts/sinkc.c`)" contradicts the attribution of the programs of `referee_J/`. | "the programs in `scripts/` (except `scripts/sinkc.c`)". |
| L6 (typo) | README, "Licence": the logs in `referee_J/` are under CC BY according to `LICENSE`, but were not mentioned. | Added. |
| L7 (typo) | This file and "Prior work" listed different statements about MA(ℵ₁) that rest on [Ba89]. | Both now list Proposition 6.1(b), Corollary 10.4, Theorems 11.1 and 11.2 and Corollary H. |
| L8 (typo) | The argument for "at least six vertices", before the definition of couplings, stopped before the contradiction. | Completed: no w_i is a descendant of another one or has u as a descendant, so the fifth vertex would be an out-neighbour of all three, which is a triple diamond. |
| L9 (typo) | The replacements had left ragged lines in the source. | The paragraphs concerned were wrapped again. |

L states what it did not do: it did not re-run the satisfiability solver, `cycles.cpp`, the part
of the census or `orders.py`, and relied on the stored logs for them; it did not read the
construction of [CGW, §4] closely enough to decide whether it has a rule like (b) or (d); and it
did not verify again the parts of the proof of Theorem 9.14 that the corrections left unchanged.

### Final confirmation pass (referee M)

Referee M is a run of Claude Opus (26 December 2026). It received the repository as it was after
the corrections for the reports of K and L (the version of `PROOF.md` with 2 481 lines, to which
its line numbers refer), the earlier versions of the changed files with the differences, the
reports of K and L, and no verdict. It was asked whether each of L1–L9 and K1–K8 is resolved,
whether every changed statement is true, whether the changes introduced new errors, and to run
the new commands. This file was not among the things it examined, so it did not assess L4 and
L7, which concern this file.

Verdict: 0 fatal, 0 major, 5 minor, 7 typos; in M's words, "no error in a theorem, a proof, a
count or a data file". K1–K8 and L1–L9 are resolved, L6 only partly (M6 below). According to §3
of its report, M read all the changes and the passages they refer to. It wrote a second checker
for schedules with sinks and couplings from the definition alone and compared it with
`scripts/couplings.py` on 732 476 random, mutated and generated sequences, without any
disagreement. It ran again the searches and checks on the 769 graphs (`couplec` reproduced
`data/couplings_14.txt` exactly), the computation of Fact 10.7 (and it obtained the same 206 711
extensions with an enumeration of its own), the tests on the 121 254 graphs and on the 153
minimal ones, three of 64 slices of the computation for 13 vertices, and those commands of
referee K that are not marked as long. **It repeated 14 of the 512 parts of the census of 14
vertices**, with 4 311 018 graphs, among them the largest part, and obtained the numbers of
`data/census_14_parts.txt`. And it compared the descriptions of [CGW] with the source of that
paper, and the numbers of graphs with the OEIS.

| # | Objection | Action |
| --- | --- | --- |
| M1 | The paragraph "What part (a) rests on" after the proof of Theorem 11.2 did not say that part (b), the table and the equivalence (ii) ⇔ (iii) of Corollary H for 14 vertices depend on the same assumptions: a graph missing from the census would be missing from the lists. | The paragraph is now called "What parts (a) and (b) rest on" and says so. |
| M2 | `data/README.md`: the search of `orientc -c` on the 121 254 graphs does not take "a few seconds"; M measured 95 seconds. | Now "about a minute and a half". We measured 1 min 50 s, with other programs running. |
| M3 | `data/README.md`: "a part takes two or three minutes" is at best an average; M measured from less than a second to eight minutes (part 511). | Now "between less than a second and about eight minutes, depending on the number of its graphs". |
| M4 | `scripts/sinkc_notes.md` said that nothing in the note depends on the answers `NONE` of `sinkc`. Since Fact 9.16(c) this is not true for the 769 graphs. | The notes now say that no partition relation and no part of the classification depends on these answers; that for at most 13 vertices the note uses the orientation search instead; and that for the 769 graphs the answer is used, and was confirmed by `sinkplain.c`, by `couplec.c -s` and by a referee's program. |
| M5 | `data/README.md`: the test of `couplec` on the 1 852 graphs had no command and no running time, and `no_schedule_12.txt` contains two further graphs, marked `good`, for which `couplec` does find a sequence. | The command, which leaves out these two graphs, and the time are now given. We ran it again: `NONE` for each of the 1 852 graphs, in about 50 minutes of processor time. |
| M6 (typo) | README, "Licence", and `LICENSE` still disagreed about `lean/README.md` and `scripts/sinkc_notes.md`. | The README now lists these two files with the text, as `LICENSE` does. |
| M7 (typo) | The explanation of Fact 9.10 said that the sequences for 13 vertices are regenerated and checked "in a few minutes"; `data/README.md` said about a quarter of an hour. | The note now says "about a quarter of an hour", and `data/README.md` "between eight minutes and a quarter of an hour": the first is what we measured, the second is M's estimate. |
| M8 (typo) | The Disclosure and the README described the 13-vertex run of the second AI system differently. | The Disclosure now has the wording of the README: the first run of the search on the two-connected graphs with 13 vertices. |
| M9 (typo) | Corollary H: the equivalence (ii) ⇔ (iii) does not rest on Theorem F, only on computer searches. | Corrected. |
| M10 (typo) | `LC_ALL=C` was missing in the docstring of `scripts/extend.py`, and in the command of `data/README.md` whose output is compared with the sorted list of the 121 254 graphs. | Added in both places. |
| M11 (typo) | README and `data/README.md` cited the agreement with A345246 without saying that this sequence was contributed by the author of `geng`. | Said in both. |
| M12 (typo) | Ragged lines remained in the source of `PROOF.md`. | Eight paragraphs were wrapped again; a comparison of the words of the file before and after shows no other change. |

Following a suggestion of M, the note, the README and `data/README.md` now say that two referees
repeated 15 of the 512 parts between them.

M states what it did not run or check: the whole census of 14 vertices and the whole computation
for 13 vertices; `couplec -s` and `ksearch` on the 769 graphs and the programs of referee J, for
which it relied on the reports; `couplec` on all of the 1 852 graphs; the Lean files; the proofs
that had not changed (it read those of §§9–11 without verifying them line by line, and did not
read §§3–8); the attributions to [EH71], [HHKK1], [BH87] and [Ba89]; and this file.

After the copy that M examined we made the following changes, apart from the corrections in the
table above. In `data/README.md` the command that selects the eleven open graphs became
`grep ' NONE$'`, because the pattern `NONE` also matched a comment line, and two running times
for 13 vertices were replaced by measured ones. The comments of the programs of referee K were
translated into English (see the section on referee K). And the passage of "Prior work" on the
notes of Yi Yu was rewritten; this is the subject of the next section. The corrections for
M1–M12 were not examined by a referee.

### Check of the passage on the notes of Yi Yu (referee N)

Referee N is a run of Claude Opus (26 December 2026). While the final confirmation pass was
running, we rewrote the sentences of "Prior work" on [Yu2]: they now say that [Yu2] gives the
relation for every finite subgraph of its target T⁺, and that T⁺ is 3-colourable. N received the
note and the README with this change, the TeX sources of [Yu1]–[Yu3], and no verdict. It was
asked to compare every sentence of the note about these three notes with the sources, to check
the mathematical claims made in those sentences, and to say whether the note understates what
Yi Yu proved or overstates what is new.

Verdict: 0 fatal, 0 major, 4 minor, 6 typos. In N's words, "no false mathematical statement about
the finite graphs, and nothing that affects what the note claims as new". N checked the
3-colouring of T⁺ on every kind of edge; the statements of inclusion and non-inclusion between
the targets; that none of the three notes proves the relation in ZFC for a finite graph that is
not 3-colourable, for K₂,₂,₂, or for a graph K_{s,t,ℵ₁} with s, t ≥ 2; and, as a separate small
task, the command of `data/README.md` that selects the eleven open graphs. It also followed the
proofs of the three notes and reports no gap. Its script [`check_yu.py`](check_yu.py) repeats
some of the checks on finite truncations of the infinite graphs (`python3 review/check_yu.py
data`, less than a second); we ran it again in this repository.

| # | Objection | Action |
| --- | --- | --- |
| N1 | The target of [Yu1] contains K_{1,t,ℵ₁} for every t, so the whole case s = 1 of Theorem A is in [Yu1], not only "its finite form"; the sentence "the two infinite statements are incomparable" hid this. | Corrected in the paragraph after Theorem A, in the bullet on [Yu1] and in the README. The parenthesis now says that for s, t ≥ 2 neither infinite statement follows from the other by inclusion of the targets. |
| N2 | [Yu3] was described only as concerning "infinite targets". Its negative answer to the infinite question was not described, nor its positive theorem, whose target contains that of [Yu1] and whose finite subgraphs are 3-colourable (so they are covered by Theorem A, and they are prior to the note). | "Prior work" now describes both results of [Yu3] and says that for finite graphs [Yu3] too is contained in Theorem A; likewise the README. We compared the new description with the source. |
| N3 | The paraphrase of the definition of T⁺ omitted that there are ℵ₁ gadgets for every m, and that they meet each other and the rest of the graph only in the vertex x. | Added. |
| N4 | Step 2 of the proof in [Yu1] proves directly the statement that the note quotes from [EH71, (4.3)] (the case s = 1 of Proposition 4.2), and this was not credited. "By a different route" was inaccurate: the plan is the same, with both ingredients proved instead of quoted. | "Prior work" now says "along the same lines but with direct proofs of the two ingredients"; the bullet on [Yu1] describes Step 2; the remark after Proposition 4.2 cites it. |
| N5 (typo) | The list at the end of "Prior work" still said "the seven-vertex graph of [Yu2]". | Now "the finite subgraphs of the targets of [Yu2] and of the positive theorem of [Yu3]". |
| N6 (typo) | Lemma 2.2 has no "bipartite case"; what is meant is its last sentence. | Corrected in the three places, the title of the remark after Lemma 2.3 included. |
| N7 (typo) | The description of [Yu1] omitted the hypothesis that there is no red set of order type ω₁·ω. | Added. |
| N8 (typo) | "Neither … states the relation for K₂,₂,₂ or for 3-colourable graphs" is true only of theorems of ZFC: under MA(ℵ₁) the relation holds for every finite graph. | Now "states the relation in ZFC for K₂,₂,₂ or for all finite 3-colourable graphs", with a reminder of the statement under MA(ℵ₁). |
| N9 (typo) | The bibliography gave the headings of the Zenodo records and not the titles of the papers. | The entries now give the titles of the papers and quote the headings of the records. |
| N10 (typo) | Remark 2 of §0, "[Yu1]–[Yu3] contain further infinite targets", was vague. | It now says that K_{1,t,ℵ₁} is contained in the target of [Yu1], and that each of the three notes proves the relation for an infinite target that is not contained in any K_{s,t,ℵ₁}. |

N states what it did not check: the Zenodo records themselves, because it did not use the
network (the three sources that it received are identical to the files of the records, which
we downloaded again on 26 December 2026, and the dates and headings in the bibliography are
those of the records); the papers of Erdős–Hajnal, Baumgartner–Hajnal, Howe et al. and Li; the
note beyond §§1–5; and the Lean files and the programs. The corrections listed in this table
were made after N's report and were not examined by a referee.

### Second check of the passage on the notes of Yi Yu (referee O)

Referee O is a run of GPT-6.3-astra in Codex. It was given the same material and the same
questions as N (the note and the README as they were before the corrections of the table
above, the TeX sources of [Yu1]–[Yu3], and no verdict). The run stopped for a technical reason
when it was started on 26 December 2026; N was then started in its place, and the run of O was
resumed and finished on 27 December, after the corrections for N had been made. Its report is
[`REPORT_O.md`](REPORT_O.md). It has the heading "Report N" and numbers its objections N1–N10,
because both referees had the same instructions; here we call these objections O1–O10. Nothing
in the report was changed. N's report was already in the directory in which O was asked to
write its own, and the two reports make nearly the same points in nearly the same order. So O
may have read N's report, and we do not count the two checks as independent of each other.

Verdict: 0 fatal, 0 major, 4 minor, 6 typos. In O's words, "I found no reason in these sources
to dispute the claimed advance for s, t ≥ 2", "no overstatement of the advance for s, t ≥ 2
relative to these manuscripts, and no evidence in the passages examined of an uncredited use of
Yu's work". O checked the 3-colouring of T⁺ on every kind of edge; the statements of inclusion
and non-inclusion between the targets; that every finite subgraph of each of the three positive
targets is 3-colourable and that none of the targets contains the octahedron; and the proofs of
the three notes, in which it reports no gap. It gives a criterion for the finite graphs
contained in the target of the positive theorem of [Yu3]. It asked whether the arguments of the
three notes can be iterated to give K₂,₂,₂ and found no such deduction, with the reservation
that its checks "cannot rule out every possible short argument". And it compared the eleven
graphs of `data/open_14.txt` with the lines marked `NONE` of `data/couplings_14.txt`: the same
eleven strings in the same order.

| # | Objection | Action |
| --- | --- | --- |
| O1 | [Yu1] already gives the infinite graph K_{1,t,ℵ₁} for every t; and "the two infinite statements are incomparable" compares the targets by inclusion only. | Had been corrected after N's report (N1). |
| O2 | The positive theorem of [Yu3] was not described. | Had been corrected (N2). |
| O3 | The description of T⁺ left implicit how many gadgets there are and which vertices they share. | Had been corrected (N3). |
| O4 | "No formalization": the notes say only that they are not formalized in Lean. | Now "no formalization in Lean". |
| O5 (typo) | The list at the end of "Prior work" still named only the seven-vertex graph of [Yu2]. | Had been corrected (N5). |
| O6 (typo) | Step 1 of [Yu1] is stated for a positive integer m, and the note said "for every finite m"; and Lemma 2.2 has no "bipartite case". | Now "for every m ≥ 1; this is the last sentence of our Lemma 2.2 for s ≥ 1". The second half had been corrected (N6). |
| O7 (typo) | The description of [Yu1] omitted the hypothesis on the red sets. | Had been corrected (N7). |
| O8 (typo) | "States the relation for K₂,₂,₂ or for 3-colourable graphs" needed "in ZFC" and "all finite". | Had been corrected (N8). |
| O9 (typo) | The titles in the bibliography differ from those of the manuscripts. | Had been corrected (N9): the entries give the titles of the papers, and the headings of the Zenodo records, which we read in the records. |
| O10 (typo) | "The new cases are s, t ≥ 2, the first of which is the octahedron": the first new case is K_{2,2,ℵ₁}, and the octahedron is a finite subgraph of it. | Now "already s = t = 2 gives the octahedron K₂,₂,₂", in the note and in the README. |

In its section on fairness O also observes, as N did (N4), that Step 2 of the proof in [Yu1]
gives the case s = 1 of Proposition 4.2, and it proposes to replace the words "by a different
route"; this had been done. O states what it did not check: the Zenodo records (it worked
offline), the papers cited for classical and conditional results, and the rest of the note,
the Lean files and the searches. The three corrections made after O's report were not examined
by a referee.

## What the review does not cover

- No referee checked the Lean proofs line by line; they checked the statements, the definitions
  used, the absence of escape hatches, and that the files compile.
- [BH87] and [Ba89] were not available to us or to the referees. They are used only in remarks
  and for the statements that a relation holds under MA(ℵ₁) (Proposition 6.1(b), Corollary 10.4,
  Theorems 11.1 and 11.2 and Corollary H).
- The correctness of [HHKK1] and [HHKK2] was not examined. Referees N and O followed the proofs
  of [Yu1]–[Yu3] and report no gap, which is not a refereeing of those notes. No proof in the
  note depends on any of these five texts.
- The novelty claims rest on searches (listed in the reports and in the main README). A
  negative search is not a proof of novelty.
- Sections 9–11 have been read by AI referees only, and they are not formalized.
- The sections grew between the rounds, so not every part was read by every referee: the
  schedules with sinks and couplings, the admissible orders and the statements about 13 and 14
  vertices were examined in round 5 only.
- No referee repeated the whole census. For 13 vertices referees J and K re-tested the 1 815
  exceptional graphs, and M repeated three of 64 slices of the computation; for 14 vertices J
  counted the graphs, J and M repeated 15 of the 512 parts between them (4 786 155 of the
  263 036 202 graphs), and J and K re-tested all the lists of exceptional graphs. That every
  other graph has a schedule with sinks rests on our own runs, in which every sequence found was
  checked by a separate program; the numbers of the run for 14 vertices are in
  `data/census_14_parts.txt`, and the commands are in `data/README.md`.
- The programs of the referees (`referee_J/`, `referee_K/`, `check_yu.py`) were written and run
  by the AI systems named above. We ran them again where this file says so; nobody else has
  examined them. The checker that referee M wrote for schedules with sinks and couplings, and its
  other scripts, are not in this repository.
- The corrections made after the last three reports (M, N and O) were not examined by a referee.
- The argument mentioned in Remark (2) after Theorem 11.2 (for one of the eleven open graphs) has
  not been reviewed and is not part of the note.
