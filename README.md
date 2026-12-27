# Erdős Problem 597, finite case: ω₁² → (ω₁·ω, G)² holds in ZFC for every finite graph of chromatic number at most three

*Also: a larger class of positive instances ("graphs with a schedule with sinks and couplings"), a
new obstruction under CH (cover graphs without "triple diamond", and more precisely graphs without
an "admissible order"), and, for the companion relation ω₁·ω → (ω₁·ω, H)², the exact list of the
graphs with at most 14 vertices for which it is a theorem of ZFC (40 + 153 minimal obstructions),
with the exception of eleven graphs with 14 vertices that remain open.*

**Signed:** Víctor Uceda Uceda (victoruceda2@gmail.com).
**AI disclosure:** the mathematics, the literature search, the Lean code, the programs and this text
were produced by an AI system (Claude Fable 5.2, Anthropic, run in Claude Code) working for the
author, who has not verified the mathematics by hand; one of the C programs, three of the referee
reports and the checking programs of `review/referee_J/` come from a second AI system
(GPT-6.3-astra, OpenAI, run in Codex). See "Who did what" at the end.
**Status:** partial result. The main theorem for finite 3-colourable graphs is proved in Lean 4
(`lean/`, kernel-checked, axioms `propext`, `Classical.choice`, `Quot.sound` only). The written proofs
([PROOF.md](PROOF.md)) were refereed adversarially by separate AI runs, in five rounds and two
confirmation passes ([review/REVIEW.md](review/REVIEW.md)). The statements about small graphs rest on
computer searches (`scripts/`, `data/`). Not peer reviewed by humans.

*Resumen en español.* El caso finito del problema 597 de Erdős pregunta si ω₁² → (ω₁·ω, G)² para todo
grafo finito G sin K₄: toda coloración rojo/azul de los pares del ordinal ω₁² tiene un conjunto rojo de
tipo de orden ω₁·ω o una copia azul de G. Según un preprint reciente de Howe, Huffman, Kohlmeyer y
Kruer (sin arbitrar), el enunciado universal es independiente de ZFC, así que la pregunta que queda es
para qué grafos es un teorema de ZFC. Aquí se demuestra:
(A) en ZFC, todo grafo en ω₁² sin conjunto independiente de tipo ω₁·ω contiene el tripartito completo
K_{s,t,ℵ₁}, luego la relación vale para **todo grafo finito 3-coloreable** (verificado en Lean 4; los
casos con s ≤ 1 o t ≤ 1 ya se seguían de resultados clásicos de Erdős y Hajnal, lo nuevo es s, t ≥ 2,
empezando por el octaedro K₂,₂,₂);
(B) en ZFC, vale también para K̄_s + H cuando H es «ω-forzado», es decir cuando ω₁·ω → (ω₁·ω, H)²;
(F) en ZFC, todo grafo que admite un «calendario» (*schedule*), o más en general un «calendario con
sumideros» o un «calendario con sumideros y acoplamientos», es ω-forzado: entre ellos los ciclos de
longitud ≥ 4, el grafo de Petersen, todos los grafos sin triángulos de hasta 10 vértices y todos
salvo 2, 35 y 1 815 de los de 11, 12 y 13 vértices. Con (B) esto da los primeros ejemplos de número
cromático 4 (ruedas impares, huso de Moser, grafo de Grötzsch) y decide 2 896 268 de los 3 005 078
grafos sin K₄ de hasta 10 vértices; el menor sin decidir es el complemento de C₇;
(G) bajo CH, todo grafo ω-forzado es un grafo de cobertura (el grafo de un diagrama de Hasse) con una
orientación sin «rombo triple», y más precisamente tiene un «orden admisible». Por eso, para el grafo
de Grötzsch y el de Andrásfai de 11 vértices, que no tienen triángulos, la relación
ω₁·ω → (ω₁·ω, H)² es independiente de ZFC;
(H) con ello queda determinado, para cada grafo de hasta 14 vértices salvo once grafos de 14
vértices, si ω₁·ω → (ω₁·ω, H)² es un teorema de ZFC: lo es si y solo si el grafo admite una
orientación de ese tipo, y si y solo si no contiene ninguno de 40 + 153 grafos (el triángulo,
Grötzsch, Andrásfai, 3 de 12 vértices, 34 de 13 y 153 de 14). De los 263 036 202 grafos 2-conexos sin
triángulos de 14 vértices, 121 254 no tienen esa orientación (la relación falla bajo CH),
262 914 179 tienen calendario con sumideros, otros 758 tienen calendario con sumideros y
acoplamientos, y quedan 11 sin decidir: son los primeros casos abiertos.
**No se resuelve el caso finito**: queda abierta la clasificación de los grafos para los que la
relación en ω₁² es un teorema de ZFC.

## 1. The problem and the results

Erdős and Hajnal proved ω₁² → (ω₁·ω, 3)². Erdős asked whether ω₁² → (ω₁·ω, G)² holds for K₄-free
graphs G, and noted that this is open even for finite G [Er87, p. 224]. In Formal Conjectures the
finite question is `Erdos597.erdos_597.variants.finite` (category `research open`):

```lean
theorem erdos_597.variants.finite :
    ∀ (W : Type) [Fintype W] (G : SimpleGraph W), G.CliqueFree 4 →
      OrdinalGraphRamsey ((ω_ 1) ^ (2 : ℕ)) ((ω_ 1) * ω) G
```

By [HHKK1] (an unrefereed preprint of November 2026) this universal statement is independent of ZFC,
if ZFC is consistent: true under MA(ℵ₁), false under CH for one finite K₄-free graph H₀. What remains
is to decide *for which finite graphs the relation is a theorem of ZFC*. This repository does not
settle that. It proves the following; all proofs are in [PROOF.md](PROOF.md). A finite graph H is
called *ω-forced* if ω₁·ω → (ω₁·ω, H)².

* **Theorem A (ZFC).** For finite s, t, every graph on ω₁² without an independent set of order type
  ω₁·ω contains the complete tripartite graph K_{s,t,ℵ₁}. Hence **ω₁² → (ω₁·ω, G)² for every finite
  graph G with χ(G) ≤ 3.** (Finite form verified in Lean. The cases with s ≤ 1 or t ≤ 1 follow from
  classical theorems of Erdős and Hajnal, and the case s = 1 is also contained in [Yu1], whose
  infinite target contains K_{1,t,ℵ₁}; the new cases are s, t ≥ 2, and already s = t = 2 gives the
  octahedron K₂,₂,₂.)
* **Theorem B (ZFC).** ω₁² → (ω₁·ω, K̄_s + H)² for every s ≥ 0 and every finite ω-forced graph H,
  where K̄_s + H is H plus s new vertices joined to all of H. Equivalently, the relation holds for
  every finite G with an independent set A such that G − A is ω-forced. (For s = 1 this follows from
  the neighbourhood theorem of [EH71] and a standard lemma, and for bipartite H it is contained in
  Theorem A; new for s ≥ 2 and H not bipartite.)
* **Theorem C (ZFC).** The ω-forced graphs include all bipartite graphs (classical, [EH66]) and are
  closed under disjoint unions, one-point sums, subgraphs and *gluing a pentagon along an edge*; in
  particular every cycle C_k, k ≥ 4, is ω-forced. So are the graphs Θ(s, m) (K_{s,m} plus a path of
  length 3 between two vertices of the side of size s).
* **Corollary D (chromatic number 4; ZFC).** The relation on ω₁² holds for the odd wheels
  K₁ + C_{2k+1} (k ≥ 2) and more generally for K̄_s + C_{2k+1}, for the Moser spindle, for the
  Grötzsch graph, and for the Mycielskian of every ω-forced graph.
* **Corollary E (ZFC).** The relation holds for every K₄-free graph on at most seven vertices except
  possibly the complement of the 7-cycle: 850 of the 851 graphs.
* **Theorem F (ZFC; schedules).** Every finite graph that has a *schedule*, or more generally a
  *schedule with sinks*, or a *schedule with sinks and couplings*, is ω-forced. A schedule is a
  sequence in which every vertex occurs twice, "created" and later "picked", subject to two
  conditions on the edges; in a schedule with sinks the second condition may be replaced by a third
  one at a vertex that is created after all its neighbours and picked at once; in a schedule with
  sinks and couplings a vertex may moreover have two open upper neighbours when a third one is
  created, at the price of a condition on the order of the picks (PROOF.md §9). The graphs with a
  schedule are closed under subgraphs, disjoint unions and one-point sums; they include the graphs of
  Theorem C, the Petersen graph, the Wagner graph, and **every triangle-free graph with at most 10
  vertices**. All but 2, 35 and 1 815 of the triangle-free graphs with 11, 12 and 13 vertices have a
  schedule with sinks. A graph with a schedule of any of the three kinds is a *cover graph* (the
  graph of a Hasse diagram).
* **Theorem G (CH).** Under CH, every ω-forced graph has an acyclic orientation in which no arc is
  accompanied by another directed path between its ends (a *Hasse orientation*; so the graph is a
  cover graph) and no two vertices are joined by three directed paths of length 2 (no "triple
  diamond"). Hence, although they are triangle-free, **the Grötzsch graph and the Andrásfai graph on
  11 vertices are not ω-forced under CH**, and for them ω₁·ω → (ω₁·ω, H)² is independent of ZFC. The
  same holds for the Mycielskian of every non-bipartite graph, by a theorem of Lai, Lih, Lin and Tong
  on cover graphs. More precisely, under CH every ω-forced graph has an *admissible order*: a linear
  order of the vertices whose induced orientation has the two properties above and in which no
  out-neighbour c of a vertex u lies between two other out-neighbours a, b of u and a common
  out-neighbour of a and b. The order of the creations in a schedule with sinks and couplings is
  admissible.
* **Corollary H (classification up to 14 vertices, with eleven exceptions).** If ZFC is consistent:
  for a graph H with at most 14 vertices that is not one of the eleven graphs of
  `data/open_14.txt`, ω₁·ω → (ω₁·ω, H)² is a theorem of ZFC **if and only if** H has a Hasse
  orientation without triple diamond, **if and only if** H contains none of 40 + 153 explicitly
  listed graphs: the triangle, the Grötzsch graph, the Andrásfai graph on 11 vertices, three graphs
  with 12 vertices, 34 graphs with 13 vertices (`data/minimal_obstructions.txt`) and 153 graphs with
  14 vertices (`data/minimal_obstructions_14.txt`). Otherwise the relation fails under CH and holds
  under MA(ℵ₁). The exceptions among the triangle-free graphs are 2 of the 105 071 graphs with 11
  vertices, 35 of the 1 262 180 with 12 and 1 815 of the 20 797 002 with 13.
* **14 vertices.** Of the 263 036 202 two-connected triangle-free graphs with 14 vertices, 121 254
  have no Hasse orientation without triple diamond (not ω-forced under CH), 262 914 179 have a
  schedule with sinks and 758 further ones have a schedule with sinks and couplings (ω-forced in
  ZFC). The remaining **eleven graphs** (`data/open_14.txt`; 29 to 31 edges) have such an
  orientation, and even an admissible order, but no schedule with sinks and couplings was found for
  them, and **we do not know whether they are ω-forced**. They are the smallest graphs for which the
  question "is ω₁·ω → (ω₁·ω, H)² a theorem of ZFC?" is open.
* **Corollary I (ZFC).** ω₁² → (ω₁·ω, G)² for every finite graph G that has an independent set A
  such that every block of G − A has a schedule with sinks and couplings; in particular for every
  graph with at most 11 vertices in which some independent set meets all triangles. This settles
  2 896 268 of the 3 005 078 K₄-free graphs with at most 10 vertices; 1, 24, 1 263 and 107 522
  graphs with 7, 8, 9 and 10 vertices remain undecided.

Consequences: a finite graph for which the relation on ω₁² is not provable in ZFC (such as H₀) must
have chromatic number at least 4, and chromatic number 4 alone is not an obstruction. For the relation
on ω₁·ω, triangle-freeness is necessary under CH but not sufficient: the right notion is at least as
strong as "has an admissible order", which implies "cover graph without triple diamond"; up to 13
vertices it is exactly the latter, and with 14 vertices as well, except possibly for eleven graphs.
The Grötzsch graph, and more generally the Mycielskians of the odd cycles, separate the two
relations: ω₁² → (ω₁·ω, G)² is a theorem of ZFC for them, ω₁·ω → (ω₁·ω, G)² is not.

## 2. What is formalized

`lean/Erdos597ThreeColourable.lean` (Lean 4.36.0, Mathlib, Formal Conjectures' `OrdinalGraphRamsey`),
1106 lines, no `sorry`:

```lean
theorem ThreeCol597.erdos_597_finite_of_colorable_three :
    ∀ (W : Type) [Fintype W] (G : SimpleGraph W), G.Colorable 3 →
      OrdinalGraphRamsey ((ω_ 1) ^ (2 : ℕ)) ((ω_ 1) * ω) G

theorem ThreeCol597.erdos_597_finite_of_apex_bipartite :
    ∀ (W : Type) [Fintype W] (G : SimpleGraph W) (v : W) (c : W → Bool),
      (∀ a b, G.Adj a b → a ≠ v → b ≠ v → c a ≠ c b) →
      OrdinalGraphRamsey ((ω_ 1) ^ (2 : ℕ)) ((ω_ 1) * ω) G

theorem ThreeCol597.erdos_597_finite_of_card_le_five :
    ∀ (W : Type) [Fintype W] (G : SimpleGraph W), Fintype.card W ≤ 5 → G.CliqueFree 4 →
      OrdinalGraphRamsey ((ω_ 1) ^ (2 : ℕ)) ((ω_ 1) * ω) G
```

The first is the Formal Conjectures statement with `G.CliqueFree 4` replaced by the stronger
hypothesis `G.Colorable 3`; the third is the Formal Conjectures statement with the extra hypothesis
`Fintype.card W ≤ 5`. `lean/StatementCheck.lean` makes Lean confirm both against the Formal
Conjectures source. **Not formalized** (paper proofs only): the infinite form K_{s,t,ℵ₁} of Theorem A,
Theorem B for non-bipartite H, Theorems C, F and G, Corollaries D, E, H and I, and all the
computer-assisted statements. See [lean/README.md](lean/README.md).

## 3. Prior work, and what is and is not claimed

The full account, with the exact statements and page references, is in the section "Prior work" of
[PROOF.md](PROOF.md). In short:

* **Classical.** Erdős–Hajnal [EH71, Theorem 5]: ω₁² → (ω₁·ω, 3)². Its key step, the theorem (4.3)
  of [EH71, p. 182], gives in a graph on ω₁² with independent rows and no independent set of type
  ω₁·ω a vertex joined to a set of type ω₁·ω. Erdős–Hajnal [EH66, Corollary 5.6]: a graph of
  uncountable colouring number, in particular of uncountable chromatic number, contains K_{n,ℵ₁};
  this gives the relation for K_{n,ℵ₁} and for all finite bipartite graphs. Together they give, by a
  short argument using two standard lemmas, the relation for **every finite graph that becomes
  bipartite after deleting one vertex** (the case s = 1 of Theorem A). Baumgartner–Hajnal [BH87]:
  ω₁² → (ω₁·ω, 3, 3)², and CH ⇒ ω₁² ↛ (ω₁·ω, 4)². Under CH, ω₁·ω ↛ (ω₁·ω, 3)² ([EH71, Theorem 1/A],
  stated there under GCH; Larson, see [CGW]); under MA(ℵ₁), ω₁·ω → (ω₁·ω, n)² [Ba89].
* P. White and Claude (working report on erdosproblemaday.com/report/597, July 2026): finite K₄-free
  block graphs; closure of the relation under disjoint unions and one-point sums (quoted here as
  Lemma 7.3).
* `rpinho/erdos-597-books` (R. Pinho, December 2026, Lean): C₄ and K₄ − e follow in two lines from
  [BH87], and the books K_{1,1,m} from [EH71, (4.3)]; the repository says these are known results.
* Yi Yu, three notes on Zenodo, all prior to this work. [Yu1] (1 December 2026) states and proves
  the relation for an infinite graph that contains K_{1,t,ℵ₁} for every t, hence for every finite
  graph that becomes bipartite after deleting one vertex; this contains the case s = 1 of
  Theorem A. [Yu2] (3 December 2026): a larger infinite graph T⁺, hence its finite subgraphs, of
  which it states one with 7 vertices. [Yu3] (3 December 2026): a ZFC counterexample to the
  infinite question, and the relation for another infinite graph. All finite subgraphs of these
  three infinite graphs are 3-colourable, so for finite graphs all of this is contained in
  Theorem A; [Yu2] and [Yu3] say that their arguments do not give K₂,₂,₂. [Li]: an infinite target.
* Howe, Huffman, Kohlmeyer and Kruer [HHKK1]: independence of the universal finite statement, and a
  ZFC counterexample for an infinite target. [HHKK2] (same authors): ω₁² → (ω₁·ω, 3, …, 3)² in ZFC;
  formalized in Lean by Chan Tin Ping (`ChanTinPing/Erdos_1171_Lean`), independently of which the
  Lean file here was written.
  **The method of §§3–4 of PROOF.md is taken from §§2–3 of [HHKK2]** (slices, stocks, full and small
  sets, the reduction to "nested" edges, and the lemma on full sets); PROOF.md says exactly which of
  our lemmas corresponds to which of theirs. What is added there is the extension of the reduction
  from triangle-free graphs to arbitrary graphs (a clique dichotomy) and the observation that the
  lemmas, iterated, give complete tripartite graphs and K̄_s + H.
* **The construction behind Theorem G** follows the recursion of [EH71, Theorem 1/A] and of
  [HHKK1, §4] (a graph on ω × ω₁ in which every point is joined to at most one point of each higher
  row, meeting every earlier "pattern"); [HHKK1] describes its construction as an instance of the
  nested-interval method of [BH87] and [CGW]. S. Mele's Lean development
  `ssmele/erdos597-baumgartner-independence` (December 2026) uses the same recursion with an
  almost-disjointness rule. What is added here are two rules (no point of a neighbourhood is
  reachable from another one; no three points of a neighbourhood have a common out-neighbour) and
  the consequence for finite graphs. PROOF.md, remark after Theorem 10.1, gives the exact comparison.
* **Cover graphs** are a classical topic of order theory (see the introduction of [LLLT]). That
  the Grötzsch graph is not a cover graph is known (Lih–Lin–Tong, 2008, quoted from [LLLT]), and so
  is the statement that the Mycielskian of a graph G is a cover graph only if G is bipartite
  [LLLT, Theorem 8], which is quoted and not re-proved here. I did not find cover graphs in the
  literature on partition relations.
* **Other recent work on Problem 597.** `miraleung/formal-conjectures-proofs` (December 2026)
  contains a Lean disproof of the infinite statement `erdos_597`. The Left to Solve registry
  `lefttosolve2/open-math-agents` contains reductions of `erdos_597.variants.finite` (the clique
  case, a minimal-counterexample reduction, matchings); none of them overlaps the results here.
* `lefttosolve2/open-math-agents` contains a Lean proof of the Erdős–Hajnal relation. Part 1 of the
  Lean file here is taken from it (Apache-2.0; exact attribution in `lean/README.md` and `NOTICE`).
  The dossier `oneski/left-to-solve-dossiers` on the finite case (20 December 2026) proposes
  three-colourable graphs as a follow-up step, without proof.

Claimed as new, to the best of my knowledge (searches of 25 and 26 December 2026: GitHub
repositories and code, the Left to Solve and Plasma registries, Zenodo, Hexagon, arXiv, the Palomar
registry and erdosproblemaday.com; erdosproblems.com itself was not consulted, as its policy asks
automated agents not to read it):

1. Theorem A for s, t ≥ 2 (K_{s,t,ℵ₁}, the octahedron, all finite 3-colourable graphs) and its formal
   proof;
2. Theorem B for s ≥ 2 and H not bipartite;
3. Theorem C beyond bipartite graphs (one-sums, pentagon gluing, odd cycles, Θ(s, m)), i.e.
   ω₁·ω → (ω₁·ω, H)² in ZFC for these graphs H;
4. Corollary D (the first finite graphs of chromatic number 4) and Corollary E;
5. Theorem F (schedules, schedules with sinks, schedules with sinks and couplings; the two lemmas
   on countable hitting sets and on sinks), in particular ω₁·ω → (ω₁·ω, H)² in ZFC for the Petersen
   graph and for every triangle-free graph with at most 10 vertices;
6. Theorem G (under CH, ω-forced graphs are cover graphs without triple diamond, and have an
   admissible order), and with it the first triangle-free graphs for which ω₁·ω → (ω₁·ω, H)² is
   independent of ZFC;
7. Corollary H (the classification up to 14 vertices, its 40 + 153 minimal obstructions and its
   eleven open cases), and Corollary I.

All the positive ZFC results for finite targets listed above concern 3-colourable graphs, so
Theorem A contains them. I may have missed earlier work. In particular [BH87] and [Ba89], which
study partition relations for ω₁·ω and for other countable-cofinality ordinals, were not available
to me; I cannot exclude that they contain results about graph targets that overlap Theorems C, F
or G.

## 4. Files, and how to check them

| File | Content |
| --- | --- |
| `PROOF.md` | statements and complete proofs; prior work; what is formalized |
| `lean/Erdos597ThreeColourable.lean` | the formal proofs of §2 |
| `lean/make_statement_check.sh`, `lean/StatementCheck.lean` | generated check, against the Formal Conjectures source, that the statements of §2 are special cases of `erdos_597.variants.finite` |
| `lean/README.md` | how to compile, expected output, map of the file, attribution |
| `scripts/schedules.py` | search for schedules, and a separate checker that verifies a given schedule against the definition (PROOF.md §9) |
| `scripts/sinks.py` | the same for schedules with sinks: a search and a literal checker of (S1), (S2), (S3) |
| `scripts/sinkc.c`, `scripts/sinkc_notes.md` | fast exhaustive search for schedules with sinks (C), and the argument for its exhaustiveness |
| `scripts/sinkplain.c` | a second exhaustive search for schedules with sinks, without the shortcuts of `sinkc.c`; used to confirm its negative answers |
| `scripts/checkc.c` | literal checker of (S1), (S2), (S3) in C, used for the hundreds of millions of sequences with 13 and 14 vertices |
| `scripts/couplings.py` | literal transcription of the definition of schedules with sinks and couplings (PROOF.md, Theorem 9.14), and a checker for given sequences |
| `scripts/couplec.c` | exhaustive search for schedules with sinks and couplings (with `-s`: for schedules with sinks) |
| `scripts/orientations.py` | Hasse orientations and triple diamonds, by backtracking and by brute force; classification and minimality tests; the configuration of Proposition 9.11 (PROOF.md §§9–11) |
| `scripts/orientc.c` | the same search in C |
| `scripts/critical.py` | reduces a list of graphs modulo a list of smaller graphs known to have no Hasse orientation without triple diamond (Fact 9.16) |
| `scripts/admissible.py`, `scripts/admissible.c` | admissible orders (PROOF.md §10): a literal checker of (L1), (L2), and a search over all Hasse orientations without triple diamond |
| `scripts/extend.py` | the one-vertex extensions of a list of triangle-free graphs (Fact 10.7) |
| `scripts/transversals.py` | independent sets meeting all triangles, for the census of K₄-free graphs (PROOF.md §11) |
| `scripts/seven_vertices.py` | the enumeration of the K₄-free graphs on at most 7 vertices behind Corollary E (numpy; about one second) |
| `data/` | the output of these programs: a schedule for every triangle-free graph with at most 12 vertices that has one, the lists of exceptional graphs with 11–14 vertices, the sequences with couplings for 758 graphs with 14 vertices, the eleven open graphs, the 40 + 153 minimal obstructions, the numbers of the census of 14 vertices part by part; see `data/README.md` |
| `review/REVIEW.md` | the adversarial reviews (AI referees; five rounds, two confirmation passes and two checks of what is said about the notes of Yi Yu) and what changed because of them |
| `review/REPORT_*.md` | the verbatim reports: C, D (round 2), E (confirmation pass), F, G (round 3), H, I (round 4), J, K (round 5), L, M (confirmation passes after round 5), N, O (the two checks of what is said about the notes of Yi Yu) |
| `review/independent_enumeration.py` | the enumeration written from scratch by one referee to cross-check `seven_vertices.py` (standard library; about ten seconds) |
| `review/check_yu.py` | the script of referee N: checks on finite truncations of the infinite graphs of [Yu2] and [Yu3] (3-colourings, no K₄, no octahedron), and the command that selects the eleven open graphs (`python3 review/check_yu.py data`; standard library; less than a second) |
| `review/referee_J/` | the programs that referee J wrote to check §§9–11 independently, with the logs of their runs: an encoding of schedules with sinks and couplings as a satisfiability problem (`sat.cpp`, needs the CaDiCaL library), a second literal checker (`literal.py`), a test for Hasse orientations without triple diamond by chordless cycles (`cycles.cpp`), and `reproduce.sh` with all the commands |
| `review/referee_K/` | the programs that referee K wrote to check the programs and the data of §§9–11 independently: a checker and an exhaustive search for schedules with sinks and couplings written from the definition (`kcheck.py`, `ksearch.c`), a search for Hasse orientations without triple diamond (`korient.c`), a checker and a brute-force search for admissible orders, and tests of Lemmas 9.12, 9.13 and 10.5 on small graphs; `reproduce.sh` lists the commands and the expected results |

The programs need Python 3 (standard library only, except `seven_vertices.py`), a C compiler and, for
the censuses, `geng` and `labelg` from [nauty](https://pallini.di.uniroma1.it/).

```bash
python3 scripts/seven_vertices.py          # Corollary E: the counts, the wheel W5, the single exception
python3 review/independent_enumeration.py # the same counts, by an independent program

python3 scripts/schedules.py examples      # schedules for C5, C7, Petersen, Wagner; none for Groetzsch, Andrasfai
python3 scripts/schedules.py selftest      # search against brute force, all graphs with <= 5 vertices (some minutes)
python3 scripts/schedules.py check < data/schedules_n01-10.txt           # re-verify the stored schedules
gunzip -c data/schedules_n11.txt.gz | python3 scripts/schedules.py check # 105071 lines, 2 marked NONE
gunzip -c data/schedules_n12.txt.gz | python3 scripts/schedules.py check # 1262180 lines, 37 marked NONE
geng -t 10 | python3 scripts/schedules.py count                          # redo the search of Fact 9.4(a)

python3 scripts/sinks.py examples          # the two sequences of Fact 9.9, checked against (S1), (S2), (S3)
python3 scripts/sinks.py check < data/sink_schedules_12.txt

python3 scripts/orientations.py examples   # Groetzsch: 0 Hasse orientations; Andrasfai: 176, all with a triple diamond
python3 scripts/orientations.py brute      # the same two results by brute force (under a minute to a few minutes)
grep -v '^#' data/no_schedule_12.txt | cut -d' ' -f1 | python3 scripts/orientations.py classify
grep -v '^#' data/minimal_obstructions.txt | python3 scripts/orientations.py minimal   # 40 minimal

cc -O2 -o sinkc scripts/sinkc.c ; cc -O2 -o checkc scripts/checkc.c ; cc -O2 -o orientc scripts/orientc.c
geng -q -t 13 | ./sinkc | ./checkc <(geng -q -t 13) > none13.g6   # Fact 9.10(a): 20797002 lines, 1815 NONE
geng -q -t 13 | ./orientc | grep -c ' bad'                         # Fact 9.10(b): 1815

python3 scripts/couplings.py selftest      # the directed theta, the And(4) sequence without (C), ...
python3 scripts/couplings.py check < data/couplings_14.txt      # 769 lines: 758 valid, 11 marked NONE
python3 scripts/admissible.py selftest
python3 scripts/admissible.py creation < data/couplings_14.txt  # the 758 creation orders are admissible
python3 scripts/admissible.py check < data/open_14.txt          # the 11 open graphs: admissible orders
cc -O2 -o couplec scripts/couplec.c ; cc -O2 -o admissible scripts/admissible.c
grep -v '^#' data/open_14.txt | cut -d' ' -f1 | ./admissible -a # numbers of orientations of the 11 graphs
grep -v '^#' data/couplings_14.txt | cut -d' ' -f1 | python3 scripts/extend.py | labelg -q | LC_ALL=C sort -u \
  | ./admissible | cut -d' ' -f2 | sort | uniq -c              # Fact 10.7: 128015 admissible, 45175 bad
grep -v '^#' data/minimal_obstructions_14.txt | python3 scripts/orientations.py minimal  # 153 minimal

geng -k 8 | python3 scripts/transversals.py minimal   # 6431 graphs, 24 without an independent set meeting all triangles
```

`data/README.md` describes every data file and gives the commands that regenerate it, including the
census of the graphs with 14 vertices (about three hours on eight cores for the schedules with
sinks, and some minutes for the search for couplings on the 769 remaining graphs).

## 5. Limitations

* The finite case of Problem 597 is **not** settled here. If [HHKK1] is correct, its universal form is
  independent of ZFC, and the classification of the graphs for which the relation is a ZFC theorem is
  open; the complement of C₇ is the smallest graph that we cannot decide, and 108 810 K₄-free graphs
  with at most 10 vertices are undecided.
* For the relation on ω₁·ω the classification is complete only up to 13 vertices. With 14 vertices
  there are eleven two-connected graphs that have a Hasse orientation without triple diamond (and an
  admissible order) and for which we found no schedule with sinks and couplings; for them, and for
  the question which of these properties (if any) characterises the ω-forced graphs in general, we
  have no answer.
* The statements about small graphs depend on computer searches. A positive statement ("this graph has
  a schedule with sinks", "… with sinks and couplings", "… an admissible order") comes with a sequence
  or an order that is checked by a short program sharing no code with the search; the sequences
  without couplings for 13 and 14 vertices are not stored but regenerated and checked by the commands
  of `data/README.md`. The negative statements used in theorems ("no Hasse orientation without triple
  diamond") rest on exhaustive searches, run with three programs that share no code for the graphs
  with at most 13 vertices; for the 121 254 graphs with 14 vertices they rest on the C program,
  confirmed for 116 964 of them by a reduction to the graphs with 13 vertices, for the other 4 290 by
  the Python program, and for all of them by the programs of two referees
  (`review/referee_J/cycles.cpp`, `review/referee_K/korient.c`). The statements that 769 graphs with
  14 vertices have no schedule with sinks, and that eleven of them have no schedule with sinks and
  couplings, rest on exhaustive searches (three programs for the first; for the second our program and
  a second implementation by a referee, `review/referee_K/ksearch.c`; and for both another referee's
  independent encoding as a satisfiability problem, `review/referee_J/sat.cpp`); the partition
  relations and the classification do not depend on them. That the census of the graphs with 14
  vertices is complete rests on `geng` (the number of graphs agrees with the sequence A345246 of the
  OEIS, which was contributed by the author of `geng`) and on a run of about three hours whose
  262 914 179 sequences were checked but are not stored; `data/census_14_parts.txt` gives its
  numbers part by part, and two referees repeated 15 of the 512 parts between them.
* The proofs here do not use [HHKK1], [HHKK2], [Yu1]–[Yu3], [EH66] or (4.3) of [EH71] as black
  boxes, but the method of §§3–4 is that of [HHKK2], the case s = 1 is classical, and the
  construction of §10 refines one of Erdős and Hajnal.
* Not peer reviewed. Apart from the Lean kernel (for the statements of §2), the proofs have been
  checked by AI only.
* Novelty is asserted only relative to the searches described in §3.
* [BH87] and [Ba89] were not available to me; their statements are quoted from [Er87], [Ko25], [CGW]
  and [HHKK1]. They are used in remarks and for the statements that a relation holds under MA(ℵ₁),
  not in the proofs of the theorems. See also the end of §3.

## 6. Who did what

* Claude Fable 5.2 (Anthropic), run in Claude Code and working for the author: literature search, the
  mathematics, the Lean formalization, the programs in `scripts/` (except `scripts/sinkc.c`) and
  this text (24–27 December 2026).
* Separate runs of Claude Opus (Anthropic) acted as adversarial referees A–G, I and K–N without being
  told a verdict, and wrote parts of the Lean file under direction; see `review/REVIEW.md`.
* GPT-6.3-astra (OpenAI), run in Codex: referees H, J and O, the programs of `review/referee_J/`, the
  program `scripts/sinkc.c` with its notes, and the first run of the search on the two-connected
  graphs with 13 vertices.
* The author has not verified the mathematics by hand.

## Licence

Text, tables and data (`README.md`, `PROOF.md`, `data/`, `lean/README.md`,
`scripts/sinkc_notes.md`, the reports in `review/` and the logs in `review/referee_J/`): CC BY 4.0.
Code (the programs in `lean/` and `scripts/`, `review/*.py`, and the programs in
`review/referee_J/` and `review/referee_K/`): Apache License 2.0. See `LICENSE`, `LICENSE-APACHE`
and `NOTICE`.

## References

* [EH66] P. Erdős, A. Hajnal, *On chromatic number of graphs and set-systems*, Acta Math. Acad. Sci.
  Hungar. 17 (1966), 61–99.
* [EH71] P. Erdős, A. Hajnal, *Ordinary partition relations for ordinal numbers*, Period. Math. Hungar.
  1 (1971), 171–185.
* [Er87] P. Erdős, *Some problems on finite and infinite graphs*, Contemp. Math. 65 (1987), 223–228.
* [BH87] J. E. Baumgartner, A. Hajnal, *A remark on partition relations for infinite ordinals with an
  application to finite combinatorics*, Contemp. Math. 65 (1987), 157–167.
* [Ba89] J. E. Baumgartner, *Remarks on partition ordinals*, Lecture Notes in Math. 1401 (1989), 5–17.
* [CGW] W. Chen, S. Garti, T. Weinert, *Cardinal characteristics of the continuum and partitions*,
  Israel J. Math. 235 (2020), 13–38; arXiv:1801.00238.
* [Ko25] P. Komjáth, *The Erdős–Hajnal problem list*, Bull. Symb. Log. 31 (2025), 418–461.
* [HHKK1] W. Howe, G. Huffman, J. Kohlmeyer, L. Kruer, *Erdős problem 597 and finite-target
  independence*, Hexagon preprint 2611.00783, https://hexagonmath.org/abs/2611.00783
* [HHKK2] W. Howe, G. Huffman, J. Kohlmeyer, L. Kruer, *A finite-color partition relation for ω₁²*,
  Hexagon preprint 2611.00584, https://hexagonmath.org/abs/2611.00584
* [Yu1] Yi Yu, *Erdős Problem 597: a common-apex partition relation and the cases C₄ and K₄ − e*
  (the Zenodo record is headed "Erdős Problem 597 Holds for Finite Graphs Made Bipartite by
  Deleting One Vertex"), https://doi.org/10.5281/zenodo.24732899
* [Yu2] Yi Yu, *Linked cones in Erdős Problem 597: a ZFC partition relation* (record headed
  "Erdős Problem 597 Holds for the Linked-Cones Graph T⁺"),
  https://doi.org/10.5281/zenodo.24765683
* [Yu3] Yi Yu, *Erdős Problem 597: a ZFC counterexample and a sharp positive relation at countable
  ranks* (record headed "Erdős Problem 597 Has a ZFC Counterexample with an Uncountable Target"),
  https://doi.org/10.5281/zenodo.24765879
* [Li] A. C. Li, *A Nonuniversality Obstruction to an Ordinal Graph Partition Relation*,
  https://doi.org/10.5281/zenodo.22671917
* [LLLT] H.-H. Lai, K.-W. Lih, C.-Y. Lin, L.-D. Tong, *When is the direct product of generalized
  Mycielskians a cover graph?*, arXiv:1202.5720 (2012; accepted by Ars Combinatoria according to
  the arXiv record).
* Formal Conjectures: https://github.com/google-deepmind/formal-conjectures (commit `39b095d`).
* `rpinho/erdos-597-books`: https://github.com/rpinho/erdos-597-books
* `ChanTinPing/Erdos_1171_Lean`: https://github.com/ChanTinPing/Erdos_1171_Lean
* `ssmele/erdos597-baumgartner-independence`: https://github.com/ssmele/erdos597-baumgartner-independence
* `lefttosolve2/open-math-agents`: https://github.com/lefttosolve2/open-math-agents
* `miraleung/formal-conjectures-proofs`: https://github.com/miraleung/formal-conjectures-proofs
* `oneski/left-to-solve-dossiers`: https://github.com/oneski/left-to-solve-dossiers
