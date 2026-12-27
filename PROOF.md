# Erdős Problem 597, finite case: the relation holds in ZFC for every finite graph of chromatic number at most three

**Claim type: partial result.** The finite case of Erdős Problem 597 [Er87] asks whether

> ω₁² → (ω₁·ω, G)²  for every finite K₄-free graph G,

i.e. whether every red/blue colouring of the pairs of the ordinal ω₁² has a red set of order type
ω₁·ω or a blue (not necessarily induced) copy of G.

**Status of the question.** By a recent preprint of Howe, Huffman, Kohlmeyer and Kruer [HHKK1]
(unrefereed), the statement "for every finite K₄-free G" is *independent of ZFC* (if ZFC is
consistent): it holds under Martin's axiom MA(ℵ₁), by a theorem of Baumgartner [Ba89] that we
could not consult in the original, and it fails under CH for one particular finite K₄-free graph
H₀. If that is accepted, the question that remains is: *for which finite graphs G is the relation
a theorem of ZFC?* This note does not settle that question. It answers it positively for all
graphs of chromatic number at most three and, more generally, for all graphs G that have an
independent set A such that G − A has a *schedule with sinks and couplings* (§9). This covers
infinite families of graphs of chromatic number four and all but 108 810 of the 3 005 078 K₄-free
graphs with at most ten vertices; the smallest graph that we cannot decide is the complement of
C₇. For the companion relation ω₁·ω → (ω₁·ω, H)², on which this rests, the note determines for
every graph H with at most fourteen vertices, with the exception of eleven graphs with 14
vertices, whether it is a theorem of ZFC: it is one if and only if H has an acyclic orientation
of a certain kind, and if and only if H contains none of 40 + 153 explicitly listed graphs
(Corollary H). None of our proofs uses a result of [HHKK1].

**Disclosure.** Víctor Uceda Uceda (victoruceda2@gmail.com), 27 December 2026. The mathematics,
the Lean formalization and the text of this note were produced by an AI system (Claude,
Anthropic) directed by the signing author, who has not checked the proofs by hand. The statement
for finite 3-colourable graphs is machine-checked in Lean 4 (§8). Everything else has been checked
only by AI referees (`review/REVIEW.md`), not by a human expert, and should be read accordingly.
A second AI system (GPT-6.3-astra, run through OpenAI's Codex) wrote three of the referee reports,
the checking programs of `review/referee_J/` and the C program `scripts/sinkc.c`, and made the
first run of the search on the two-connected graphs with 13 vertices (Fact 9.10); see also
Remark (2) after Theorem 11.2.
The statements called "Fact" and the tables rest on computer searches; the programs and their
output are in `scripts/` and `data/`.

## 0. Results

Graphs are simple; "Γ contains H" means "Γ has a subgraph isomorphic to H"; K_{s,t,ℵ₁} is the
complete tripartite graph with parts of sizes s, t and ℵ₁.

**Theorem A (ZFC).** Let s, t be finite. Every graph on ω₁² without an independent set of order
type ω₁·ω contains K_{s,t,ℵ₁}. Hence ω₁² → (ω₁·ω, K_{s,t,ℵ₁})², and in particular

> ω₁² → (ω₁·ω, G)²  for every finite graph G with χ(G) ≤ 3.

The statement for finite 3-colourable graphs is formalized in Lean 4 (§8). The statement is
symmetric in s and t, and the cases with s ≤ 1 or t ≤ 1 are not new: K_{s,0,ℵ₁} = K_{s,ℵ₁} is
classical, and the case s = 1 follows from classical theorems of Erdős and Hajnal and is contained
in [Yu1], whose infinite target contains K_{1,t,ℵ₁} for every t (see "Prior work"). The new cases
are s, t ≥ 2; already s = t = 2 gives the octahedron K₂,₂,₂.

For a graph H and s ≥ 0 let K̄_s + H be H together with s new vertices joined to all vertices of
H (and not to each other); K̄₁ + H = K₁ + H is the cone over H. A finite graph H is *ω-forced* if
it is contained in every graph Γ of the following kind: the vertex set of Γ is the union of
pairwise disjoint uncountable independent sets V₀, V₁, V₂, … ("rows"), and no set that is
uncountable in infinitely many rows is independent (§6). Equivalently, ω₁·ω → (ω₁·ω, H)²
(Proposition 6.1).

**Theorem B (ZFC).** If H is a finite ω-forced graph and s ≥ 0, then ω₁² → (ω₁·ω, K̄_s + H)².
Equivalently: ω₁² → (ω₁·ω, G)² for every finite graph G that has an independent set A such that
G − A is ω-forced. (For s = 1 this follows from the neighbourhood theorem of [EH71] and
Lemma 3.1; see the remark after Proposition 4.2. The cases s ≥ 2 need §4. When H is bipartite,
K̄_s + H is 3-colourable and the statement is contained in Theorem A.)

**Theorem C (ZFC; sufficient conditions for a graph to be ω-forced).** Let 𝒯 be the smallest class
of finite graphs that
1. contains every finite bipartite graph,
2. is closed under disjoint unions,
3. is closed under one-sums (glue two graphs along a single vertex),
4. is closed under *gluing a pentagon along an edge*: if H ∈ 𝒯 and cd ∈ E(H), then the graph
   obtained from H by adding a new path c–p–q–r–d (three new vertices) is in 𝒯,
5. is closed under taking subgraphs.

Every graph in 𝒯 is ω-forced; 𝒯 contains every cycle C_k with k ≥ 4. The graphs Θ(s, m) of
Proposition 6.3 are also ω-forced, and they are not in 𝒯 when s, m ≥ 2. Every triangle-free graph
with at most six vertices is ω-forced (Fact 7.1). (That finite bipartite graphs are ω-forced
follows from a classical theorem of Erdős and Hajnal [EH66]; see the remark after Lemma 2.3. The
new parts of Theorem C are rules 3 and 4 and Proposition 6.3. Theorem C is contained in Theorem F
below, but its proof does not depend on §9.)

**Corollary D (graphs of chromatic number four; ZFC).** The relation ω₁² → (ω₁·ω, G)² holds for
- the odd wheels W_{2k+1} = K₁ + C_{2k+1} (k ≥ 2), and more generally K̄_s + C_{2k+1};
- the Moser spindle (it is contained in K̄₂ + C₅);
- the Grötzsch graph (contained in K̄₅ + (C₅ ∪ K₁)), and more generally the Mycielskian of every
  ω-forced graph.

The wheels, the graphs K̄_s + C_{2k+1} with s ≥ 1, the Moser spindle and the Grötzsch graph are
K₄-free and have chromatic number 4. To our knowledge no finite graph of chromatic number 4 had
been shown to satisfy the relation in ZFC: the targets of all earlier positive results that we
found are 3-colourable.

**Corollary E (small graphs; ZFC).** Let G be a K₄-free graph with at most seven vertices. If G is
not the complement C̄₇ of the 7-cycle (equivalently the square of C₇, the 4-regular graph on ℤ/7
with i ~ i ± 1, i ± 2), then ω₁² → (ω₁·ω, G)².

Up to isomorphism there are 1, 2, 4, 10, 29, 120, 685 K₄-free graphs on 1, …, 7 vertices, 851 in
all. Of these, 832 have chromatic number at most 3 (Theorem A), 18 of the 19 graphs of chromatic
number 4 are covered by Theorem B, and C̄₇ is the only one we cannot decide.

**Theorem F (ZFC; schedules).** Every finite graph that has a *schedule*, or more generally a
*schedule with sinks*, is ω-forced (Theorems 9.2 and 9.7). A schedule is a sequence in which every
vertex occurs twice, first "created" and later "picked", subject to two conditions on the edges;
in a schedule with sinks the second condition may be replaced by a third one at a vertex that is
created after all its neighbours and picked at once (§9). The graphs with a schedule form a class
that is closed under subgraphs, disjoint unions and one-sums and contains 𝒯 and the graphs
Θ(s, m). It also contains the Petersen graph and the Wagner graph (the Möbius ladder on 8
vertices), which are not in 𝒯, every triangle-free graph with at most 10 vertices, all but two of
the 105 071 triangle-free graphs with 11 vertices, and all but 37 of the 1 262 180 with 12
vertices (Fact 9.4, a computer search). Two of these 37 graphs have a schedule with sinks
(Fact 9.9, which can be checked by hand), and so have all but 1 552 of the 10 193 061
two-connected triangle-free graphs with 13 vertices (Fact 9.10, a computer search).

More generally, every finite graph that has a *schedule with sinks and couplings* is ω-forced
(Theorem 9.14). In such a sequence a vertex may have two open upper neighbours at the moment when
a third one is created, which is forbidden in a schedule with sinks, at the price of a condition
on the order of the picks. Of the 263 036 202 two-connected triangle-free graphs with 14
vertices, 262 914 179 have a schedule with sinks, 758 further ones have a schedule with sinks and
couplings, 121 254 have no orientation of the following kind, and 11 remain (Fact 9.16, a
computer search).

A graph with a schedule with sinks and couplings has an acyclic orientation in which no arc
x → y is accompanied by another directed path from x to y, so that it is a *cover graph* (the
graph of the Hasse diagram of a finite partial order), and in which no two vertices are joined by
three directed paths of length 2 (Propositions 9.3, 9.8 and 9.15).

**Theorem G (CH).** Under CH there is a tight row system (Γ, (V_n)_{n<ω}) with independent rows
such that the orientation of Γ from lower to higher rows has no arc x → y accompanied by another
directed path from x to y, and no two vertices joined by three directed paths of length 2
(Theorem 10.1). Consequently, under CH every finite graph H with ω₁·ω → (ω₁·ω, H)² has such an
orientation; in particular it is a cover graph. More precisely, under CH such a graph H has an
*admissible order*: a linear order of its vertices whose induced orientation has these two
properties and in which, moreover, no out-neighbour c of a vertex u lies between two other
out-neighbours a, b of u and a common out-neighbour of a and b (Proposition 10.6). The order in
which the vertices are created in a schedule with sinks and couplings is admissible.

**Corollary H (the relation on ω₁·ω for graphs with at most 14 vertices).** Assume that ZFC is
consistent. Let H be a graph with at most 14 vertices that is not isomorphic to one of the eleven
graphs with 14 vertices listed in `data/open_14.txt`. Then the following are equivalent:

- (i) ω₁·ω → (ω₁·ω, H)² is a theorem of ZFC;
- (ii) H has an acyclic orientation in which no arc x → y is accompanied by another directed
  path from x to y and no two vertices are joined by three directed paths of length 2 (a *Hasse
  orientation without triple diamond*, §10);
- (iii) H contains none of the following 40 + 153 graphs: the triangle, the Grötzsch graph,
  the Andrásfai graph And(4) (the circulant graph on ℤ/11 with i ~ i ± 1, i ± 4), three graphs
  with 12 vertices, 34 graphs with 13 vertices (`data/minimal_obstructions.txt`) and 153
  graphs with 14 vertices (`data/minimal_obstructions_14.txt`).

If H does not satisfy these conditions, the relation fails under CH and holds under MA(ℵ₁). In
particular the relation is a theorem of ZFC for every triangle-free graph with at most 10
vertices, for all but two of the 105 071 triangle-free graphs with 11 vertices, for all but 35
of the 1 262 180 with 12 vertices and for all but 1 815 of the 20 797 002 with 13 vertices; and
among the 263 036 202 two-connected triangle-free graphs with 14 vertices it is a theorem of ZFC
for 262 914 937, it is not one for 121 254, and 11 are undecided (Theorems 11.1 and 11.2). The
eleven exceptional graphs satisfy (ii) and (iii), and they have an admissible order (Fact 10.7);
we do not know whether they satisfy (i). The implication (i) ⇒ (ii) holds for all finite graphs
(Theorem G), and (ii) ⇔ (iii) for all graphs with at most 14 vertices; (ii) ⇒ (i) rests on
Theorem F and on computer searches, and (ii) ⇔ (iii) on computer searches. We do not know whether
(ii) ⇒ (i) holds for all finite graphs (Question 11.4).

**Corollary I (the relation on ω₁² for small K₄-free graphs; ZFC).** ω₁² → (ω₁·ω, G)² holds for
every finite graph G that has an independent set A such that every block of G − A has a schedule
with sinks and couplings, in particular for every graph with at most 11 vertices in which some
independent set meets all triangles (Corollary 11.3). This settles 2 896 268 of the 3 005 078
K₄-free graphs with at most 10 vertices. The other 108 810 (1, 24, 1 263 and 107 522 graphs with
7, 8, 9 and 10 vertices) remain undecided.

**Remarks.**
1. *Chromatic number three is a threshold.* Theorem A shows that a finite graph for which the
   relation is not provable in ZFC, such as the graph H₀ of [HHKK1], must have chromatic number at
   least 4, while Corollary D shows that chromatic number 4 alone is not an obstruction. This is
   consistent with [HHKK1]. There (Proposition 5.3), a graph constructed under CH is shown to
   contain no copy of the octahedron K₂,₂,₂ with parts {x, p}, {y, z}, {q, w} whose six vertices
   lie in six rows increasing in the order x, y, p, q, z, w; and H₀ (Lemma 6.1) is a K₄-free graph
   every linear ordering of which contains the octahedron in that order. By Theorem A the
   octahedron itself is always present, in another order. And no 3-colourable graph G can play
   the role of H₀: the octahedron has only one 3-colouring up to renaming the colours, so in every
   copy of it in G the two vertices of each part have the same colour, and if G is ordered so that
   its colour classes are consecutive intervals, no copy has the interleaved order x, y, p, q, z, w.
2. *An infinite target.* K_{s,t,ℵ₁} has ℵ₁ vertices, no K₄ and no K_{ℵ₀,ℵ₀}, so Theorem A is also
   a positive instance of the first (infinite) question of Problem 597, which fails in general
   [HHKK1], [Yu3]. It is not the first such instance: K_{n,ℵ₁} is classical ([EH66], see "Prior
   work"), K_{1,t,ℵ₁} is contained in the target of [Yu1], and each of [Yu1]–[Yu3] proves the
   relation for an infinite target that is not contained in any K_{s,t,ℵ₁}.
3. *Limits.* Under CH, ω₁·ω ↛ (ω₁·ω, 3)² (Erdős–Hajnal [EH71, Theorem 1 and Corollary 1], stated
   there under GCH; by a theorem of Larson quoted in [CGW, Fact 1.1], 𝔡 = ℵ₁ suffices), so under CH
   every ω-forced graph is triangle-free; and under CH ω₁² ↛ (ω₁·ω, 4)² [BH87]. Under MA(ℵ₁)
   every finite graph is ω-forced [Ba89]. Triangle-freeness is not the exact limit: by Theorem G
   the Grötzsch graph and And(4), which are triangle-free, are not ω-forced under CH. For the
   relation on ω₁² the Grötzsch graph is nevertheless a positive instance (Corollary D). We do
   not know whether ω₁² → (ω₁·ω, C̄₇)² is a theorem of ZFC (Question 7.4).

## Prior work (what is *not* claimed here)

**Classical results.** We read [EH66], [EH71], [Er87], [Ko25] and [CGW]. We could not consult
[BH87] and [Ba89]; their statements are quoted from [Er87, pp. 223–224], [Ko25, Problem 13],
[CGW, pp. 3–5] and [HHKK1, Theorem 7.1], and they are used only in remarks and in the statements
about MA(ℵ₁) (Proposition 6.1(b), Corollary 10.4, Theorems 11.1 and 11.2 and Corollary H), not in
the proofs of Theorems A–C, F and G or of Corollaries D, E and I. Since these two papers are the
standard sources on partition relations for ω₁·ω and for ω₁², this also limits our claims of
novelty; see the end of this section. Of the literature on cover graphs we read only [LLLT].

- *The triangle and the neighbourhood theorem.* Erdős–Hajnal [EH71, Theorem 5]: ω₁² → (μ, 3)² for
  every μ < ω₁², in particular ω₁² → (ω₁·ω, 3)². The key step is the theorem with conclusion
  (4.3) in [EH71, p. 182]. As it is applied in the proof of Theorem 5 there (Case 1, with
  ζ = 0 and k = 0), it says: *if in a graph on ω₁² every vertex has only countably many
  neighbours in its own row and every neighbourhood has order type less than a fixed μ < ω₁²,
  then there is an independent set of order type ω₁².* (The proof given there rests on a lemma
  on set mappings whose proof is omitted.) Hence, in a graph on ω₁² with
  independent rows and without independent set of type ω₁·ω, **some vertex is adjacent to all
  points of a set of type ω₁·ω**. This is the case s = 1 of our Proposition 4.2.
- *Complete bipartite graphs.* Erdős–Hajnal [EH66, Corollary 5.6]: a graph of colouring number
  greater than ℵ₀, in particular a graph of uncountable chromatic number, contains K_{n,ℵ₁} for
  every finite n. A graph on ω₁² without independent set of type ω₁·ω has uncountable chromatic
  number (if ω₁² were a countable union of independent sets, one of them would be uncountable in
  uncountably many rows). So ω₁² → (ω₁·ω, K_{n,ℵ₁})² is classical. The same theorem gives the
  last sentence of our Lemma 2.2 (see the remark after Lemma 2.3).
- Together, these two results give K_{1,t,ℵ₁} by a short argument: a row without uncountable
  independent subset contains large cliques with uncountably many common neighbours (Lemma 3.1);
  otherwise (4.3) gives a vertex joined to a set of type ω₁·ω, and inside that set [EH66] applies
  (remark after Lemma 2.3). So **the relation for every finite graph that becomes bipartite after
  the deletion of one vertex follows, by a short argument using two standard lemmas (Lemmas 2.3
  and 3.1), from results of 1966–71.** It was stated and proved in [Yu1] (below), along the same
  lines but with direct proofs of the two ingredients.
- Baumgartner–Hajnal [BH87]: ω₁² → (ω₁·ω, 3, 3)² in ZFC, and CH ⇒ ω₁² ↛ (ω₁·ω, 4)².
- For the ordinal ω₁·ω: under GCH, ω₁·ω ↛ (ω₁·ω, 3)² [EH71, Theorem 1 and Corollary 1] (by a
  theorem of Larson quoted in [CGW, Fact 1.1], 𝔡 = ℵ₁ suffices); under MA(ℵ₁),
  ω₁·ω → (ω₁·ω, n)² for every finite n (Baumgartner [Ba89, Theorem 3.5(a)], as quoted in
  [HHKK1, Theorem 7.1] and [CGW, p. 5]).
- A graph of uncountable chromatic number contains all sufficiently long odd cycles
  (Erdős–Hajnal–Shelah, Thomassen; see [Ko25, Problem 46]). How long depends on the graph.
- *The Erdős–Hajnal graph.* The negative relation ω₁·ω ↛ (ω₁·ω, 3)² is proved in [EH71,
  Theorem 1/A] by a transfinite recursion that joins every point of ω × ω₁ to at most one point
  of each higher row, in earlier columns, so as to meet every earlier countable set of a certain
  kind while keeping the chosen points pairwise non-adjacent. The construction of §10 follows
  this recursion and adds two rules to it. The remark after Theorem 10.1 says exactly what is
  taken from [EH71], from [HHKK1, §4] and from [Me]. The introduction of [HHKK1] says that its
  negative construction "uses the nested-interval method" of [BH87] and [CGW]; since we could not
  consult [BH87], we cannot say how much of the recursion of §10 is already there. In [CGW] there
  are two constructions for λ² ↛ (λκ, 4)² (§2 and §4 there). Both are layered recursions, the
  first using a scale and the second an unbounded family of functions and a stick sequence, and
  in both a new point is chosen so as not to be adjacent to certain points chosen before; as far
  as we can see, neither has a rule like (b) or (d) of §10. A rule of almost disjointness like
  (ii′) occurs in [CGW, §3], in a recursion on κ⁺ (see the remark after Theorem 10.1).
- *Cover graphs.* A finite graph is a cover graph if it is the graph of the Hasse diagram of a
  finite partial order; equivalently (Pretzel [Pr85]) if it has an acyclic orientation without
  *dependent* arc, i.e. without an arc whose reversal creates a directed cycle. A graph with a
  triangle is not a cover graph; a graph whose chromatic number is smaller than its girth is one;
  and the Mycielskian of an odd cycle, in particular the Grötzsch graph, is a triangle-free graph
  that is not a cover graph (Lih, Lin and Tong [LLT]); more generally the Mycielskian of a graph
  G is a cover graph if and only if G is bipartite [LLLT, Theorem 8]. We quote these statements
  from [LLLT, §1 and Theorems 1, 7 and 8] and use them only for comparison and in the remark
  after Corollary 10.4: what §10 needs about the Grötzsch graph is verified by computer
  (Fact 10.3).

**Recent work (2026).** None of it is refereed, and most of it was produced with or by AI
systems, as was this note.

- The working report on erdosproblemaday.com/report/597 (P. White and Claude, 27 July 2026) proves
  the relation for finite K₄-free block graphs (all blocks K₂ or K₃), via closure of the relation
  under disjoint unions and one-sums. We quote this closure as Lemma 7.3. The report calls C₄ and
  K₄ − e "the first missing cases".
- The repository `rpinho/erdos-597-books` (R. Pinho, 1–2 December 2026; written with Claude)
  points out that these cases follow from known theorems: C₄ and K₄ − e in two lines from [BH87]
  (in a graph without K₄ − e the triangles are edge-disjoint, so the edges split into two
  triangle-free classes), and the books K_{1,1,m} from [EH71, (4.3)]. It gives Lean proofs of
  the three statements and says explicitly that they are not new mathematics.
- **Yi Yu**, three notes on Zenodo: [Yu1] (1 December 2026), [Yu2] and [Yu3] (3 December 2026).
  According to their abstracts and "Provenance" sections, results and proofs were produced by AI
  models in an automated pipeline, with AI review, no formalization in Lean and no human peer
  review. We read the three notes in the TeX sources deposited on Zenodo. All three are prior to
  this note.
  - [Yu1] proves in ZFC that, if there is no red set of order type ω₁·ω, the blue graph contains
    a vertex joined to all vertices of ℵ₁ disjoint copies of K_{m,ℵ₁} for every m ≥ 1; hence the
    relation for **every finite graph that becomes bipartite after deleting one vertex**. This
    contains the case s = 1 of Theorem A, the infinite graph K_{1,t,ℵ₁} included (the vertex and
    one copy of K_{t,ℵ₁}), and for finite graphs it is equivalent to it. As said above, it also
    follows from [EH66] and [EH71]. (Yu's infinite target is not contained in any K_{s,t,ℵ₁}, and
    K_{2,2,ℵ₁} is not contained in Yu's target; so for s, t ≥ 2 neither infinite statement follows
    from the other by inclusion of the targets.) Step 1 of the proof states and proves
    ω₁·ω → (ω₁·ω, K_{m,ℵ₁})² for every m ≥ 1; this is the last sentence of our Lemma 2.2 for
    s ≥ 1, read through (1.3) (it is classical, see the remark after Lemma 2.3). Step 2 proves
    directly that, under the same hypothesis and when every row has an uncountable independent
    subset, some vertex is adjacent to all points of a set of type ω₁·ω; this is the case s = 1
    of our Proposition 4.2, in the form given in the remark after it (it is classical too:
    [EH71, (4.3)]).
  - [Yu2] proves the relation for a larger graph T⁺ on ℵ₁ vertices, and hence for every finite
    subgraph of T⁺; the finite graph that it states is a seven-vertex one, a pentagon with a
    triangle attached along each of two disjoint edges. T⁺ consists of the target of [Yu1] (a
    vertex x joined to all vertices of ℵ₁ disjoint copies of K_{m,ℵ₁} for every m ≥ 1) and, for
    every m ≥ 1, of ℵ₁ "gadgets", which meet each other and the rest only in x: two disjoint
    cones over copies of K_{m,ℵ₁}, with the two cone vertices joined to x and one edge between
    the sides of size ℵ₁ of the two bases. It is 3-colourable: give x the colour 0, the cone
    vertices the colour 1, the two sides of each copy joined to x the colours 1 and 2, and the
    sides of the two bases of a gadget the colours 0 and 2, the side of size ℵ₁ getting 0 in one
    base and 2 in the other. So for finite graphs [Yu2] too is contained in Theorem A; and T⁺,
    which contains the target of [Yu1], is not contained in any K_{s,t,ℵ₁}. In its discussion
    section [Yu2] says that the general finite K₄-free problem remains open and that its
    argument does not settle K₂,₂,₂.
  - [Yu3] shows in ZFC that the infinite question has a negative answer, and it proves the
    relation for the disjoint union of certain graphs F_α (α < ω₁), which are built from cones
    over an infinite bipartite graph by gluing at single vertices. This union contains the target
    of [Yu1]. Every 2-connected subgraph of it lies in one of the cones [Yu3, Part 4], so its
    finite subgraphs are 3-colourable: for finite graphs [Yu3] too is contained in Theorem A.
    [Yu3] says that the full finite problem remains open and that its positive theorem does not
    yield K₂,₂,₂.
- A. C. Li [Li] (Zenodo, September 2026) concerns an infinite target.
- **Howe, Huffman, Kohlmeyer and Kruer** [HHKK1] (Hexagon preprint dated 12 November 2026;
  acknowledges assistance from ChatGPT): the infinite question fails in ZFC; under CH the relation
  fails for a finite K₄-free graph H₀; under MA(ℵ₁) it holds for every finite graph. The same
  authors [HHKK2] (Hexagon preprint dated 11 November 2026; acknowledges assistance from OpenAI's
  Codex and AI research agents) prove ω₁² → (ω₁·ω, 3, …, 3)² in ZFC for any finite number of
  triangles (Erdős Problem 1171). Both were accepted by the Plasma registry on 22 December 2026,
  on the basis of reviews by AI models and not of human refereeing. The theorem of [HHKK2] has
  also been formalized in Lean 4, with a different final step, by Chan Tin Ping
  (`ChanTinPing/Erdos_1171_Lean`, 19 November 2026); that development contains Lean versions of
  the nested reduction and of the backward-incidence lemma. Our Lean file was written
  independently of it: we did not use or read its code.

  **The method of §§3–4 of this note is taken from §§2–3 of [HHKK2].** Precisely: the terminology
  (slices, stocks, full and small sets) and the facts (1.2) and (4.2) are theirs, and (1.3) is the
  analogue of (1.2) for ω₁·ω; our Lemma 2.1 is their thinning Lemma 2.1 (a classical argument);
  our Lemma 3.2 and Proposition 3.3 extend their Lemmas 2.2 and 2.3 (the reduction to "nested"
  edges) from triangle-free graphs to arbitrary graphs, the triangle-free argument being replaced
  by a clique dichotomy; our Lemma 4.1 is the second assertion of their Lemma 3.1, and our proof
  applies to it directly the recursion that they use for the first assertion; and each step of the
  recursion in the proof of our Proposition 4.2 is an application of the remark that follows their
  Lemma 3.1 (the first step is also classical, [EH71, (4.3)], as said above). In [HHKK2] these
  lemmas feed an argument about monochromatic triangles. What we add is the observation that,
  iterated finitely often and combined with Lemma 2.2, they already give complete tripartite
  graphs, and the graphs K̄_s + H, in ZFC. [HHKK2] does not consider graph targets, and neither
  [HHKK1], [HHKK2] nor [Yu1]–[Yu3] states the relation in ZFC for K₂,₂,₂ or for all finite
  3-colourable graphs (under MA(ℵ₁) it holds for every finite graph, as said above).
- S. Mele [Me] (repository `ssmele/erdos597-baumgartner-independence`, 1–6 December 2026; written
  with Claude) proves in Lean 4 that Baumgartner's statement ω₁² ↛ (ω₁·ω, K_{ℵ₀,ℵ₀})², reported
  without hypothesis in [Er87], is independent of ZFC. According to its README, the CH side
  adapts the graph of [HHKK1, §4]; see the remark after Theorem 10.1.
- The dossier `oneski/left-to-solve-dossiers` on the finite case (20 December 2026) lists "first
  handle three-colourable graphs by seeking three disjoint blue parts" as a proposed follow-up,
  marked unverified and without proof.
- Two further items concern Problem 597 without touching the results of this note. The
  repository `miraleung/formal-conjectures-proofs` (December 2026) contains a Lean 4 proof that
  the *infinite* form of the problem fails in ZFC (the statement `erdos_597` of Formal
  Conjectures). The registry `lefttosolve2/open-math-agents` contains formal *reductions* of the
  finite case: one splits off the case in which G is a clique (the Erdős–Hajnal theorem for the
  triangle), one separates the matchings, for which the relation is proved there, from the other
  graphs, and one reduces the remaining case to K₄-saturated graphs of least order. None of them
  proves the relation for a graph that is not bipartite or a triangle.
- The Lean file starts from the Apache-2.0 formal proof of the Erdős–Hajnal relation in
  `lefttosolve2/open-math-agents` (see `lean/README.md` and `NOTICE` for the exact attribution).

All our proofs are self-contained: they do not depend on the correctness of [HHKK1], [HHKK2] or
[Yu1]–[Yu3], and they do not use (4.3) of [EH71] or [EH66]. (The statements that a relation
*holds under MA(ℵ₁)* are quoted from [Ba89] through [HHKK1] and [CGW], as said above.)

**What is new here, to the best of our knowledge.**
1. Theorem A for s, t ≥ 2: the relation for K_{s,t,ℵ₁} with s, t ≥ 2, in particular for the
   octahedron K₂,₂,₂, and hence for every finite 3-colourable graph; and the Lean formalization of
   the last statement. (For s ≤ 1 or t ≤ 1 see above.)
2. Theorem B for s ≥ 2 and H not bipartite. (For s = 1 it follows from [EH71, (4.3)], Lemma 3.1
   and the definition of ω-forced; for bipartite H it is contained in Theorem A.)
3. Theorem C beyond bipartite graphs: the closure of the ω-forced graphs under one-sums and
   pentagon gluing, the cycles C_k (k ≥ 5 odd) and the graphs Θ(s, m). In other words,
   ω₁·ω → (ω₁·ω, H)² in ZFC for these non-bipartite graphs H.
4. The examples of chromatic number 4 (Corollary D). The odd wheels need only [EH71, (4.3)], Lemma
   3.1 and item 3; K̄_s + C_{2k+1} with s ≥ 2, the Moser spindle and the Grötzsch graph also need
   item 2.
5. The classification up to seven vertices (Corollary E).
6. Theorem F: the notions of a schedule, of a schedule with sinks and of a schedule with sinks
   and couplings, the two lemmas behind the sinks (Lemmas 9.5 and 9.6), and the theorems that
   graphs with such sequences are ω-forced (Theorems 9.2, 9.7 and 9.14). In particular
   ω₁·ω → (ω₁·ω, H)² in ZFC for the Petersen graph, the Wagner graph and every triangle-free
   graph with at most 10 vertices. (Bipartite graphs are classical; 𝒯 and Θ(s, m) are item 3.)
7. Theorem G: under CH, a finite graph H with ω₁·ω → (ω₁·ω, H)² is a cover graph, has a Hasse
   orientation without triple diamond, and has an admissible order. Hence the relation is
   independent of ZFC for the Grötzsch graph and for And(4). To our knowledge these are the first
   triangle-free graphs for which this is shown; for graphs with a triangle it follows from
   [EH71] and [Ba89]. The construction refines those of [EH71] and [HHKK1, §4]; the two added
   rules and the consequences are new.
8. Corollary H: for graphs with at most 14 vertices, with eleven exceptions, the exact list of
   those for which ω₁·ω → (ω₁·ω, H)² is a theorem of ZFC, its description by orientations, and
   the list of the 40 + 153 minimal graphs for which it is not.
9. Corollary I, and the census of the K₄-free graphs with at most 10 vertices.

Theorem A contains, for finite targets, all the positive ZFC results listed above (K₃, block
graphs, C₄, K₄ − e, books, graphs made bipartite by deleting a vertex, the finite subgraphs of the
targets of [Yu2] and of the positive theorem of [Yu3]): these graphs are 3-colourable. We searched
GitHub, the Left to Solve and Plasma registries, Zenodo, Hexagon, arXiv and erdosproblemaday.com
on 25 and 26 December 2026; a negative search is of course not a proof of novelty. One limit of
this search should be stated plainly: [BH87] and [Ba89], the standard sources on partition
relations for ω₁·ω and ω₁², were not available to us, and we cannot exclude that they contain
results on graph targets that overlap with items 3, 6, 7 or 8.

## 1. Set-up

A **row system** is a family 𝒱 = (V_i)_{i∈I} of pairwise disjoint uncountable sets, I infinite.
Fix a graph Γ whose vertex set contains U = ⋃_i V_i. A set A ⊆ U is **large** (for 𝒱) if A ∩ V_i
is uncountable for infinitely many i. The pair (Γ, 𝒱) is **tight** if no large set is independent
in Γ. A **subsystem** of 𝒱 is a family (V'_j)_{j∈J} with J ⊆ I infinite and V'_j ⊆ V_j
uncountable. A set that is large for a subsystem is large for 𝒱, hence:

**(1.1)** every subsystem of a tight system is tight.

𝒱 has **independent rows** if each V_i is independent in Γ. A vertex v is **heavy** to row i if
N(v) ∩ V_i is uncountable; h(v) denotes the set of rows to which v is heavy.

**The grid.** Identify ω₁² with 𝔾 = ω₁ × ω₁ ordered lexicographically; the point (a, α) has *row*
a and *column* α, and R_a = {a} × ω₁. A **slice** is an uncountable subset of one row. A **stock**
is a union S = ⋃_{n<ω} S_n of slices S_n lying in rows a₀ < a₁ < ⋯; the S_n are the *rows of S*.
A stock has order type ω₁·ω (an ω-sum of sets of type ω₁), and a set that is uncountable in
infinitely many rows contains a stock. A graph Γ on a set 𝔾′ ⊆ 𝔾 is **tight** if no stock
contained in 𝔾′ is independent in Γ. The two uses of the word "tight" agree: if Γ is a tight graph
on 𝔾′ and S = ⋃_n S_n ⊆ 𝔾′ is a stock, then (Γ, (S_n)_{n<ω}) is a tight row system, because a set
that is large for (S_n) contains a stock. Since a stock has order type ω₁·ω:

**(1.2)** to prove ω₁² → (ω₁·ω, G)² it suffices to show that every tight graph on 𝔾 contains G
(take for Γ the blue graph: an independent stock is a red set of type ω₁·ω).

In the same way ω₁·ω is identified with ω × ω₁, and a subset of ω × ω₁ has order type ω₁·ω if
and only if it is uncountable in infinitely many rows {n} × ω₁ (if only the rows n ≤ n₀ are
uncountable in A, then A has order type at most ω₁·(n₀+1) + ξ with ξ countable). So:

**(1.3)** ω₁·ω → (ω₁·ω, G)² if and only if Γ contains G whenever (Γ, ({n} × ω₁)_{n<ω}) is a tight
row system.

(These identifications are standard; see [HHKK2, §2] and [HHKK1, Lemma 2.1], from which the
terminology is taken.)

## 2. Three lemmas on row systems

**Lemma 2.1 (selection).** Let (V_n)_{n∈N} be a family of pairwise disjoint uncountable sets with
N countable and non-empty, and let C be a graph on U = ⋃ V_n in which every vertex has only
countably many neighbours in U. Then there is a C-independent set A with |A ∩ V_n| = ℵ₁ for
every n ∈ N.

*Proof.* Every connected component of C[U] is countable, so each V_n meets uncountably many
components. Fix e : ω₁ → N taking every value uncountably often. By recursion on ξ < ω₁ choose a
component K_ξ meeting V_{e(ξ)} and different from all K_η (η < ξ) — possible because only
countably many components have been used — and a point a_ξ ∈ K_ξ ∩ V_{e(ξ)}. The points a_ξ lie in
distinct components, so A = {a_ξ} is independent, and A ∩ V_n ⊇ {a_ξ : e(ξ) = n} is uncountable. ∎

**Lemma 2.2 (complete bipartite graphs).** Let (Γ, (V_n)_{n<ω}) be tight and s ≥ 0. Then there
are n and a set S ⊆ U with |S| = s such that V_n ∩ ⋂_{x∈S} N(x) is uncountable. In particular Γ[U]
contains K_{s,ℵ₁}, hence every finite bipartite graph.

*Proof.* For s = 0 take S = ∅. Let s ≥ 1 and suppose the statement fails. For each n let j(n) be
the largest j for which some j-element S ⊆ U has V_n ∩ ⋂_{x∈S} N(x) uncountable. This is well
defined and j(n) < s: j = 0 works with S = ∅, and if a set S works then so does every subset of S,
so by assumption no set with s or more elements works. Fix a set S_n with j(n) elements that works
and put V'_n = V_n ∩ ⋂_{x∈S_n} N(x). If w ∈ U ∖ S_n, then N(w) ∩ V'_n is countable: otherwise S_n
∪ {w} would have j(n)+1 elements and uncountable common neighbourhood in V_n, contradicting the
maximality of j(n). Let X = ⋃_n S_n (countable) and V''_n = V'_n ∖ X. Every w ∈ ⋃_n V''_n is
outside every S_n, so it has countably many neighbours in each V''_n. By Lemma 2.1 there is an
independent set meeting every V''_n in an uncountable set, contradicting tightness. ∎

**Lemma 2.3 (free sets for finite set mappings; a standard argument).** Let (V_n)_{n∈N} be a row
system with countably many rows (N countably infinite), U = ⋃V_n, and let F assign to each v ∈ U a
finite set F(v) with v ∉ F(v) (F(v) need not be contained in U). Then there are uncountable
Z_n ⊆ V_n (n ∈ N) such that F(v) ∩ Z = ∅ for every v ∈ Z := ⋃_n Z_n.

*Proof.* Fix n. There are k and an uncountable set of v ∈ V_n with |F(v)| = k. Among these choose
a finite set r_n of maximal size such that Y_n := {v ∈ V_n : |F(v)| = k, r_n ⊆ F(v)} is
uncountable. By maximality, every u ∉ r_n belongs to F(v) for only countably many v ∈ Y_n. Let
R = ⋃_n r_n (countable) and Y'_n = Y_n ∖ R. On ⋃_n Y'_n let C be the graph with v ~ u iff
u ∈ F(v) or v ∈ F(u). A vertex v has finitely many neighbours of the first kind, and countably
many of the second kind because v ∉ R. Lemma 2.1 gives a C-independent Z with Z ∩ Y'_n
uncountable for all n. ∎

**Remark (the last sentence of Lemma 2.2 is classical).** It also follows from a theorem of Erdős
and Hajnal [EH66, Corollary 5.6]: *a graph of colouring number greater than ℵ₀ contains K_{i,ℵ₁}
for every finite i.* (The colouring number is at most ℵ₀ if and only if the vertex set has a
well-ordering in which every vertex has only finitely many smaller neighbours.) Indeed, if (Γ,
(V_n)_{n<ω}) is tight, then Γ[U] has colouring number greater than ℵ₀: otherwise take such a
well-ordering, let F(v) be the set of smaller neighbours of v, and apply Lemma 2.3; the set Z is
large, and it is independent because of two adjacent vertices the smaller one belongs to F of the
larger one. One cannot argue with the chromatic number here: the complete ω-partite graph with
uncountable parts is a tight row system of chromatic number ℵ₀. We keep the direct proof of Lemma
2.2 because it is short, gives the form we use (the common neighbours in one row), and is the one
that is formalized (§8).

## 3. Cliques, ascending and descending edges

This section adapts the "reduction to nested edges" of [HHKK2, Lemmas 2.2 and 2.3] to graphs that
may contain triangles. Lemma 3.1 is a finite form of the Dushnik–Miller argument.

**Lemma 3.1 (cliques in sets without large independent subsets).** Let Γ be a graph, n ≥ 0, and
D an uncountable set of vertices that contains no uncountable independent set. Then D contains a
clique K with |K| = n such that uncountably many vertices of D are adjacent to all vertices of K.

*Proof.* Induction on n; for n = 0 take K = ∅. Let n ≥ 1. Some v ∈ D has uncountably many
neighbours in D: otherwise every component of Γ[D] is countable, and one vertex from each of
uncountably many components forms an uncountable independent set. The set D′ = N(v) ∩ D is
uncountable and contains no uncountable independent set, so by induction it contains a clique K′
with |K′| = n − 1 and uncountably many common neighbours in D′. Put K = K′ ∪ {v}. ∎

Let x = (a, α) and y = (b, β) be points of 𝔾 in different rows, a < b. The pair {x, y} is
**descending** if β < α and **ascending** if α ≤ β. As every ordinal below ω₁ is countable:

**(3.1)** if a < b and y ∈ R_b, only countably many x ∈ R_a form an ascending pair with y; if
a < b and x ∈ R_a, only countably many y ∈ R_b form a descending pair with x.

**Lemma 3.2 (stocks with ascending edges).** Let Γ be a graph on a subset of 𝔾 and let
S = ⋃_n S_n be a stock such that (i) every S_n is independent, (ii) every edge of Γ[S] is an
ascending pair, and (iii) no stock contained in S is independent. Then for every n ≥ 0, Γ[S]
contains a clique K with |K| = n and S contains a stock S′ all of whose vertices are adjacent to
all vertices of K.

*Proof.* Induction on n; for n = 0 take K = ∅ and S′ = S. Let n ≥ 1. For x ∈ S let M(x) be the
set of m < ω such that N(x) ∩ S_m is uncountable.

*Claim: M(x) is infinite for some x ∈ S.* Suppose every M(x) is finite. As ω has only countably
many finite subsets, for each m there are a finite set M_m and an uncountable S′_m ⊆ S_m with
M(x) = M_m for all x ∈ S′_m. Choose m₀ < m₁ < ⋯ such that m_j ∉ M_{m_i} for all i < j (at each
step finitely many indices are excluded). Let i < j. A vertex x ∈ S′_{m_i} has only countably many
neighbours in S_{m_j}, because m_j ∉ M(x). A vertex y ∈ S′_{m_j} has only countably many neighbours
in S_{m_i}: they form ascending pairs with y, and S_{m_i} lies in an earlier row, so (3.1)
applies. By (i), every vertex of T = ⋃_i S′_{m_i} has only countably many neighbours in T. By
Lemma 2.1, T contains an independent set that is uncountable in every S′_{m_i}; it is a stock
contained in S, contradicting (iii).

Take x with M(x) infinite and let S¹ = ⋃_{m∈M(x)} (N(x) ∩ S_m). This is a stock contained in
S ∩ N(x), and it satisfies (i)–(iii). By induction Γ[S¹] contains a clique K′ with |K′| = n − 1
and a stock S′ ⊆ S¹ joined to K′. Put K = K′ ∪ {x}; x is adjacent to all of S¹ ⊇ K′ ∪ S′. ∎

**Proposition 3.3 (reduction to descending edges).** Let Γ be a tight graph on 𝔾 and n ≥ 0. Then
at least one of the following holds.
(a) Γ has a clique K with |K| = n such that uncountably many vertices are adjacent to all
vertices of K.
(b) There are uncountable sets I_a ⊆ R_a (a < ω₁) such that, with 𝔾′ = ⋃_a I_a, the graph Γ↓ on
𝔾′ whose edges are the edges of Γ[𝔾′] that are descending pairs is tight.

*Proof.* If some row R_a contains no uncountable independent set, Lemma 3.1 with D = R_a gives
(a). Otherwise choose for every a an uncountable independent set I_a ⊆ R_a and define 𝔾′ and Γ↓ as
in (b). Suppose Γ↓ is not tight, and let S ⊆ 𝔾′ be a stock that is independent in Γ↓. The rows of
S are independent in Γ, being subsets of the sets I_a. Hence every edge of Γ[S] joins two
different rows; it is not descending (S is independent in Γ↓), so it is ascending. No stock
contained in S is independent in Γ, as Γ is tight. So Lemma 3.2 applies to Γ and S and gives a
clique K with |K| = n and a stock, in particular uncountably many vertices, joined to K: this
is (a). ∎

## 4. Descending graphs

Throughout this section 𝔾′ = ⋃_a I_a with I_a ⊆ R_a uncountable for every a < ω₁, and Δ is a
tight graph on 𝔾′ **all of whose edges are descending pairs**. In particular the rows are
independent in Δ, and by (3.1):

**(4.1)** every vertex of Δ has only countably many neighbours in each later row.

A set X ⊆ 𝔾′ is **full** if X ∩ R_a is uncountable for uncountably many a, and **small**
otherwise (terminology of [HHKK2], as is (4.2)).

**(4.2)** A countable union of small sets is small. [For each of the sets, only countably many
rows meet it in an uncountable set; a row outside the union of these countably many countable
sets of rows meets every one of the sets, hence their union, in a countable set.] Consequently, if
X is full, Z is small and c < ω₁, then the set of points of X ∖ Z in rows above c is full.

For a slice U in row a and a set X ⊆ 𝔾′ let

> E_X(U) = { y ∈ X : y lies in a row b > a and N(y) ∩ U is countable }.

**Lemma 4.1.** There is a full set X ⊆ 𝔾′ such that E_X(U) is small for every slice U ⊆ X.

*Proof.* Suppose not: every full X contains a slice U with E_X(U) full. Starting with X₀ = 𝔾′
(which is full), choose recursively a slice U_n ⊆ X_n with E_{X_n}(U_n) full, and put
X_{n+1} = E_{X_n}(U_n). Then X₀ ⊇ X₁ ⊇ ⋯. All points of X_{n+1} lie in rows above the row of U_n,
and U_{n+1} ⊆ X_{n+1}, so the rows of U₀, U₁, … are strictly increasing. Let m < n. Every
y ∈ U_n belongs to X_n ⊆ X_{m+1} = E_{X_m}(U_m), so y has only countably many neighbours in U_m.
Every x ∈ U_m has only countably many neighbours in U_n, by (4.1). Rows are independent. Hence in
T = ⋃_n U_n every vertex has only countably many neighbours, and by Lemma 2.1 there is an
independent set uncountable in every U_n: an independent stock, contradicting the tightness
of Δ. ∎

(Lemma 4.1 is the second assertion of Lemma 3.1 of [HHKK2], stated there for "nested" colourings
with several colours. Their proof establishes a first property of X by a recursion of this kind
and then derives the second assertion by thinning; we apply the recursion directly to the second
assertion. Each step of the recursion in the next proof is an application of the remark that
follows that lemma in [HHKK2]: for any countable family of slices of X, all points of X above
them, outside a small set, have uncountably many neighbours in each slice. What is added here is
the observation that the step can be iterated, which produces the first part of a complete
tripartite graph.)

**Proposition 4.2 (common neighbourhoods).** For every s ≥ 0 there are distinct vertices
y₁, …, y_s of Δ and a stock S ⊆ 𝔾′ such that every vertex of S is adjacent to all of y₁, …, y_s.

*Proof.* Let X be as in Lemma 4.1. Choose rows a₀ < a₁ < ⋯ in which X is uncountable, put
U_n⁰ = X ∩ R_{a_n} and c = sup_n a_n < ω₁. By recursion on i ≤ s we find distinct points
y₁, …, y_i ∈ X in rows above c and slices U_n^i ⊆ U_n⁰ (n < ω) such that every point of every
U_n^i is adjacent to y₁, …, y_i. Suppose this is done for some i < s. The set
Z = ⋃_n E_X(U_n^i) is small by Lemma 4.1 and (4.2), so the set of points of X ∖ Z in rows above c
is full; choose y_{i+1} in it, different from y₁, …, y_i. For each n the point y_{i+1} ∈ X lies in
a row above a_n and is not in E_X(U_n^i), so U_n^{i+1} := N(y_{i+1}) ∩ U_n^i is uncountable. Finally
let S = ⋃_n U_n^s. ∎

**Remark (the case s = 1 is classical).** For s = 1 the proposition says that some vertex is
adjacent to all points of a stock. For every tight graph Γ on 𝔾′ with independent rows, not only
for descending ones, this follows from the theorem (4.3) of Erdős and Hajnal quoted in "Prior
work": 𝔾′ has order type ω₁², and if every neighbourhood had order type less than ω₁·ω, then (4.3)
with μ = ω₁·ω would give an independent set of type ω₁², which contains a stock. So some
neighbourhood has type at least ω₁·ω; it is then uncountable in infinitely many rows [HHKK2, §2]
and contains a stock. (Step 2 of the proof in [Yu1] proves this statement directly, without
(4.3).) This is the key step of the Erdős–Hajnal proof of ω₁² → (ω₁·ω, 3)², which the case s = 1
together with Proposition 3.3 for n = 3 reproves: either there is a triangle, or some vertex is
joined to a stock, and the stock is not independent. By the same token, for s = 1 Theorem A
follows from (4.3), Lemma 3.1 (for the case that some row has no uncountable independent subset)
and Lemma 2.2, and Theorem B follows from (4.3), Lemma 3.1 and the definition of ω-forced. What is
added is the observation that the step can be iterated: s vertices with a *common* stock of
neighbours. This is where the descending edges are used, through (4.1) and the sets E_X(U).

## 5. Proof of Theorems A and B

**Proof of Theorem A.** By (1.2) let Γ be a tight graph on 𝔾, and apply Proposition 3.3 with
n = s + t. In case (a), Γ has a clique K with s + t vertices and uncountably many common
neighbours; splitting K into sets of s and t vertices gives K_{s,t,ℵ₁}. In case (b), let
Δ = Γ↓ on 𝔾′ and take y₁, …, y_s and S = ⋃_n S_n from Proposition 4.2. The row system (S_n)_{n<ω}
is tight for Δ, so by Lemma 2.2 there are n and a set T ⊆ S with |T| = t such that
C = S_n ∩ ⋂_{x∈T} N(x) is uncountable. The sets {y₁, …, y_s}, T and C are pairwise disjoint (the
y_i are adjacent to all of S ⊇ T ∪ C, and T is joined to C) and every two vertices from different
sets are adjacent in Δ ⊆ Γ. So Γ contains K_{s,t,ℵ₁}.
Finally, a graph G with n vertices and χ(G) ≤ 3 is a subgraph of K_{n,n,n} ⊆ K_{n,n,ℵ₁}. ∎

**Proof of Theorem B.** Let H be ω-forced with h vertices, and let Γ be a tight graph on 𝔾. Apply
Proposition 3.3 with n = s + h. In case (a) Γ contains K_{s+h} ⊇ K̄_s + H. In case (b) take
y₁, …, y_s and S = ⋃_n S_n from Proposition 4.2 for Δ = Γ↓. The row system (S_n)_{n<ω} is tight
for Δ and has independent rows, so Δ[S] contains H; together with y₁, …, y_s this is a copy of
K̄_s + H in Γ. For the second formulation note that a graph G with an independent set A is a
subgraph of K̄_{|A|} + (G − A), and that the relation for a graph implies it for its subgraphs. ∎

## 6. ω-forced graphs

**Definition.** A finite graph H is **ω-forced** if for every tight row system (Γ, (V_n)_{n<ω})
with independent rows, Γ[⋃V_n] contains H. (The index set may be any countably infinite set:
re-index it by ω. In particular an ω-forced graph is contained in Γ[⋃𝒮] for every subsystem 𝒮,
with countably many rows, of a tight system with independent rows, by (1.1).)

**Proposition 6.1.** (a) A finite graph H is ω-forced if and only if ω₁·ω → (ω₁·ω, H)².
(b) Under MA(ℵ₁) every finite graph is ω-forced; under CH every ω-forced graph is triangle-free.

*Proof.* (a) Let H be ω-forced with h vertices and, by (1.3), let (Γ, ({n} × ω₁)_{n<ω}) be tight.
If some row contains no uncountable independent set, Lemma 3.1 gives a clique with h vertices,
which contains H. Otherwise choose an uncountable independent subset of every row; by (1.1) this
is a tight system with independent rows, so Γ contains H. Conversely, assume the relation and let
(Γ, (V_n)_{n<ω}) be tight with independent rows. Choose V′_n ⊆ V_n of cardinality ℵ₁; the system
(V′_n) is tight by (1.1). A bijection of ⋃V′_n with ω × ω₁ mapping V′_n onto {n} × ω₁ and (1.3)
give a copy of H in Γ.
(b) By (a) and the two statements about ω₁·ω quoted in "Prior work": MA(ℵ₁) gives
ω₁·ω → (ω₁·ω, n)² for every n [Ba89], and every finite graph is a subgraph of some K_n; CH gives
ω₁·ω ↛ (ω₁·ω, 3)² ([EH71] under GCH; [CGW, Fact 1.1] under 𝔡 = ℵ₁, which follows from CH; a
self-contained proof under CH is Theorem 10.1), and the class of ω-forced graphs is closed under
subgraphs. ∎

**Theorem 6.2.** Every graph in 𝒯 is ω-forced.

It suffices to show that the class of ω-forced graphs has properties 1–5 of the definition of 𝒯.
Property 5 is trivial. Property 1 is Lemma 2.2 (there S ⊆ U and the common neighbours lie in
V_n ⊆ U, so the copy of K_{s,ℵ₁} is inside Γ[U]); it is classical, by the remark after Lemma 2.3.
Property 2: embed H₁, delete its finitely many
vertices from the rows (the system stays tight with independent rows), embed H₂.

**Property 3 (one-sums).** Let H₁, H₂ be ω-forced, v₁ ∈ H₁, v₂ ∈ H₂, and let (Γ, (V_n)) be tight
with independent rows. Let R be the set of x ∈ U such that x = φ(v₁) for some embedding
φ : H₁ → Γ[U]; for x ∈ R fix such a φ_x and let F(x) = φ_x(V(H₁)) ∖ {x}. The set
M = {n : V_n ∖ R uncountable} is finite: otherwise (V_n ∖ R)_{n∈M} is a tight subsystem with
independent rows, so it contains a copy of H₁, whose v₁-vertex lies in R — a contradiction.
Apply Lemma 2.3 to the rows V_n ∩ R (n ∉ M) and F: we get uncountable Z_n ⊆ V_n ∩ R with
F(x) ∩ Z = ∅ for all x ∈ Z = ⋃Z_n. The subsystem (Z_n) is tight with independent rows, so there is
an embedding ψ : H₂ → Γ[Z]. Let x = ψ(v₂). Then φ_x(H₁) ∩ ψ(H₂) = {x}, and φ_x ∪ ψ embeds the
one-sum of H₁ and H₂ at v₁ = v₂. ∎

(Property 3 is the analogue for ω₁·ω of Lemma 7.3 below, which is due to White and Claude; the
proof here uses Lemma 2.3 and is different from theirs.)

**Property 4 (pentagon gluing).** Let H be ω-forced, cd ∈ E(H), and let (Γ, (V_n)) be tight with
independent rows.

*Case α: some vertex v ∈ U has h(v) infinite.* Then (N(v) ∩ V_n)_{n∈h(v)} is a tight subsystem
with independent rows, contained in N(v). Let H′ be H with one pendant edge cp′ at c and one pendant
edge dr′ at d; H′ is ω-forced by properties 1 and 3. Embed H′ in the subsystem. Then
c–p′–v–r′–d is the required new path (v is adjacent to p′ and r′, and v is not in the image).

*Case β: h(v) is finite for every v ∈ U.* We prove three claims.

*Claim 1 (tower).* There are an infinite J ⊆ ω and uncountable T_n ⊆ V_n (n ∈ J) such that for all
m < n in J every x ∈ T_n is heavy to V_m.

Since h takes countably many values, choose for every n an uncountable T_n ⊆ V_n and a finite
r_n ⊆ ω with h(x) = r_n for all x ∈ T_n. First, for every infinite K ⊆ ω there is k ∈ K with
{n ∈ K : k ∈ r_n} infinite. Otherwise, in the digraph on K with arrows n → k for k ∈ r_n, every
in-degree and every out-degree is finite, so there is an infinite K′ ⊆ K with no arrow between
distinct elements. Then for distinct m, n ∈ K′ every x ∈ T_n has countably many neighbours in
V_m ⊇ T_m, and none in T_n; Lemma 2.1 gives an independent set uncountable in every T_n (n ∈ K′),
contradicting tightness. Now define k₀ < k₁ < … and infinite sets ω = K₋₁ ⊇ K₀ ⊇ K₁ ⊇ … by
choosing k_i ∈ K_{i−1} with K_i := {n ∈ K_{i−1} : n > k_i, k_i ∈ r_n} infinite. For i < j we have
k_j ∈ K_i, so k_i ∈ r_{k_j} = h(x) for every x ∈ T_{k_j}. Take J = {k_i}.

*Claim 2.* Some z ∈ ⋃_{n∈J} T_n has a neighbour in T_n for infinitely many n ∈ J.

Otherwise ρ(z) = {n ∈ J : N(z) ∩ T_n ≠ ∅} is finite for all such z. Choose uncountable
T′_n ⊆ T_n and finite ρ_n with ρ(z) = ρ_n on T′_n, and then j₀ < j₁ < … in J with
j_{i+1} > max(ρ_{j₀} ∪ … ∪ ρ_{j_i}). For i < i′ no vertex of T′_{j_i} has a neighbour in
T_{j_{i′}} ⊇ T′_{j_{i′}}. As rows are independent, ⋃_i T′_{j_i} is a large independent set — a
contradiction.

*Claim 3 (handles).* There are a vertex z, distinct neighbours x₀, x₁, … of z, rows
l₀ < l₁ < … and uncountable sets Q_t ⊆ V_{l_t} ∩ N(x_t), none containing z or any x_i.

Take z from Claim 2 with neighbours y_i ∈ T_{n_i}, n₀ < n₁ < … in J. Put x_t = y_{t+1}, l_t = n_t
and Q_t = (N(y_{t+1}) ∩ V_{n_t}) ∖ {z, y₀, y₁, …}; this is uncountable by Claim 1 since
n_t < n_{t+1}.

Now (Q_t)_{t<ω} is a tight subsystem with independent rows, so there is an embedding
φ : H → Γ[⋃Q_t]. Let φ(c) ∈ Q_t and φ(d) ∈ Q_{t′}. Since φ(c) and φ(d) are adjacent and rows are
independent, t ≠ t′, so x_t ≠ x_{t′}. Then φ(c)–x_t–z–x_{t′}–φ(d) is a path of length 4 whose
inner vertices are outside φ(H). ∎

**Proposition 6.3 (ω-forced graphs outside 𝒯).** For s ≥ 2 and m ≥ 1 let Θ(s, m) be the complete
bipartite graph K_{s,m} with sides P (|P| = s) and C (|C| = m), together with a path a–u–w–b of
length 3 joining two vertices a, b ∈ P through two new vertices u, w. (Θ(2, m) is the theta graph
formed by m paths of length 2 and one path of length 3 between a and b; Θ(2, 1) = C₅.) Then
(a) Θ(s, m) is ω-forced;
(b) Θ(s, m) ∉ 𝒯 when s, m ≥ 2.

*Proof.* (a) Let (Γ, (V_n)) be tight with independent rows.
*Case α: some v ∈ U has h(v) infinite.* The graph Θ(s, m) − a is bipartite (it is K_{s−1,m} with
a pendant path b–w–u), hence ω-forced, so it embeds into the tight subsystem
(N(v) ∩ V_n)_{n∈h(v)}. With v in the role of a this gives Θ(s, m), since v is adjacent to every
vertex of the copy.
*Case β: h(v) is finite for every v.* Take z, x_t, Q_t as in Claim 3 of the proof of Property 4.
Apply Lemma 2.2 to the tight system (Γ, (Q_t)_{t<ω}) with s − 1 in place of s: there are t and
S ⊆ ⋃_i Q_i with |S| = s − 1 such that D = Q_t ∩ ⋂_{y∈S} N(y) is uncountable. Fix p ∈ S (S ≠ ∅
as s ≥ 2), say p ∈ Q_{t′}; then t′ ≠ t, because p has neighbours in Q_t and rows are independent.
Choose distinct c₁, …, c_m ∈ D. The sets P = S ∪ {x_t} and C = {c₁, …, c_m} span a K_{s,m}
(x_t is adjacent to all of Q_t), and x_t–z–x_{t′}–p is a path of length 3 between two vertices of
P whose inner vertices z, x_{t′} lie outside ⋃_i Q_i ⊇ S ∪ C. So Γ[U] contains Θ(s, m).

(b) Call a graph *thin* if it has a path p–q–r all three of whose vertices have degree 2 in the
graph. We claim that every 2-connected non-bipartite subgraph X of a graph G ∈ 𝒯 is thin; the
proof is by induction on the construction of G. If G is bipartite there is nothing to prove. If G
is a disjoint union or a one-sum, X lies in one of the two parts. If G is a subgraph of G′ ∈ 𝒯,
then X ⊆ G′. Finally let G be obtained from G₀ ∈ 𝒯 by adding the path c–p–q–r–d. If X avoids
p, q, r, then X ⊆ G₀. Otherwise, since X has minimum degree at least 2 and p, q, r have degree 2
in G, X contains p, q, r with all their edges and they have degree 2 in X; so X is thin.
For s, m ≥ 2 the graph Θ(s, m) is 2-connected and contains the 5-cycle a–u–w–b–c–a (c ∈ C), but
it is not thin: its vertices of degree 2 are u, w, the vertices of C if s = 2, and the vertices
of P ∖ {a, b} if m = 2, and none of them has two neighbours of degree 2 (u and w have the
neighbours a and b, of degree m + 1 ≥ 3; a vertex of C is adjacent to a and b; a vertex of
P ∖ {a, b} exists only if s ≥ 3, and then its neighbours, in C, have degree s ≥ 3). ∎

**6.4. Cycles.** Even cycles are bipartite. C₅ is K₂ with a pentagon glued on its edge. For
j ≥ 3, glue a pentagon on an edge cd of C_{2j−2}: the path of length 2j−3 from c to d inside the
cycle together with the new path of length 4 is a cycle of length 2j+1, a subgraph of the glued
graph. Hence every C_k (k ≥ 4) is in 𝒯 by rules 1, 4 and 5. Every graph in 𝒯 is triangle-free
(each of the five rules preserves triangle-freeness: the three new vertices of rule 4 have
degree 2 and their neighbours are non-adjacent).

For comparison: a graph of uncountable chromatic number contains all odd cycles from some length
on (Erdős–Hajnal–Shelah, Thomassen; see "Prior work"), but that length depends on the graph, and
a tight row system with countably many rows may have countable chromatic number (remark after
Lemma 2.3). What 6.4 gives is every odd cycle of length at least 5 in every tight row system with
independent rows. For the relation on ω₁² the odd cycles are not new: C_{2k+1} minus a vertex is
bipartite.

**6.5. Beyond 𝒯.** The class 𝒯 does not contain all ω-forced graphs (Proposition 6.3). Nor does
it contain the Petersen graph or the Wagner graph: being 3-regular, 2-connected and non-bipartite
they are not thin. Section 9 gives two larger classes of ω-forced graphs: the graphs with a
schedule, which include 𝒯, the graphs Θ(s, m), these two graphs and every triangle-free graph
with at most 10 vertices; and the graphs with a schedule with sinks. By Proposition 6.1(b) an
ω-forced graph must be triangle-free under CH; but it cannot be proved in ZFC that every finite
triangle-free graph is ω-forced (if ZFC is consistent): under CH the Grötzsch graph is not (§10).
For graphs with at most 13 vertices the graphs with a schedule with sinks are all the graphs that
can be proved in ZFC to be ω-forced (Theorem 11.1).

## 7. Examples and graphs with at most seven vertices

**Proof of Corollary D.** C_{2k+1} ∈ 𝒯 for k ≥ 2 (6.4), so Theorem B gives K̄_s + C_{2k+1}. The
Moser spindle consists of a vertex a, two triangles abc and aef, two further vertices d ~ b, c and
g ~ e, f, and the edge dg. The set A = {b, e} is independent, and the remaining vertices form the
5-cycle a–c–d–g–f–a. The Mycielskian M(H) of a graph H on {u₁, …, u_k} has the additional
vertices v₁, …, v_k, w, where v_i is joined to the neighbours of u_i in H and w to all v_i. The set
A = {v₁, …, v_k} is independent and M(H) − A is H plus the isolated vertex w, which is ω-forced
if H is (property 2). The Grötzsch graph is M(C₅). ∎

**Fact 7.1.** Every triangle-free graph with at most six vertices is ω-forced.
[If it is not bipartite, a shortest odd cycle has length 5, because there are no triangles and at
most six vertices; write it c₀c₁c₂c₃c₄. It has no chord, since a chord would close a triangle. If
there are only five vertices, the graph is C₅ ∈ 𝒯. If there is a sixth
vertex v, its neighbours on the cycle are pairwise non-adjacent: none, one, or two vertices
c_i, c_{i+2}. In the first two cases the graph is C₅ plus an isolated vertex or a pendant edge,
which is in 𝒯 by rules 2 and 3. In the last case it is Θ(2, 2): the sides are P = {c_i, c_{i+2}}
and C = {c_{i+1}, v}, and c_i–c_{i+4}–c_{i+3}–c_{i+2} is the path of length 3. Proposition 6.3(a)
applies.] (By a computer search the same holds for ten vertices: Fact 9.4.)

**Proof of Corollary E.** A computer enumeration (`scripts/seven_vertices.py`, a few seconds)
shows that every K₄-free graph G with at most seven vertices, other than C̄₇, has an independent
set A (possibly empty) that meets all triangles of G. Fix such a set; if G has seven vertices and
A is empty, so that G is triangle-free, replace A by a single vertex. Then G − A is triangle-free
and has at most six vertices, hence it is ω-forced by Fact 7.1, and the second formulation of
Theorem B gives the relation for G. (If A is empty, this is Theorem B with s = 0.) ∎

The same script confirms the counts given after Corollary E: 851 graphs, of which 832 are
3-colourable and 19 have chromatic number 4, one on six vertices and 18 on seven vertices, among
them C̄₇. The script prints the graph on six vertices and checks that it is the wheel W₅.

*Why C̄₇ is not covered.* In C̄₇ = C₇² every independent set has at most two vertices (i, i + 3),
and the triangle {i + 4, i + 5, i + 6} avoids it. So for every independent set A the graph
C̄₇ − A contains a triangle. A graph with a triangle is not ω-forced under CH (Remark 3), so (if
ZFC is consistent) it cannot be proved ω-forced in ZFC, and Theorem B cannot be used for C̄₇ in
ZFC. (Under MA(ℵ₁)
every finite graph is ω-forced and the relation holds for every finite graph.)

**7.2. Closure properties.** The class of finite graphs G for which ω₁² → (ω₁·ω, G)² is a
theorem of ZFC is closed under subgraphs and, by the working report quoted in "Prior work", under
disjoint unions and one-sums:

**Lemma 7.3 (White and Claude, 2026).** If ω₁² → (ω₁·ω, G₁)² and ω₁² → (ω₁·ω, G₂)², then the same
holds for the disjoint union of G₁ and G₂ and for every one-sum of G₁ and G₂.

A self-contained proof is given in the Appendix. So the relation holds for every graph whose
blocks are covered by Theorems A and B. This gives graphs to which Theorem B cannot be applied
directly in ZFC (if ZFC is consistent), in the sense just explained: for instance the one-sum of two wheels W₅ in which
the hub of the first is identified with a rim vertex of the second (11 vertices; an independent
set meeting all triangles would have to contain both hubs, which are adjacent, so G − A contains
a triangle for every independent set A).

**Question 7.4.** Is ω₁² → (ω₁·ω, C̄₇)² a theorem of ZFC? It is the only K₄-free graph with at
most seven vertices for which we do not know the answer. For graphs with 8, 9 and 10 vertices
see §11.

## 8. What is formalized

`lean/Erdos597ThreeColourable.lean` is a single Lean 4 file. It is checked against Formal
Conjectures at commit `39b095d957d78a0c37d5259900d3855e7f352563` (toolchain
`leanprover/lean4:v4.36.0`, with the Mathlib version pinned by that commit), from which it uses
only the definition `OrdinalGraphRamsey`. It proves, with no `sorry` and with the axioms
`propext`, `Classical.choice`, `Quot.sound` only:

- `ThreeCol597.erdos_597_finite_of_colorable_three` :
  `∀ (W : Type) [Fintype W] (G : SimpleGraph W), G.Colorable 3 → OrdinalGraphRamsey ((ω_ 1) ^ (2 : ℕ)) ((ω_ 1) * ω) G`.
  This is the Formal Conjectures statement `Erdos597.erdos_597.variants.finite` with the
  hypothesis `G.CliqueFree 4` replaced by the stronger hypothesis `G.Colorable 3`; it is the
  finite part of Theorem A.
- `ThreeCol597.erdos_597_finite_of_apex_bipartite` and
  `ThreeCol597.erdos_597_finite_of_card_le_five` : two corollaries, the second being the Formal
  Conjectures statement with the extra hypothesis `Fintype.card W ≤ 5` (it uses the purely finite
  lemma `exists_apex_of_card_le_five`: a K₄-free graph on at most five vertices has a vertex whose
  deletion leaves a bipartite graph).

**Correspondence.** The formal proof follows §§1–5: `red_of_pattern` is (1.2), `sparse_in` is
Lemma 2.1, `max_heavy` and `heavy_or_pat` are Lemma 2.2, `row_clique` is Lemma 3.1,
`stock_sparse` and `stock_clique` are Lemma 3.2, `reduction` is Proposition 3.3, `lemmaAB` is
Lemma 4.1, `tops` is Proposition 4.2, and `core`, `tri_or_pattern` are the proof of Theorem A.

**Differences between the formal proof and the written one** (the same list is in
`lean/README.md`).
1. The formal proof produces K_{N,N,N} for every N (the predicate `HasTri`), not K_{s,t,ℵ₁}.
2. Accordingly, case (a) of Proposition 3.3 is simply "there is a clique with 3N vertices"
   (`HasClique`, `clique_tri`), and `stock_clique` returns the clique only, not a stock joined
   to it.
3. Instead of independent subsets of the rows, the formal proof uses subsets in which every
   vertex has countably many neighbours in its own row (`row_clique` gives such a subset or a
   clique). In `reduction` these subsets are given by strictly increasing enumerations
   `e i : ω₁ → ω₁`, and the descending graph is transported to the grid along them.
4. `stock_sparse` and `stock_clique` assume "countably many neighbours in each earlier row"
   (`hback`) instead of "every edge is an ascending pair". This is what (3.1) provides, and it is
   all that the proof of Lemma 3.2 uses.
5. `lemmaAB` and `core` assume "no edges inside a row and countably many neighbours in every
   later row" (`hrow`, `hfwd`) instead of "all edges are descending". This is what (4.1)
   provides, and it is all that §4 uses.
6. In `core`, Lemma 2.2 (`heavy_or_pat`) is applied to an auxiliary graph `E''`, whose edges are
   the edges both of whose endpoints are joined to the N points given by `tops`. This replaces
   the restriction to the stock S.

**Statement check.** `lean/StatementCheck.lean` (generated by `lean/make_statement_check.sh`)
imports the Formal Conjectures file for Problem 597 and makes Lean compare our statements with
it. Example 1 derives our main statement from the *type* of
`Erdos597.erdos_597.variants.finite`; this pins our conclusion to theirs, but on its own it would
also accept a hypothesis stronger than 3-colourability. Example 2 states, in the notation of the
Formal Conjectures file, that `G.Colorable 3` implies their conclusion, and proves it by our
theorem; this pins the hypothesis. Example 3 does for the five-vertex corollary what example 1
does for the main statement.

**Not formalized** (proved on paper only): the infinite form of Theorem A (the graph K_{s,t,ℵ₁}),
Theorem B for non-bipartite H, Lemma 2.3, Proposition 6.1, Theorem C (§6), Corollaries D and E,
the remarks of §0, the Appendix, and all of §§9–11 (Theorems F and G, Corollaries H and I).
Corollary E also relies on the enumeration script, and Facts 9.4, 9.10, 9.16, 10.3 and 10.7,
Theorems 11.1 and 11.2 and the tables of §11 on the programs described there. (Fact 9.9 can be
checked by hand.)

## 9. Schedules: a larger class of ω-forced graphs

Sections 9–11 do not depend on §§3–5 or on the proofs of §6: they use (1.1), Lemma 2.1, the
definitions of §§1 and 6 (ω-forced graphs, the class 𝒯, the graphs Θ(s, m)) and Proposition 6.1,
and, where the relation on ω₁² is concerned (Corollary 10.4 and §11), Theorems A and B;
Lemma 7.3 is only mentioned. Statements of the form "is (not) a theorem of ZFC" also use the
classical facts that CH and MA(ℵ₁) are each consistent with ZFC if ZFC is consistent.

Throughout this section (Γ, (V_n)_{n<ω}) is a tight row system with independent rows and
U = ⋃_n V_n. In this section a **slice** is an uncountable subset of one of the sets V_m (then m
is its *row*), and a vertex y is **heavy to** a set W if N(y) ∩ W is uncountable. For a slice W in
row m and a set X ⊆ U let, as in §4,

> E_X(W) = { y ∈ X : y ∈ V_n for some n > m, and y is not heavy to W }.

**Lemma 9.1 (rich sets).** Suppose that h(v) is finite for every v ∈ U. Then there is a large set
X ⊆ U such that E_X(W) is not large for every slice W ⊆ X.

*Proof.* Suppose not: every large X contains a slice W with E_X(W) large. Put X₀ = U and choose
recursively a slice W_k ⊆ X_k such that X_{k+1} := E_{X_k}(W_k) is large. Then X₀ ⊇ X₁ ⊇ ⋯. All
points of X_{k+1} lie in rows above the row m_k of W_k, and W_{k+1} ⊆ X_{k+1}, so m₀ < m₁ < ⋯.
Let i < k. Every y ∈ W_k belongs to X_k ⊆ X_{i+1} = E_{X_i}(W_i), so y has only countably many
neighbours in W_i. As ω has only countably many finite subsets, for every k there are an
uncountable W′_k ⊆ W_k and a finite set r_k with h(y) = r_k for all y ∈ W′_k. Choose
k₀ < k₁ < ⋯ such that m_{k_j} ∉ r_{k_i} for all i < j (at each step finitely many rows are
excluded). Let i < j. A vertex of W′_{k_i} is not heavy to the row V_{m_{k_j}} ⊇ W′_{k_j}, and a
vertex of W′_{k_j} has only countably many neighbours in W_{k_i} ⊇ W′_{k_i}. Rows are independent.
Hence in T = ⋃_j W′_{k_j} every vertex has only countably many neighbours, and Lemma 2.1 gives an
independent set that is uncountable in every W′_{k_j}. It is large, contradicting tightness. ∎

(This is Lemma 4.1 for countably many rows. There the vertices had few neighbours in later rows by
(4.1); here this is replaced by the finiteness of h and a thinning.)

**Conventions.** Let X be as in Lemma 9.1. If X′ ⊆ X is large and W ⊆ X′ is a slice, then
E_{X′}(W) ⊆ E_X(W); so X may be replaced by any large subset, and we assume that X ∩ V_n is
uncountable or empty for every n. Let R = {n : X ∩ V_n ≠ ∅}, an infinite set. For a slice W ⊆ X in
row m let

> ex(W) = { n > m : E_X(W) ∩ V_n is uncountable }.

By Lemma 9.1 this is a finite set, and by the definitions:

**(9.1)** if W ⊆ X is a slice in row m, n ∈ R, n > m and n ∉ ex(W), then all but countably many
points of X ∩ V_n are heavy to W;

**(9.2)** if W′ ⊆ W ⊆ X are slices and W ∖ W′ is countable, then a vertex is heavy to W′ if and
only if it is heavy to W; in particular ex(W′) = ex(W).

**Definition (schedules).** Let H be a finite graph. A **schedule** for H is a finite sequence in
which every vertex of H occurs exactly twice. The first occurrence of v is called the *creation*
of v, the second the *pick* of v; at a given moment v is *open* if it has been created and not
yet picked. If uv is an edge and u is created before v, then u is a *lower neighbour* of v and v
is an *upper neighbour* of u. The sequence is required to satisfy:

- **(S1)** if u is a lower neighbour of v, then v is picked before u;
- **(S2)** whenever a vertex y is created and u is a lower neighbour of y, at that moment u has at
  most one open upper neighbour; and if w is an open upper neighbour of u at that moment, then w
  has no open upper neighbour at that moment, and w is picked before y. ("At that moment" means
  just before the creation of y: the vertex y itself is not counted among the open vertices.)

Condition (S1) says that the time intervals between creation and pick of two adjacent vertices are
nested. It has the following consequences, which we use without comment. When y is created, all
its lower neighbours are open and none of its neighbours has been picked. When v is picked, all
its neighbours have been created (a neighbour created later would have v as a lower neighbour that
is picked before it), its upper neighbours have been picked and its lower neighbours are open.

*Examples.* (1) A bipartite graph with sides P and Q has the schedule: create all vertices of P;
for each q ∈ Q in turn, create q and pick it immediately; pick the vertices of P. (2) The 5-cycle
v₁v₂v₃v₄v₅ has the schedule

> c(v₁) c(v₃) c(v₂) p(v₂) c(v₄) c(v₅) p(v₅) p(v₄) p(v₃) p(v₁)

(c = creation, p = pick). In both examples, whenever a vertex is created none of its lower
neighbours has an open upper neighbour. (3) Let W₈ be the Wagner graph (the Möbius ladder on 8
vertices): the vertices are the elements of ℤ/8, and i is adjacent to i ± 1 and to i + 4. It has
the schedule

> c0 c3 c6 c1 c2 p2 c4 c5 p5 p1 p4 c7 p7 p0 p3 p6.

When 4 is created, its lower neighbour 0 has the open upper neighbour 1; this is allowed by (S2),
because at that moment 1 has no open upper neighbour (2 has been picked, 5 is not yet created) and
1 is picked before 4. At all other creations no lower neighbour has an open upper neighbour.

**Theorem 9.2.** Every finite graph that has a schedule is ω-forced.

*Proof.* By induction on the number of vertices of H; fix a schedule for H. Let (Γ, (V_n)_{n<ω})
be tight with independent rows.

*Case α: some v ∈ U has h(v) infinite.* If H has no vertices there is nothing to prove. Otherwise
let x be a vertex of H. The graph H − x has a schedule (Proposition 9.3(a) below), so it is
ω-forced by induction, and it is contained in the tight subsystem (N(v) ∩ V_n)_{n∈h(v)}, which
has independent rows. Its copy lies in N(v) and does not contain v; adding v in the role of x
gives a copy of H.

*Case β: h(v) is finite for every v ∈ U.* Let X, R and ex be as above. We read the schedule from
left to right and maintain the following data:

- for every vertex v that has been created, a row n(v) ∈ R, such that n(u) < n(v) whenever u was
  created before v;
- for every open vertex v, an uncountable set S(v) ⊆ X ∩ V_{n(v)};
- for every picked vertex v, a point φ(v) ∈ X ∩ V_{n(v)}.

A *live triple* is a triple (u, w, y) of vertices such that w and y are upper neighbours of u, w
was open when y was created, and w is still open. (By (S2), y is then still open as well; and u is
open, because by (S1) its upper neighbour w is picked before u. So a live triple is a triple
(u, w, y) in which w and y are open upper neighbours of u and w was created before y.) The
data will satisfy the following invariants; in (I1)–(I3), uv is an edge of H, both ends have been
created, and u was created before v (by (S1), the case "u picked and v open" does not occur).

- **(I1)** If u and v are open, every point of S(v) is heavy to S(u).
- **(I2)** If u is open and v is picked, then S(u) ⊆ N(φ(v)).
- **(I3)** If u and v are picked, then φ(u) and φ(v) are adjacent in Γ.
- **(I4)** For every live triple (u, w, y) there is a finite set e ⊆ ω with n(y) ∉ e such that
  ex(S(u) ∩ N(c)) = e for every c ∈ S(w). (The set S(u) ∩ N(c) is a slice, by (I1).)

At the end all vertices are picked, the points φ(v) lie in pairwise different rows, and by (I3)
φ is an embedding of H into Γ[X]. It remains to say how the data are changed at a creation and at
a pick, and to verify the invariants. Two observations about a change of one set S(v) will be
used. Each invariant is a conjunction of *instances* (one for every edge, respectively for every
live triple), and (A) and (B) are statements about the individual instances: an instance that
holds before the change and is not among the exceptions named in (B) holds after it. The
invariants are asserted to hold after each creation and after each pick, not between the
individual changes that make up such a step.

*(A) Removing countably many points.* If S(v) is replaced by a subset S′ with S(v) ∖ S′
countable, all invariants are preserved. Indeed, (I1) for an edge in which v is the upper end,
(I2), and (I4) for triples (u, v, y) only say something about all points of S(v). (I1) for an edge
in which v is the lower end is preserved by (9.2). In (I4) for a triple (v, w, y), the sets
S(v) ∩ N(c) lose countably many points, so their ex is unchanged, again by (9.2). (I4) for a
triple (u, w, v) does not mention S(v) at all, only the row n(v), which never changes.

*(B) Passing to an uncountable subset.* If S(v) is replaced by an arbitrary uncountable subset,
the invariants are preserved except possibly (I1) for the edges vz with z an open upper neighbour
of v, and (I4) for the live triples of the form (v, w, y). (The other invariants say something
about all points of S(v), as in (A), or do not mention S(v).)

**Creation of y.** Let L be the set of lower neighbours of y; they are open, and y has no other
neighbour that has been created.

*Step 1.* Let u ∈ L have an open upper neighbour; by (S2) it is unique, call it w_u, and w_u has
no open upper neighbour. For c ∈ S(w_u) the set S(u) ∩ N(c) is a slice by (I1). The map
c ↦ ex(S(u) ∩ N(c)) takes only countably many values, so there are a finite set e_u and an
uncountable set S′ ⊆ S(w_u) on which it is constantly e_u. Replace S(w_u) by S′. By (B) this
preserves the invariants: w_u has no open upper neighbour, and a live triple (w_u, w, y′) would
contain an open upper neighbour w of w_u. Do this for all such u, one after the other. The
constants are not spoilt by the later replacements: for the sets S(w_u) because they only shrink,
and for the sets S(u) because they are not changed in Step 1 (a vertex u ∈ L that has an open
upper neighbour is not of the form w_{u′}, since the vertices w_{u′} have none).

*Step 2.* Choose n(y) ∈ R larger than all rows used so far, outside ex(S(u)) for every u ∈ L, and
outside e_u for every u ∈ L that has an open upper neighbour. Let S(y) be the set of all points of
X ∩ V_{n(y)} that are heavy to S(u) for every u ∈ L. By (9.1) all but countably many points of
X ∩ V_{n(y)} belong to S(y), so S(y) is uncountable. Now (I1) holds for the edges uy with u ∈ L by
definition, and these are the only edges at y with both ends created. The new live triples are the
triples (u, w_u, y), and (I4) holds for them with e = e_u. Nothing else has changed.

**Pick of v.** All neighbours of v have been created; the upper ones have been picked and the
lower ones are open. Choose any φ(v) ∈ S(v). By (I2), φ(v) is adjacent to φ(z) for every upper
neighbour z of v, so (I3) holds for the edges at v. For every lower neighbour u of v replace S(u)
by S(u) ∩ N(φ(v)); this set is uncountable by (I1), and (I2) now holds for the edge uv. By (B) we
have to examine, for every lower neighbour u of v, the edges ux with x an open upper neighbour of
u, and the live triples (u, w, y).

*Claim 1. If x is an open upper neighbour of a lower neighbour u of v, then (u, v, x) was a live
triple just before the pick of v.* Just before the pick, v and x were open upper neighbours of u.
When the later-created of the two was created, the other one was an open upper neighbour of its
lower neighbour u, hence by (S2) it is picked first. As v is picked while x is open, v is the one
that was created first. So x was created while v was open, and (u, v, x) was live until now.

By Claim 1 and (I4), there is a finite set e with n(x) ∉ e and ex(S(u) ∩ N(c)) = e for all
c ∈ S(v), where S(u) is the set before the pick. For c = φ(v) this says that n(x) ∉ ex of the new
set S(u). By (9.1), all but countably many points of X ∩ V_{n(x)} are heavy to the new S(u).
Remove from S(x) the countably many points that are not; by (A) this does no harm, and it
restores (I1) for the edge ux. Do this for all such pairs (u, x).

*Claim 2. After the pick there is no live triple (u, w, y) in which u is a lower neighbour of v.*
Suppose there is one. Then w and y are open, so v, w, y are three distinct upper neighbours of u,
and just before the pick all three were open. When the last of the three was created, the other
two were open upper neighbours of its lower neighbour u, contradicting (S2).

So (I4) is not affected, and all invariants hold after the pick. ∎

*Remark (what the second half of (S2) is for).* Suppose that two upper neighbours w and y of u are
open at the same time, w created first. When w is picked, S(u) shrinks to S(u) ∩ N(φ(w)), and the
points of S(y), which were chosen heavy to the old S(u), must be heavy to the new one. The row of
y was fixed before φ(w) was known, and for an arbitrary c ∈ S(w) this row may be one of the
finitely many exceptional rows of S(u) ∩ N(c). The remedy (Step 1) is to shrink S(w) beforehand
to a set on which the exceptional rows do not depend on c, and to choose the row of y outside
them. This requires that S(w) may be shrunk, i.e. that w has no open upper neighbour, and that w
is picked before y. With two open upper neighbours w, w′ of u one would have to control
S(u) ∩ N(c) ∩ N(c′) for pairs (c, c′), and countably many colours on a product of two uncountable
sets need not be constant on any uncountable rectangle. Theorem 10.1 shows that this is not a
defect of the method only: under CH the conclusion fails for the Andrásfai graph on 11 vertices.
(Theorem 9.14 below shows that two open upper neighbours can be handled if the order of the picks
is suitably restricted.)

**Proposition 9.3 (properties of schedules).**
(a) If H has a schedule, then so has every subgraph of H.
(b) If H₁ and H₂ have schedules, then so have their disjoint union and each of their one-sums.
(c) Every finite bipartite graph has a schedule. If H has a schedule and c, d are distinct
    vertices of H, then the graph obtained from H by adding a new path c–p–q–r–d (three new
    vertices) has a schedule. Hence every graph of the class 𝒯 of Theorem C has a schedule, and so
    have the graphs Θ(s, m) of Proposition 6.3.
(d) If H has a schedule, orient every edge of H from its lower end to its upper end. This
    orientation is acyclic, no arc x → y is accompanied by another directed path from x to y, and
    there are no vertices u, z with three directed paths u → w → z of length 2. In particular H is
    triangle-free.

*Proof.* (a) Delete from the schedule the occurrences of the vertices that are not in the
subgraph. Conditions (S1) and (S2) quantify over edges and over (open) upper neighbours, so they
remain true when vertices or edges are removed.

(b) For a disjoint union, write one schedule after the other. For a one-sum let
V(H₁) ∩ V(H₂) = {v} and write the schedule of H_i as A_i c(v) B_i p(v) C_i, where c(v) and p(v)
are the creation and the pick of v. We claim that

> A₁ A₂ c(v) B₁ B₂ p(v) C₁ C₂

is a schedule for H₁ ∪ H₂. Every edge lies in H₁ or in H₂, and the order of the occurrences of the
vertices of each H_i is unchanged, so (S1) holds, and for two vertices of the same H_i the words
"lower", "upper" and "open at the creation of y" mean the same in the two schedules. By (S1) for
H_i, every upper neighbour of v in H_i is created and picked inside B_i. Since B₁ ends before B₂
begins:

(∗) at no moment inside B_i is an upper neighbour of v in H_j (j ≠ i) open.

For (S2) let y be created and let u be a lower neighbour of y; the edge uy lies in some H_i, so
y, u ∈ V(H_i). If u ≠ v, all neighbours of u are in H_i. If u = v, then y is an upper neighbour of
v in H_i, so it is created inside B_i, and by (∗) no upper neighbour of v in H_j is open. In both
cases the open upper neighbours of u are the same as in the schedule of H_i, so there is at most
one. Let w be one; then w ∈ V(H_i), w has no open upper neighbour in H_i, and w is picked before y.
If w ≠ v, all neighbours of w are in H_i. If w = v, then y is created while v is open, hence
inside B_i, and by (∗) no upper neighbour of v in H_j is open. So w has no open upper neighbour.

(c) Bipartite graphs: Example (1). For the path, let c be created before d in the schedule of H.
Create q at the very beginning and pick it at the very end; insert "create p, pick p" immediately
after the creation of c, and "create r, pick r" immediately after the creation of d. (S1) holds
for the four new edges. When p is created, its lower neighbours are q, whose only other neighbour
r is not yet created, and c, which has just been created and has no upper neighbour yet; the same
holds for r (p has been picked). At the creations of the vertices of H, the vertices p and r are
not open, and q is not adjacent to any vertex of H, so (S2) is as before. The five rules defining
𝒯 are therefore preserved (pentagon gluing is the case in which c and d are adjacent). For
Θ(s, m), in the notation of Proposition 6.3: create w; create a; create and pick u; create b and
the remaining vertices of P; for each vertex of C, create it and pick it; pick the vertices of P;
pick w.

(d) The orientation is acyclic because arcs go from earlier to later creation. Suppose x → y is
an arc and x → z₁ → ⋯ → z_k → y a directed path with k ≥ 1. The creations occur in the order
x, z₁, …, z_k, y, and by (S1) the picks in the order y, z_k, …, z₁, x. So when y is created, z₁ is
an open upper neighbour of the lower neighbour x of y, and by (S2) z₁ is picked before y: a
contradiction. Suppose u → w_i → z for three vertices w₁, w₂, w₃, created in this order. By (S1),
w₁ and w₂ are picked after z, which is created after w₃. So when w₃ is created, w₁ and w₂ are
open upper neighbours of its lower neighbour u, contradicting (S2). Finally, every acyclic
orientation of a triangle contains an arc x → y together with a path x → z → y. ∎

By Theorem 9.2 and Proposition 9.3(c), Theorem 9.2 contains Theorem 6.2 and Proposition 6.3(a).
We have kept the earlier proofs because they are different and were written and reviewed first.

**Fact 9.4 (computer search).**
(a) Every triangle-free graph with at most 10 vertices has a schedule.
(b) Of the 105 071 triangle-free graphs with 11 vertices, all but two have a schedule. The
    exceptions are the Grötzsch graph and the Andrásfai graph And(4), i.e. the circulant graph on
    ℤ/11 in which i is adjacent to i ± 1 and i ± 4.
(c) Of the 1 262 180 triangle-free graphs with 12 vertices, all but 37 have a schedule.

The graphs were generated with `geng -t` from nauty; the numbers of triangle-free graphs with
1, …, 12 vertices are 1, 2, 3, 7, 14, 38, 107, 410, 1897, 12172, 105071, 1262180. The program
`scripts/schedules.py` contains a memoised search for schedules and, separately, a function that
checks a given sequence against (S1) and (S2) literally; every schedule found is verified by that
function, and the schedules are stored in `data/`. So the positive statements of Fact 9.4 can be
checked without trusting the search. The statement that a graph has *no* schedule relies on the
search being exhaustive (it was compared with a brute-force enumeration of all sequences for all
graphs with at most five vertices, `scripts/schedules.py selftest`). No theorem of this note
depends on such a negative statement. For the two graphs in (b) and for 35 of the 37 graphs in
(c) the absence of a schedule also follows from Proposition 9.3(d), together with Fact 10.3 (for
(b)) and the computation in the proof of Theorem 11.1 (for (c)). For the remaining two graphs of
(c) it rests on the search alone (two referees confirmed it with exhaustive programs of their
own); these two graphs have a schedule with sinks (Fact 9.9 below), and the statement that they
have no schedule is only used to say that Theorem 9.7 below covers more graphs than
Theorem 9.2.

Call a schedule *simple* if, whenever a vertex is created, none of its lower neighbours has an
open upper neighbour; for simple schedules the second half of (S2), invariant (I4) and Step 1 of
the proof of Theorem 9.2 are not needed. The Petersen graph (which is not in 𝒯, see 6.5) has a
simple schedule. The Wagner graph has none, and it is the only triangle-free graph with at most 8
vertices without a simple schedule (`scripts/schedules.py count --simple`).

### Schedules with sinks

The third requirement of (S2), that w is picked before y, can be dropped at a vertex y that has
no upper neighbour and is picked immediately after its creation, provided that the vertices w in
question are pairwise different and not adjacent to y. This rests on the following two lemmas. It
decides the two graphs with 12 vertices that are left open by Fact 9.4(c), and all graphs with
13 vertices.

**Lemma 9.5 (countable hitting sets).** Suppose that h(v) is finite for every v ∈ U, and let X be
as in the Conventions. Let A ⊆ X be a slice and let Y ⊆ X be large. Then there is a countable set
P ⊆ Y such that all but countably many points of A have a neighbour in P.

*Proof.* Let m be the row of A. There are infinitely many n > m with Y ∩ V_n uncountable; taking
ℵ₁ points of Y in each of them we get a large set Y′ ⊆ Y of cardinality ℵ₁, all of whose points
lie in rows above m. Write Y′ = {y_ξ : ξ < ω₁}. Suppose that the lemma is false. Then for every
δ < ω₁ uncountably many points of A have no neighbour in the countable set {y_ξ : ξ < δ}, so we
can choose, by recursion on δ < ω₁, a point a_δ ∈ A that is different from all a_ε with ε < δ and
has no neighbour among the y_ξ with ξ < δ. The set W = {a_δ : δ < ω₁} is a slice in row m, and
W ⊆ X. Let ξ < ω₁. If a_δ is a neighbour of y_ξ, then δ ≤ ξ; so y_ξ has only countably many
neighbours in W, i.e. it is not heavy to W. Hence Y′ ⊆ E_X(W), and E_X(W) is large, contrary to
Lemma 9.1. ∎

**Lemma 9.6 (sink lemma).** Under the same assumptions let A, C ⊆ X be slices such that every
point of C is heavy to A. Call a point d ∈ X *good for (A, C)* if there are uncountably many
c ∈ C such that A ∩ N(c) ∩ N(d) is uncountable. Then the set of the points of X that are not good
for (A, C) is not large. Consequently, for all but finitely many n ∈ R, all but countably many
points of X ∩ V_n are good for (A, C).

*Proof.* Suppose that the set Y of the points of X that are not good for (A, C) is large. By
Lemma 9.5 there is a countable set P ⊆ Y such that the set A₀ of the points of A without a
neighbour in P is countable. Let c ∈ C. The set A ∩ N(c) is uncountable, and

> (A ∩ N(c)) ∖ A₀ = ⋃_{d∈P} (A ∩ N(c) ∩ N(d)).

As P is countable, there is d(c) ∈ P such that A ∩ N(c) ∩ N(d(c)) is uncountable. As C is
uncountable and P is countable, there is d ∈ P with d(c) = d for uncountably many c ∈ C. This d
is good for (A, C), although d ∈ P ⊆ Y: a contradiction. The second statement follows from the
definition of "large". ∎

**Definition (schedules with sinks).** Let H be a finite graph. A **schedule with sinks** for H
is a finite sequence in which every vertex of H occurs exactly twice (creation and pick; "open",
"lower neighbour" and "upper neighbour" are defined as for schedules), which satisfies (S1), and
in which at the creation of every vertex y condition (S2) or the following condition holds:

- **(S3)** all neighbours of y have been created, and the pick of y follows its creation
  immediately; every neighbour u of y has, at that moment, at most one open upper neighbour; if
  w_u denotes the open upper neighbour of u (when there is one), then w_u has no open upper
  neighbour at that moment and w_u is not adjacent to y; and w_u ≠ w_{u′} for distinct neighbours
  u, u′ of y. (As in (S2), "at that moment" means just before the creation of y.)

A vertex y at whose creation (S2) fails is a **sink** of the sequence; then (S3) holds at its
creation. So a schedule is a schedule with sinks that has no sink. The consequences of (S1)
listed after the definition of schedules remain true, since they only use (S1). In particular,
all neighbours of a sink y are open when y is created; and since the pick of a sink follows its
creation immediately, a sink is never open at the creation or at the pick of another vertex.
Condition (S3) also implies that no two neighbours of y are adjacent and that w_u has no
neighbour among the neighbours of y other than u. (If u, u′ are adjacent neighbours of y and u
is created first, then u′ = w_u is adjacent to y. If w_u is adjacent to a neighbour u′ ≠ u of y,
then either u′ was created before w_u, and w_{u′} = w_u, or u′ is an open upper neighbour of
w_u.) These two facts are not used below, but they explain why the two steps of the proof do not
interfere with each other.

**Theorem 9.7.** Every finite graph that has a schedule with sinks is ω-forced.

*Proof.* We go through the proof of Theorem 9.2 and say what has to be changed. Fix a schedule
with sinks for H.

*Subgraphs.* If the two occurrences of a vertex x are deleted from a schedule with sinks for H,
the result is a schedule with sinks for H − x: conditions (S1), (S2) and (S3) quantify over
edges and over (open) upper neighbours, and a pick that followed a creation immediately still
does so; hence at the creation of every vertex the condition, (S2) or (S3), that held before
still holds. So the induction and Case α are as before.

*Case β.* The data are as before, except that no set S(y) is needed for a sink y. A *live triple*
is a triple (u, w, y) such that w and y are open upper neighbours of u and w was created before
y. (For a schedule this is the notion used in the proof of Theorem 9.2, as remarked there.) The
invariants (I1)–(I4) are as before, and observations (A) and (B) hold with the same proofs, since
these do not refer to the sequence.

*Creation of a vertex y that is not a sink.* Condition (S2) holds at this creation, and Steps 1
and 2 are carried out as before.

*Pick of a vertex v that is not a sink.* As before. In the proofs of Claims 1 and 2, condition
(S2) is applied at the creation of the last-created among two, respectively three, vertices that
are v or are open at the pick of v. None of these vertices is a sink (v is not one by assumption,
and a sink is not open at the pick of another vertex), so (S2) holds at that creation.

*Creation and pick of a sink y.* These two events are treated as one step, and the invariants
are asserted after it. Let L be the set of neighbours of y. By (S3) and (S1) they have all been
created and are open. Let L′ be the set of those u ∈ L that have an open upper neighbour. By
(S3), for u ∈ L′ this neighbour w_u is unique, it has no open upper neighbour, w_u ∉ L, and
w_u ≠ w_{u′} for distinct u, u′ ∈ L′. By (I1), every point of S(w_u) is heavy to S(u), so
Lemma 9.6 applies to the pair (S(u), S(w_u)).

Choose n(y) ∈ R larger than all rows used so far, outside ex(S(u)) for every u ∈ L, and such that
for every u ∈ L′ all but countably many points of X ∩ V_{n(y)} are good for (S(u), S(w_u)); for
each u this excludes only finitely many rows, by Lemma 9.6. By (9.1), all but countably many
points of X ∩ V_{n(y)} are heavy to S(u) for every u ∈ L. Hence there is a point d ∈ X ∩ V_{n(y)}
that is heavy to S(u) for every u ∈ L and good for (S(u), S(w_u)) for every u ∈ L′. Put φ(y) = d,
and change the sets in two steps.

*First step.* For every u ∈ L′ replace S(w_u) by the set of all c ∈ S(w_u) such that
S(u) ∩ N(c) ∩ N(d) is uncountable. This set is uncountable because d is good for (S(u), S(w_u)).
The vertices w_u, u ∈ L′, are pairwise different and none of them belongs to L; so each of these
sets is replaced once, and no set S(u) with u ∈ L is changed in this step. By (B) every
replacement preserves the invariants, exactly as in Step 1 of the proof of Theorem 9.2: w_u has
no open upper neighbour, and a live triple (w_u, w, y′) would contain an open upper neighbour of
w_u.

*Second step.* For every u ∈ L, one after the other, replace S(u) by S(u) ∩ N(d). This set is
uncountable because d is heavy to S(u), and (I2) now holds for the edge uy. By (B), the
invariants are preserved, except possibly (I1) for the edges uz with z an open upper neighbour of
u and (I4) for the live triples of the form (u, w, y′). If u ∉ L′ there is no such edge. If
u ∈ L′ the only such edge is u w_u, and (I1) holds for it: S(w_u) was replaced in the first step
and has not been changed since (w_u ∉ L), and each of its points c has uncountably many
neighbours in S(u) ∩ N(d), where S(u) is the set before the replacement (it is the set that was
used in the first step, because S(u) is changed only now). There is no live triple (u, w, y′),
because u has at most one open upper neighbour.

Invariant (I3) says nothing new, because no neighbour of y has been picked. The vertex y is not
open after this step, so no live triple has been created. Hence all invariants hold after the
step.

*End.* As before: when a neighbour u of a sink y is picked, φ(u) ∈ S(u) ⊆ N(φ(y)) by (I2). ∎

*Remark (why only sinks, and why these conditions).* In (S3) the vertex y is picked before w_u.
If y is a sink, its row and its point are chosen at the same moment, when the sets S(u) and
S(w_u) are known; Lemma 9.6 then provides one point d, and it is enough that uncountably many
points of S(w_u) survive. For a vertex y with upper neighbours the row of y has to be fixed at
its creation, whereas its point is chosen only after its upper neighbours have been created and
picked, and S(w_u) may shrink in between; we do not know how to choose the row then. The
condition w_u ≠ w_{u′} is used in the first step, which replaces S(w_u) by the set of the points
that are suitable for one vertex u. For two vertices u, u′ with the same w the proof would need
uncountably many points of S(w) that are suitable for both, and Lemma 9.6 does not give this.
(One of the referees sketches an example, under CH, of a tight row system in which the
corresponding statement for two slices A₀, A₁ and one slice C fails; see `review/REPORT_H.md`. We
have not written out a proof, and nothing here depends on it. It would show a limit of this
proof, not that the condition is necessary for the theorem.) The other two conditions on w_u
cannot be dropped from the theorem, if ZFC is consistent. Without "w_u is not adjacent to y" the
triangle would have the sequence c(u) c(w) c(y) p(y) p(w) p(u). Without "w_u has no open upper
neighbour" the Grötzsch graph, with its vertices numbered as in `data/no_schedule_11.txt`, would
have the sequence

> c0 c1 c2 c3 c4 c5 c6 c8 p8 c9 c7 p7 p5 p9 p6 c10 p10 p0 p1 p2 p3 p4

(found by a referee, `review/REPORT_I.md`; at the creation of 7 the neighbour 2 has the open upper
neighbour 6, which has the open upper neighbour 9). Neither graph is ω-forced under CH
(Proposition 6.1(b), Corollary 10.4).

**Proposition 9.8.** (a) If H has a schedule with sinks, then so has every subgraph of H, and so
has the disjoint union of H with any graph that has a schedule with sinks.
(b) If H has a schedule with sinks, orient every edge of H from its lower end to its upper end.
This orientation is acyclic, no arc x → y is accompanied by another directed path from x to y, and
there are no vertices u, z with three directed paths u → w → z of length 2. In particular H is
triangle-free.

*Proof.* (a) For the deletion of a vertex see the proof of Theorem 9.7; if an edge is deleted,
(S1), (S2) and (S3) remain true for the same reason. For a disjoint union write one sequence
after the other.

(b) We repeat the proof of Proposition 9.3(d). The orientation is acyclic because arcs go from
earlier to later creation. Suppose x → y is an arc and x → z₁ → ⋯ → z_k → y a directed path with
k ≥ 1. The creations occur in the order x, z₁, …, z_k, y, and by (S1) the picks in the order
y, z_k, …, z₁, x. So when y is created, z₁ is an open upper neighbour of the lower neighbour x of
y. If (S2) holds at the creation of y, then z₁ is picked before y, a contradiction. If (S3) holds
there, then z₁ = w_x; for k = 1 the vertex z₁ is adjacent to y, and for k ≥ 2 the vertex z₂ is an
open upper neighbour of z₁ at that moment; both contradict (S3). Suppose u → w_i → z for three
vertices w₁, w₂, w₃, created in this order. By (S1), w₁ and w₂ are picked after z, which is
created after w₃. So when w₃ is created, w₁ and w₂ are open upper neighbours of its neighbour u;
this contradicts (S2) and (S3). A triangle is excluded as in Proposition 9.3(d). ∎

We do not know whether the graphs with a schedule with sinks are closed under one-sums, as the
graphs with a schedule are (Proposition 9.3(b)); the difficulty is a common vertex that is a sink
in one of the two sequences. The ω-forced graphs are closed under one-sums (property 3 in the
proof of Theorem 6.2), so this does not matter for the applications.

**Fact 9.9 (the two remaining graphs with 12 vertices).** Let H₁ be the circulant graph
C₁₂(2, 3): its vertices are the elements of ℤ/12, and i is adjacent to i ± 2 and i ± 3. Let H₂ be
the graph with vertices 0, …, 11 and the 23 edges

> 0–4 0–7 0–9 0–10 1–5 1–7 1–8 1–10 2–6 2–7 2–8 2–9 3–8 3–9 3–10 3–11 4–8 4–11 5–9 5–11 6–10
> 6–11 7–11.

(These are the two graphs marked `good` in `data/no_schedule_12.txt`; H₂ is given in the
labelling of its graph6 code ``K?`@F@wlEcBw``.) The following sequences are schedules with sinks
for H₁ and for H₂:

> H₁:  c0 c1 c6 c3 c2 c7 c8 c5 p5 p3 c4 p4 c10 p10 c9 c11 p11 p1 p2 p8 p9 p0 p6 p7
>
> H₂:  c0 c1 c2 c3 c4 c5 c6 c8 p8 c9 p9 c10 p10 c7 c11 p11 p3 p4 p5 p6 p7 p0 p1 p2

The sinks are 4 and 10 for H₁, and 8, 9 and 10 for H₂. For a check by hand, here are all
creations at which some lower neighbour of the created vertex has an open upper neighbour.

H₁ (neighbours of i: i ± 2, i ± 3):
- c2: the lower neighbour 0 has the open upper neighbour 3; 3 has none (5 is not yet created) and
  3 is picked before 2. So (S2) holds.
- c8: the lower neighbour 6 has the open upper neighbour 3; as for c2.
- c4, a sink with neighbours 1, 2, 6, 7: the neighbour 6 has the open upper neighbour 8 (3 has
  been picked); 8 has no open upper neighbour (5 has been picked, 10 and 11 are not yet created)
  and 8 is not adjacent to 4. The neighbours 1, 2, 7 have no open upper neighbour.
- c10, a sink with neighbours 0, 1, 7, 8: the neighbour 0 has the open upper neighbour 2 (3 has
  been picked); 2 has no open upper neighbour (4 and 5 have been picked, 11 is not yet created)
  and 2 is not adjacent to 10. The neighbours 1, 7, 8 have no open upper neighbour.
- c9, with lower neighbours 0, 6, 7: 0 has the open upper neighbour 2 and 6 has the open upper
  neighbour 8; neither 2 nor 8 has an open upper neighbour, and both are picked before 9.

H₂:
- c8, a sink with neighbours 1, 2, 3, 4: 1 has the open upper neighbour 5, and 2 has the open
  upper neighbour 6.
- c9, a sink with neighbours 0, 2, 3, 5: 0 has the open upper neighbour 4, and 2 has the open
  upper neighbour 6.
- c10, a sink with neighbours 0, 1, 3, 6: 0 has the open upper neighbour 4, and 1 has the open
  upper neighbour 5.
- c7, with lower neighbours 0, 1, 2, which have the open upper neighbours 4, 5, 6; these are
  picked before 7.
- In all four cases the vertices 4, 5, 6 have no open upper neighbour (their upper neighbours
  are among 8, 9, 10, 11; the first three are picked immediately after their creation, and 11 is
  created later), and 5, 6 are not adjacent to 8, nor 4, 6 to 9, nor 4, 5 to 10.

The program `scripts/sinks.py` contains a literal transcription of (S1), (S2), (S3) and,
separately, a search; `python3 scripts/sinks.py examples` checks the two sequences above, with
H₁ built as the circulant graph and H₂ from its list of edges.

**Fact 9.10 (computer search: 13 vertices).**
(a) Of the 20 797 002 triangle-free graphs with 13 vertices, all but 1 815 have a schedule with
    sinks. Of the 10 193 061 two-connected ones, all but 1 552 have one.
(b) None of these 1 815 graphs has a Hasse orientation without triple diamond (§10):
    1 105 of them have no Hasse orientation, and in the other 710 every Hasse orientation contains
    a triple diamond.

The graphs were generated with `geng -t 13`; their number, and that of the two-connected ones,
agree with the sequences A006785 and A345246 of the On-Line Encyclopedia of Integer Sequences
(oeis.org). The sequences were found by the C program `scripts/sinkc.c`, an exhaustive search
whose correctness is argued in `scripts/sinkc_notes.md` (program and notes were written by a
second AI system, see the Disclosure). Every sequence was checked by `scripts/checkc.c`, a
transcription of (S1), (S2), (S3) into C that shares nothing with the search and was compared
with the Python transcription in `scripts/sinks.py` on valid and on corrupted sequences; the
10 191 509 sequences for the two-connected graphs were also checked by the Python transcription
itself. The sequences are not stored: `data/README.md` gives the commands that regenerate and
check them in about a quarter of an hour. So, as in Fact 9.4, the positive part of (a) does not depend on the
search being exhaustive; and that the remaining 1 815 graphs have no schedule with sinks follows
from (b) and Proposition 9.8(b). Statement (b) rests on an exhaustive search over orientations,
which was carried out with two programs that share no code (`scripts/orientations.py` and
`scripts/orientc.c`). A referee's program of a different kind confirmed that none of the 1 815
graphs has a Hasse orientation without triple diamond (`review/REPORT_J.md`); it was not used for
the division into 1 105 and 710 graphs, which rests on the other two. The 1 815 graphs are listed
in `data/no_sink_schedule_13.txt`.

By Proposition 9.8(b), a graph without a Hasse orientation without triple diamond has no schedule
with sinks. So the Grötzsch graph, And(4), 35 of the 37 graphs with 12 vertices of Fact 9.4(c)
and the 1 815 graphs of Fact 9.10 have none (Fact 10.3, Fact 9.10(b) and the computation in the
proof of Theorem 11.1). Hence among the triangle-free graphs with at most 13 vertices the graphs
with a schedule with sinks are exactly the graphs that have a Hasse orientation without triple
diamond. This statement rests on the exhaustive searches over orientations just mentioned.

### Schedules with sinks and couplings

In a schedule with sinks a vertex never has two open upper neighbours at the moment when a third
upper neighbour of it is created. This excludes more than the triple diamond.

**Proposition 9.11 (a limit of schedules with sinks).** Let a schedule with sinks for H be given
and orient every edge of H from its lower end to its upper end. Call z a *descendant* of w if
z ≠ w and there is a directed path from w to z. Then no vertex has three out-neighbours any two
of which have a common descendant.

*Proof.* By (S1), along a directed path the creations occur in the order of the path and the
picks in the reverse order; so a descendant of w is created after w and picked before w. Let
w₁, w₂, w₃ be out-neighbours of u, created in this order, and let z be a common descendant of w₁
and w₃. Then z is created after w₃ and picked before w₁, so w₁ is open when w₃ is created. In the
same way w₂ is open at that moment. So at the creation of w₃ its neighbour u has two open upper
neighbours, which contradicts (S2) as well as (S3). ∎

A Hasse orientation without triple diamond that contains a configuration of this kind has at
least six vertices. Indeed, let w₁, w₂, w₃ be out-neighbours of u any two of which have a common
descendant. No w_i is a descendant of another w_j, because the arc u → w_i would then be
accompanied by a directed path from u to w_i through w_j, and u is a descendant of no w_i,
because the orientation is acyclic. So with five vertices the fifth vertex would be the only
descendant of each w_i, hence an out-neighbour of all three, and this is a triple diamond. An
example with six vertices is the *directed theta* u → w₁ → z, u → w₂ → z, u → a → b → z. Its
underlying graph is the graph Θ(2, 2) of Proposition 6.3; it has a schedule (Proposition 9.3(c)),
in which the edges are oriented differently. But there are graphs that have Hasse orientations
without triple diamond and in which every such orientation contains three out-neighbours of one
vertex as in Proposition 9.11. The smallest ones have 14 vertices: a graph with at most 13
vertices that has a Hasse orientation without triple diamond has a schedule with sinks
(Theorem 11.1), and the orientation given by that schedule is a Hasse orientation without triple
diamond that contains no such configuration (Propositions 9.8(b) and 9.11); for 14 vertices see
Fact 9.16. For such graphs the method of Theorems 9.2 and 9.7 has to deal with two open upper
neighbours w, x of a vertex u at the creation of a third one, y. As explained in the remark after
Theorem 9.2, the row of y must then avoid the exceptional rows of the sets S(u) ∩ N(c) ∩ N(d),
where c and d are the points that will be chosen for w and for x, and countably many colours on
S(w) × S(x) need not be constant on an uncountable rectangle. The way out is that the two points
are not chosen at the same time. If w is picked before x, it is enough to prepare, for every
c ∈ S(w) separately, an uncountable set G_c ⊆ S(x) on which d ↦ ex(S(u) ∩ N(c) ∩ N(d)) is
constant, to make this constant independent of c by thinning S(w), and to replace S(x) by G_c at
the moment when w is picked at the point c. The price is that between the creation of y and the
pick of w the sets S(x) and S(u) must not be thinned, apart from the removal of countably many
points: no neighbour of x may be picked in this period. This is what the following definition
formalizes.

**Definition (couplings).** Consider a finite sequence in which every vertex of H occurs exactly
twice; creation, pick, "open", "lower neighbour" and "upper neighbour" are defined as for
schedules. As before, "at the creation of y" and "at the pick of v" refer to the moment just
before that event. Suppose that at the creation of a vertex y some lower neighbour u of y has
exactly two open upper neighbours, w and x, where w was created before x. Then we say that the
**coupling** (u, w, x) **starts** at the creation of y. This coupling is **live** after the
creation of y and until the pick of w (at the pick of w it is still live; at the creation of y it
is not yet). A vertex x is **bound** at a given moment if some coupling (u, w, x) is live at that
moment, and w is then called a **partner** of x.

**Definition (schedules with sinks and couplings).** A **schedule with sinks and couplings** for
H is a finite sequence in which every vertex of H occurs exactly twice, which satisfies (S1) and
the following condition (C), and in which at the creation of every vertex y condition (S2⁺) or
condition (S3⁺) holds.

- **(C)** When a vertex is picked, none of its neighbours is bound.
- **(S2⁺)** For every lower neighbour u of y:
  - (a) u has at most two open upper neighbours;
  - (b) every open upper neighbour of u has itself no open upper neighbour, and it is picked
    before y;
  - (c) if u has exactly one open upper neighbour, this vertex is not bound; if u has two open
    upper neighbours, w created before x, then w is not bound, and every live coupling that
    binds x is of the form (u′, w, x), i.e. has the partner w;
  - (d) if u is bound, then u has no open upper neighbour.

  Moreover, (e) if two couplings (u, w, x) and (u′, w′, x′) start at the creation of y, then
  x ≠ w′, and x = x′ implies w = w′.
- **(S3⁺)** Condition (S3) holds at the creation of y; no neighbour of y is bound; and none of
  the vertices w_u of (S3) is bound.

A vertex at whose creation (S2⁺) fails is a **sink** of the sequence; then (S3⁺) holds at its
creation. If no coupling ever starts, no vertex is ever bound, no neighbour of a created vertex
has exactly two open upper neighbours, and the conditions reduce to (S1), (S2), (S3): a schedule
with sinks is the same thing as a schedule with sinks and couplings in which no coupling starts.
The consequences of (S1) listed after the definition of schedules remain true. The program
`scripts/couplings.py` contains a literal transcription of this definition.

Four remarks on how this definition is to be read. A coupling starts at the creation of y
whenever some lower neighbour of y has exactly two open upper neighbours, whether (S2⁺) holds
there or not; but none starts at the creation of a sink, because (S3) leaves every neighbour of y
at most one open upper neighbour. Condition (C) applies to every pick, including that of a sink,
where it follows from (S3⁺): the same vertices are bound at the creation of a sink and at its
pick. In (C), as everywhere, "when a vertex v is picked" refers to the moment just before the
pick, at which the couplings with partner v are still live. And the two couplings of (e) may be
one and the same, in which case (e) says nothing.

*Example (the directed theta).* Let H have the vertices u, w₁, a, w₂, b, z and the edges
uw₁, ua, uw₂, w₁z, w₂z, ab, bz. The sequence

> c(u) c(w₁) c(a) c(w₂) c(b) c(z) p(z) p(w₁) p(b) p(a) p(w₂) p(u)

is a schedule with sinks and couplings. It induces the orientation u → w₁ → z, u → w₂ → z,
u → a → b → z, which by Proposition 9.11 is not induced by any schedule with sinks. At the
creation of a, the lower neighbour u has the open upper neighbour w₁, which has no open upper
neighbour, is not bound and is picked before a. At the creation of w₂, the lower neighbour u has
the two open upper neighbours w₁ and a; neither has an open upper neighbour, both are picked
before w₂, and neither is bound. So the coupling (u, w₁, a) starts here, and a is bound until the
pick of w₁. At the creation of b its lower neighbour a is bound and has no open upper neighbour.
At the creation of z the lower neighbours w₁, w₂, b have no open upper neighbour. When z and
then w₁ are picked, their neighbours (w₁, w₂, b, respectively u, z) are not bound. The vertex b,
a neighbour of a, is picked after w₁; if b were picked before w₁, condition (C) would fail, and
with it the proof below, since the pick of b thins the set S(a).

**Lemma 9.12 (first consequences).** In a schedule with sinks and couplings:

(a) A coupling can only start at the creation of a vertex at which (S2⁺) holds. If the coupling
(u, w, x) starts at the creation of y, then w, x, y are picked in this order. While the coupling
is live, the open upper neighbours of u are exactly w, x and y; in particular no upper neighbour
of u is created while it is live, and none is picked before the pick of w.

(b) A sink is never bound, never a partner, and never one of the vertices u, w, x, y of (a).

(c) At every moment, all live couplings that bind a given vertex x have the same partner. (So we
may speak of *the* partner of a bound vertex.)

(d) When a coupling that binds x starts, x has no open upper neighbour. A bound vertex has at
most one open upper neighbour.

(e) While a coupling (u, w, x) is live, the vertex u is not bound.

*Proof.* A sink is picked immediately after its creation, so it is not open at the creation or at
the pick of another vertex, and it has no upper neighbour.

(a) If (S2⁺) fails at the creation of y, then (S3⁺) holds, and every neighbour of y has at most
one open upper neighbour; so no coupling starts. Let (u, w, x) start at the creation of y. By
(S2⁺)(b), w and x are picked before y. The vertex x is open at the creation of y, so it is not a
sink, and (S2⁺) holds at the creation of x. At that moment w is an open upper neighbour of the
lower neighbour u of x (w was created before x and is still open when y is created). By
(S2⁺)(b), w is picked before x. So the picks occur in the order w, x, y, and while the coupling
is live, w, x and y are open upper neighbours of u. At the creation of y the vertex u has no
other open upper neighbour. If an upper neighbour y′ of u were created while the coupling is
live, u would be a neighbour of y′ with three open upper neighbours at that moment, contrary to
(S2⁺)(a) and to (S3⁺).

(b) The vertices w, x are open at the creation of y, the vertex y is open at the pick of w, and
u has upper neighbours; so none of them is a sink. A bound vertex and its partner are vertices x
and w of a coupling.

(c) Let (u₁, w₁, x) and (u₂, w₂, x) be live at the same moment, the first having started at the
creation of y₁ and the second at the creation of y₂, where y₁ = y₂ or y₁ was created before y₂. If
y₁ = y₂, then w₁ = w₂ by (S2⁺)(e). Otherwise the first coupling is live at the creation of y₂
(it started earlier and is live at a later moment), and x is one of the two open upper
neighbours of u₂ at that moment, the other one being w₂, created before x. By (S2⁺)(c), every
live coupling that binds x has the partner w₂; so w₁ = w₂.

(d) If (u, w, x) starts at the creation of y, then x is an open upper neighbour of the lower
neighbour u of y, and (S2⁺)(b) applies: x has no open upper neighbour, and x is picked before y.
In particular y is not an upper neighbour of x, since an upper neighbour of x is picked before x.
So x has no open upper neighbour after the creation of y either. Now let x be bound at some
moment, and let (u, w, x) be a coupling that is live at that moment, started at the creation of
y. Then x has been bound since the creation of y, and its present open upper neighbours were
created after y. Suppose that there are two, z₁ created before z₂. At the creation of z₂ the
vertex x is a bound neighbour of z₂ with the open upper neighbour z₁. This contradicts (S2⁺)(d),
and it contradicts (S3⁺).

(e) Suppose that a coupling (u′, w′, u) is live at some moment at which (u, w, x) is live, and
let (u, w, x) have started at the creation of y. If (u′, w′, u) started before the creation of
y, then u is bound at the creation of y, where it has the open upper neighbours w and x; this
contradicts (S2⁺)(d). Otherwise it started at the creation of y or later, and by (d) the vertex
u has no open upper neighbour at that moment; but u has the open upper neighbours w and x at the
creation of y, and w, x, y afterwards, by (a). ∎

**Lemma 9.13 (deleting a vertex).** If the two occurrences of a vertex r are deleted from a
schedule with sinks and couplings for H, the result is a schedule with sinks and couplings for
H − r.

*Proof.* Let σ be the given sequence and σ′ the new one. For vertices other than r the words
"lower" and "upper" mean the same in σ and in σ′, and at corresponding moments the open upper
neighbours of a vertex in σ′ are its open upper neighbours in σ other than r. Clearly (S1) holds
in σ′.

*Every coupling of σ′ is a coupling of σ that starts at the same creation.* Let (u, w, x) start
at the creation of y in σ′. In σ the vertex u has at that moment the open upper neighbours w, x
and possibly r. Now (S3⁺) would allow only one and (S2⁺)(a) allows at most two; so (S2⁺) holds
at the creation of y in σ, the open upper neighbours of u in σ are w and x, and (u, w, x) starts
at the creation of y in σ as well. The live period is the same in both sequences. Hence a vertex
that is bound in σ′ at some moment is bound in σ at that moment, and its partner in σ′ is a
partner in σ.

It follows that (C) holds in σ′. Let y ≠ r, and suppose first that (S3⁺) holds at the creation of
y in σ. Then it holds in σ′: the neighbours of y in H − r have been created, the pick of y still
follows its creation immediately, and a neighbour u of y has at most one open upper neighbour in
σ′, which is the vertex w_u of σ if there is one. So the requirements on the vertices w_u (no
open upper neighbour, not adjacent to y, pairwise different, not bound) and the requirement that
no neighbour of y is bound follow from the same requirements for σ.

Suppose now that (S2⁺) holds at the creation of y in σ, and let u be a lower neighbour of y in
H − r. Then (a), (b) and (d) for σ′ follow from the same conditions for σ, since open upper
neighbours and bound vertices of σ′ are such in σ; and (e) holds in σ′ because the couplings that
start at the creation of y in σ′ start there in σ. For (c), suppose first that u has exactly one
open upper neighbour v in σ′, and that v is bound in σ′ by a live coupling (u₁, w₁, v) of σ′; it
is a live coupling of σ, and w₁ ≠ r. In σ the open upper neighbours of u are v alone, or v and r.
If v is the only one, or the one created first, (c) for σ says that v is not bound in σ, a
contradiction. If r was created before v, (c) for σ says that every live coupling binding v has
the partner r; so w₁ = r, a contradiction. Suppose finally that u has two open upper neighbours
in σ′, w created before x. They are the open upper neighbours of u in σ. By (c) for σ, w is not
bound in σ, hence not in σ′; and every live coupling of σ that binds x has the partner w, so the
same is true in σ′. ∎

**Theorem 9.14.** Every finite graph that has a schedule with sinks and couplings is ω-forced.

*Proof.* We follow the proofs of Theorems 9.2 and 9.7; fix a schedule with sinks and couplings
for H. By Lemma 9.13 the induction and Case α are as before. In Case β the data are as in the
proof of Theorem 9.7 (rows n(v), sets S(v) for the open vertices that are not sinks, points
φ(v)), together with the families described in (I5) below.

A **live triple** is now a triple (u, w, y) such that w and y are two different open upper
neighbours of u and w is the first-created among the open upper neighbours of u. (If u has at
most two open upper neighbours, this is the notion used in the proof of Theorem 9.7. If u has
three, created in the order w, x, y, then (u, w, x) and (u, w, y) are live triples and (u, x, y)
is not.) Invariants (I1)–(I4) are as before, with this meaning of "live triple", and there is a
fifth invariant.

- **(I5)** Let x be a bound vertex, let w be its partner (Lemma 9.12(c)), and let (u_i, w, x),
  i ∈ I, be the live couplings that bind x, the i-th having started at the creation of y_i. Then
  there are finite sets e″ ⊆ ω and e′_i ⊆ ω (i ∈ I) and, for every c ∈ S(w), an uncountable set
  G_c ⊆ S(x), such that
  - (a) for all c ∈ S(w), all d ∈ G_c and all i ∈ I, the set S(u_i) ∩ N(c) ∩ N(d) is uncountable
    and ex(S(u_i) ∩ N(c) ∩ N(d)) = e′_i; moreover n(y_i) ∉ e′_i;
  - (b) ex(G_c) = e″ for all c ∈ S(w); and n(z) ∉ e″ for every open upper neighbour z of x.

The sets G_c, e″ and e′_i are part of the data; we call them the *family of x*. Whenever the set
S(w) of a partner is replaced by a subset, the families indexed by it are restricted to that
subset, which preserves (I5); we do not mention this again. The observations (A) and (B) take the
following form.

*(A) Removing countably many points.* If S(v) is replaced by a subset S′ with S(v) ∖ S′
countable, and, in case v is bound, every set G_c of the family of v is replaced by G_c ∩ S′,
then all invariants are preserved. For (I1)–(I4) the proof is as before; for a triple (v, w, y)
it does not matter which triples are live. For (I5) with x = v: the sets G_c ∩ S′ are
uncountable subsets of S′, (a) holds for their points, and ex(G_c ∩ S′) = ex(G_c) by (9.2). For
(I5) with v = u_i: the sets S(u_i) ∩ N(c) ∩ N(d) lose countably many points, so they remain
uncountable and their ex does not change, by (9.2). In all other cases (I5) mentions only the row
of v, or all points of S(v).

*(B) Passing to an uncountable subset.* If S(v) is replaced by an arbitrary uncountable subset,
the invariants are preserved except possibly: (I1) for the edges vz with z an open upper
neighbour of v; (I4) for the live triples of the form (v, w, y); (I5) for x = v, if v is bound;
and (I5) for the bound vertices x such that v = u_i for one of the live couplings (u_i, w, x)
that bind x. In particular:

*(B′) If v has no open upper neighbour and is not bound, then S(v) may be replaced by any
uncountable subset.* Indeed there is no edge vz and no live triple (v, w, y) as in (B), and v is
not the first vertex of a live coupling, because such a vertex has open upper neighbours
(Lemma 9.12(a)).

**Creation of a vertex y at which (S2⁺) holds.** Let L be the set of lower neighbours of y; they
are open, and y has no other neighbour that has been created. For u ∈ L let O(u) be the set of
open upper neighbours of u at this moment. Let L₁ and L₂ be the sets of those u ∈ L for which
O(u) has one, respectively two elements; by (S2⁺)(a), O(u) = ∅ for the other u ∈ L. For
u ∈ L₁ ∪ L₂ let w_u be the element of O(u) that was created first, and for u ∈ L₂ let x_u be the
other one. So the couplings that start now are the triples (u, w_u, x_u) with u ∈ L₂. We note:

- (P1) No element of a set O(u), u ∈ L, belongs to L or is adjacent to y. Indeed such a vertex
  is picked before y by (S2⁺)(b), whereas a vertex of L is picked after y by (S1); and the
  neighbours of y that have been created are the vertices of L.
- (P2) The elements of the sets O(u), u ∈ L, have no open upper neighbour, by (S2⁺)(b). In
  particular none of them belongs to L₁ ∪ L₂.
- (P3) The vertices w_u, u ∈ L₁ ∪ L₂, are not bound, by (S2⁺)(c). So by (P2) and (B′) each of
  the sets S(w_u) may be replaced by any uncountable subset.

*Step 1.* For every u ∈ L₁ ∪ L₂, one after the other: as in Step 1 of the proof of Theorem 9.2,
replace S(w_u) by an uncountable subset on which the map c ↦ ex(S(u) ∩ N(c)) is constant, and
let e_u be the constant. This is allowed by (P3). The constants are not spoilt by later
replacements, in this step or in the next one: the sets S(w_u) only shrink, and the sets S(u)
with u ∈ L₁ ∪ L₂ are not changed in Steps 1 and 1′, because by (P2) these vertices are not among
the vertices w_{u′}.

*Step 1′.* Let Π be the set of the pairs (w_u, x_u), u ∈ L₂, and for (w, x) ∈ Π let U(w, x) be
the set of all u ∈ L₂ with (w_u, x_u) = (w, x). By (S2⁺)(e), if (w, x) and (w′, x′) are different
pairs of Π, then x ≠ w′, x′ ≠ w and x ≠ x′. Treat the pairs (w, x) ∈ Π one after the other, as
follows.

By (S2⁺)(c), every coupling binding x that is live at this moment has the partner w. If x is
bound, let (G⁰_c)_{c∈S(w)}, e′_i (i ∈ I) be its family; if x is not bound, let I = ∅ and
G⁰_c = S(x) for every c ∈ S(w). Fix c ∈ S(w). For u ∈ U(w, x) the triple (u, w, x) is live,
because O(u) = {w, x} and w was created first. By (I4) there is a finite set e with n(x) ∉ e and
ex(S(u) ∩ N(c)) = e, so by (9.1) all but countably many points of X ∩ V_{n(x)} are heavy to
S(u) ∩ N(c). Let T_c be the set of the points d ∈ G⁰_c that are heavy to S(u) ∩ N(c) for every
u ∈ U(w, x). Then G⁰_c ∖ T_c is countable, so T_c is uncountable. For d ∈ T_c and u ∈ U(w, x)
the set S(u) ∩ N(c) ∩ N(d) is a slice, and the map

> d ↦ (ex(S(u) ∩ N(c) ∩ N(d)))_{u∈U(w,x)}

takes only countably many values on T_c. Choose an uncountable set G¹_c ⊆ T_c on which it is
constant, and let (e′_u(c))_{u∈U(w,x)} be its value there. Now the map

> c ↦ ((e′_u(c))_{u∈U(w,x)}, ex(G¹_c))

takes only countably many values on S(w). Choose an uncountable set S′ ⊆ S(w) on which it is
constant, with value ((e′_u)_{u∈U(w,x)}, e″), and replace S(w) by S′; this is allowed by (P3). The
new family of x consists of the sets G_c = G¹_c for c ∈ S′, the set e″, the sets e′_i for i ∈ I,
and the sets e′_u for the new couplings (u, w, x), u ∈ U(w, x).

The treatment of another pair (w′, x′) ∈ Π changes only the set S(w′) and the family of x′. Here
w′ is not x (by (S2⁺)(e)), not a vertex of L (by (P1)) and x′ ≠ x; so the set S(x), the sets
S(u) with u ∈ L, and the family of x are not changed, except that the family is restricted if
w′ = w.

*Step 2.* Choose n(y) ∈ R larger than all rows used so far and outside the following finite
sets: ex(S(u)) for u ∈ L; e_u for u ∈ L₁ ∪ L₂; e′_u for u ∈ L₂; and the set e″ of the family of
x, for every bound vertex x ∈ L. Let S(y) be the set of all points of X ∩ V_{n(y)} that are
heavy to S(u) for every u ∈ L; it is uncountable by (9.1).

*Verification.* (I1) holds for the edges uy, u ∈ L, by definition; (I2) and (I3) say nothing
new. The triples that are live now and were not live before are the triples (u, w_u, y) with
u ∈ L₁ ∪ L₂ (for u ∈ L₂ the triple (u, x_u, y) is not live), and (I4) holds for them with
e = e_u. For (I5), consider first a pair (w, x) ∈ Π. The live couplings that bind x are now those
with index in I and the couplings (u, w, x), u ∈ U(w, x), which started at the creation of y.
Let c ∈ S(w) and d ∈ G_c. For i ∈ I, (a) holds because G_c ⊆ G⁰_c, and because S(u_i) has not
been changed: the sets changed in Steps 1 and 1′ belong to vertices without open upper
neighbour, and u_i has three (Lemma 9.12(a)). For u ∈ U(w, x), the set S(u) ∩ N(c) ∩ N(d) is
uncountable since d ∈ T_c, its ex is e′_u, and n(y) ∉ e′_u by Step 2. For (b), ex(G_c) = e″, and
x has no open upper neighbour: it had none before by (P2), and y is not adjacent to x by (P1).
Consider next a bound vertex x ∈ L. By (P1) it is not one of the vertices x_u, so its family has
at most been restricted; y is a new open upper neighbour of x, and n(y) ∉ e″ by Step 2. For all
other bound vertices nothing has changed, by (B′) and (P3).

**Pick of a vertex v that is not a sink.** All neighbours of v have been created, the upper ones
have been picked and the lower ones are open; by (C) no neighbour of v is bound. Choose any
c = φ(v) ∈ S(v); as before, (I3) holds for the edges at v. Let B_v be the set of the vertices
that are bound with partner v at this moment; by Lemma 9.12(c) they are not bound after the pick
of v. No lower neighbour of v belongs to B_v. Change the sets as follows.

1. For every lower neighbour u of v replace S(u) by S(u) ∩ N(c). This set is uncountable by
   (I1), and (I2) now holds for the edge uv.
2. For every x ∈ B_v replace S(x) by the set G_c of its family.
3. For every lower neighbour u of v and every open upper neighbour z ≠ v of u, remove from S(z)
   the points that are not heavy to the new set S(u); and for every x ∈ B_v and every open upper
   neighbour z of x, remove from S(z) the points that are not heavy to the new set S(x).

We show that in 3 only countably many points are removed each time, so that 3 consists of
changes as in (A), and that all invariants hold afterwards. (As prescribed in (A), when points
are removed from the set S(z) of a vertex z that is bound, the sets G_c of the family of z are
intersected with the new set S(z).) In what follows "before" refers to the moment just before the
pick.

*Claim 1. If z ≠ v is an open upper neighbour of a lower neighbour u of v, then v was created
before z. Hence before the pick v was the first-created open upper neighbour of u, and (u, v, z)
was a live triple.* Neither v nor z is a sink. If z was created before v, then at the creation of
v condition (S2⁺) held, and z was an open upper neighbour of the lower neighbour u of v; by
(S2⁺)(b), z is picked before v, which is not the case.

*Claim 2. Suppose that after the pick a lower neighbour u of v has two open upper neighbours, x
created before y′. Then u has no further open upper neighbour, the coupling (u, v, x) started at
the creation of y′, and it was live before the pick; in particular x ∈ B_v.* Before the pick v,
x and y′ were open upper neighbours of u, and by Claim 1 they were created in the order v, x, y′.
At the creation of the last-created open upper neighbour of u condition (S2⁺) held, so u had at
most two open upper neighbours then, by (S2⁺)(a); hence y′ is the last one, there is no fourth,
and at the creation of y′ the open upper neighbours of u were exactly v and x.

*The changes 1.* By (B) we have to examine, for every lower neighbour u of v: (I1) for the edges
uz with z an open upper neighbour of u; (I4) for the live triples (u, w, y′); and (I5) for the
bound vertices x such that u = u_i for a live coupling (u_i, w, x). (The vertex u itself is not
bound.) For (I1): by Claim 1 and (I4) there is a finite set e with n(z) ∉ e and
ex(S(u) ∩ N(c′)) = e for all c′ ∈ S(v), where S(u) is the old set. For c′ = c this says that
n(z) is not in ex of the new set S(u), so by (9.1) all but countably many points of X ∩ V_{n(z)}
are heavy to it. Hence the first half of 3 removes countably many points from S(z) and restores
(I1) for uz. For (I4): by Claim 1, before the pick every live triple with first vertex u had the
form (u, v, z), and none of these is live after the pick. The triples with first vertex u that
are live after the pick are new; by Claim 2 there is at most one, (u, x, y′), and then (u, v, x)
was a live coupling binding x ∈ B_v that started at the creation of y′. By (I5)(a) for x before
the pick there is a finite set e′ with n(y′) ∉ e′ such that ex(S(u) ∩ N(c) ∩ N(d)) = e′ for all
d ∈ G_c, where S(u) is the old set. After the pick the set of u is S(u) ∩ N(c) and the set of x
is contained in G_c; so (I4) holds for (u, x, y′) with e = e′. For (I5): if u = u_i for a live
coupling (u_i, w, x), then by Lemma 9.12(a) the upper neighbour v of u_i that is picked now is w;
so this coupling ends now, x ∈ B_v, and x is not bound after the pick.

*The changes 2.* Let x ∈ B_v. By (B) we have to examine (I1) for the edges xz with z an open
upper neighbour of x, (I4) for the live triples (x, w′, y′), and (I5) for the bound vertices x″
such that x = u_i for a live coupling (u_i, w″, x″); x itself is not bound after the pick. By
Lemma 9.12(d), x has at most one open upper neighbour. So there is no live triple (x, w′, y′),
and x is not the first vertex of a live coupling (Lemma 9.12(a)). If x has an open upper
neighbour z, then n(z) ∉ e″ = ex(G_c) by (I5)(b); so by (9.1) all but countably many points of
X ∩ V_{n(z)} are heavy to G_c, the second half of 3 removes countably many points from S(z), and
(I1) holds for xz. (By (9.2) it does not matter, here and in the changes 1, that 3 may remove
countably many points from the new sets S(u) and S(x) themselves: heaviness to a slice is not
affected by the removal of countably many of its points.)

*The lower neighbours of the vertices of B_v.* Let x ∈ B_v and let t be an open lower neighbour
of x. The new set S(x) is a subset of the old one, so each of its points is heavy to the old set
S(t). If S(t) has been changed otherwise than as in (A), then t is a lower neighbour of v or
t ∈ B_v, and (I1) for the edge tx is among the instances restored in the changes 1 (with u = t,
z = x), respectively in the changes 2 (with t in the role of x and z = x).

*The remaining instances of (I5).* Let x″ be bound after the pick, with partner w″ ≠ v and live
couplings (u_i, w″, x″). The set S(x″) has only been changed as in (A): x″ is not a neighbour of
v by (C), and x″ ∉ B_v. No set S(u_i) has been changed otherwise than as in (A): u_i is not a
lower neighbour of v, since by Lemma 9.12(a) the first upper neighbour of u_i that is picked
after the start of the coupling is w″ ≠ v; and u_i ∉ B_v by Lemma 9.12(e). The open upper
neighbours of x″ are the same as before. So (I5) holds for x″.

**Creation and pick of a sink y.** As in the proof of Theorem 9.7, with the following additions.
By (S3⁺) no neighbour of y and no vertex w_u is bound. In the first step, the replacement of
S(w_u) is allowed by (B′). In the second step, S(u) is replaced by S(u) ∩ N(d) for the neighbours
u of y; by (B) we have to examine, in addition to what was examined there, (I5) for x = u, which
is void because u is not bound, and (I5) for the bound vertices x such that u = u_i for a live
coupling binding x; there is none, because u has at most one open upper neighbour and u_i has
three (Lemma 9.12(a)). The vertex y is not open after this step, so (I5)(b) says nothing about
it.

*End.* As before. ∎

*Remark (what the conditions are for).* Conditions (S2⁺)(a) and (b) are (S2), with "at most two"
instead of "at most one"; (b) is used in Claim 1, and it allows the thinning of the sets S(w_u)
in Steps 1 and 1′. The vertex x of a coupling must have no open upper neighbour z at the start,
because the row of z was chosen before the sets G_c existed, and S(z) need not consist of points
that are heavy to G_c; an upper neighbour of x that is created later gets a row outside
e″ = ex(G_c), which is why this set is made independent of c. Condition (C) protects the sets
S(x) of the bound vertices, and (S2⁺)(c) does the same in Steps 1 and 1′: a bound vertex x is
only used there as the third vertex of a new coupling (u, w, x) with the same partner w, in which
case its family is thinned and not its set. Two couplings (u, w, x), (u′, w′, x) with different
partners would again require a choice for pairs (c, c′) ∈ S(w) × S(w′); this is excluded by (c)
and (e). Condition (d) is needed because for a bound lower neighbour u of y with an open upper
neighbour z the triple (u, z, y) would be live, and (I4) for it does not survive the replacement
of S(u) by a set G_c. Condition (C) cannot be dropped from the theorem, if ZFC is consistent:
without it, the Andrásfai graph And(4), with its vertices numbered as in
`data/no_schedule_11.txt`, would have the sequence

> c0 c1 c2 c3 c4 c5 c8 p8 c9 p9 c6 c10 p10 p4 p5 p6 c7 p7 p0 p1 p2 p3,

which satisfies (S1), and (S2⁺) or (S3⁺) at every creation (the coupling (0, 4, 5) starts at the
creation of 6, and 8 is a sink); condition (C) fails when 10, a neighbour of the bound vertex 5,
is picked before 4. And(4) is not ω-forced under CH (Corollary 10.4). The self-test of
`scripts/couplings.py` checks this sequence with and without condition (C).

**Proposition 9.15 (properties).** (a) If H has a schedule with sinks and couplings, then so has
every induced subgraph of H, and so has the disjoint union of H with any graph that has one.

(b) Let a schedule with sinks and couplings for H be given. Orient every edge of H from its
lower end to its upper end, and write a ≺ b if a is created before b. Then no arc x → y is
accompanied by another directed path from x to y, and there are no five distinct vertices
u, a, b, c, z with

> u → a, u → b, u → c, a → z, b → z, a ≺ c, b ≺ c and c ≺ z.

In particular the orientation is a Hasse orientation without triple diamond.

*Proof.* (a) Lemma 9.13; for a disjoint union write one sequence after the other. (No vertex of
the first graph is open or bound when the vertices of the second are created and picked.)

(b) Arcs go from earlier to later creation, so the orientation is acyclic. Suppose that x → y is
an arc and x → z₁ → ⋯ → z_k → y a directed path, k ≥ 1. As in the proof of Proposition 9.8(b),
when y is created, z₁ is an open upper neighbour of its lower neighbour x, and z₁ is picked after
y. This contradicts (S2⁺)(b). If (S3⁺) holds at the creation of y, then (S3) holds there, and the
contradiction is as in the proof of Proposition 9.8(b).

Suppose that u, a, b, c, z are as displayed, a being created before b. By (S1), a and b are
picked after z, which is created after c. So when c is created, a and b are open upper neighbours
of its lower neighbour u. Then (S3⁺) fails at the creation of c, so (S2⁺) holds; by (S2⁺)(a) the
open upper neighbours of u at that moment are exactly a and b, and the coupling (u, a, b) starts.
It is live until the pick of a, so b is bound from the creation of c to the pick of a. But z is
created after c and picked before a, and b is a neighbour of z. This contradicts (C). A triple
diamond u → w_i → z (i = 1, 2, 3) is the special case in which c is the last-created of the three
vertices w_i and a, b are the other two (then c ≺ z because c → z). ∎

We do not claim that the graphs with a schedule with sinks and couplings are closed under the
deletion of edges, nor under one-sums; since the ω-forced graphs are closed under subgraphs,
disjoint unions and one-sums, this does not matter for the applications.

**Fact 9.16 (computer search: 14 vertices).**
(a) Of the 263 036 202 two-connected triangle-free graphs with 14 vertices, 262 914 179 have a
    schedule with sinks.
(b) Of the remaining 122 023 graphs, 121 254 have no Hasse orientation without triple diamond.
(c) The other 769 graphs have a Hasse orientation without triple diamond; an exhaustive search
    finds no schedule with sinks for them. Of these 769 graphs, 758 have a schedule with sinks
    and couplings. For the remaining 11 graphs an exhaustive search finds none.

The graphs were generated with `geng -t -C 14`, in 512 parts. For every graph the program
`scripts/orientc.c` looked for a Hasse orientation without triple diamond; for the graphs that
have one, `scripts/sinkc.c` looked for a schedule with sinks, and every sequence found was
checked against (S1), (S2), (S3) by `scripts/checkc.c`, as for Fact 9.10. So for the positive
part of (a) no search has to be trusted to be exhaustive. Two other things have to be trusted, or
repeated. The first is that `geng` generates all two-connected triangle-free graphs with 14
vertices; their number agrees with the sequence A345246 of the OEIS, which was contributed by the
author of `geng`. The second is that the run was carried out as described, because the
262 914 179 sequences are not stored. The file `data/census_14_parts.txt` gives the numbers for
each of the 512 parts, and `data/README.md` gives the commands, so that any part can be repeated
and compared; the whole run takes about three hours on eight cores. Two of the referees repeated
15 of the 512 parts between them, with 4 786 155 graphs, among them the largest part
(`review/REPORT_J.md`, `review/REPORT_M.md`).

Statement (b) rests on exhaustive searches over orientations. The 121 254 graphs are listed in
`data/no_orientation_14.g6.gz`. The result of `scripts/orientc.c` was confirmed as follows. For
116 964 of the graphs the deletion of a suitable vertex leaves a graph isomorphic to one of the
1 815 graphs of Fact 9.10 (`scripts/critical.py`), and a graph that contains a graph without
Hasse orientation without triple diamond has none. The other 4 290 graphs were examined with the
independent program `scripts/orientations.py`. In addition two of the referees tested all 121 254
graphs with programs of their own, with the same result: `review/referee_J/cycles.cpp`, a program
of a different kind, based on chordless cycles (`review/REPORT_J.md`), and
`review/referee_K/korient.c` (`review/REPORT_K.md`). With the latter the list of the 4 290 graphs
was also computed again, without the isomorphism test of `scripts/critical.py`. Of the 121 254
graphs, 62 414 are not cover graphs, and 58 840 are cover graphs every Hasse orientation of which
contains a triple diamond.

For (c), the 769 graphs are listed in `data/couplings_14.txt`, 758 of them with a sequence found
by `scripts/couplec.c`. Every one of these sequences is verified against the definition by
`scripts/couplings.py`, and by Proposition 9.15(b) it also exhibits a Hasse orientation without
triple diamond. The 11 remaining graphs are listed in `data/open_14.txt`, each with an admissible
order (§10), which exhibits such an orientation and is verified by `scripts/admissible.py`. So
the positive statements of (c) can again be checked without trusting a search. The two negative
statements of (c) rest on exhaustive searches. That the 769 graphs have no schedule with sinks
was found by three programs (`scripts/sinkc.c`, `scripts/sinkplain.c`, and `scripts/couplec.c`
with the option `-s`). For 753 of the 769 graphs it also follows from Proposition 9.11: each of
the 769 graphs has between 2 and 24 Hasse orientations without triple diamond, and for these 753
every one of them contains a vertex with three out-neighbours any two of which have a common
descendant (`scripts/orientations.py linked`). That the 11 graphs have no schedule with sinks and
couplings was found by `scripts/couplec.c`, and again by a second exhaustive search of the same
kind, which one of the referees wrote from the definition without reading that program
(`review/REPORT_K.md`, `review/referee_K/ksearch.c`). Both negative statements were confirmed by
another referee with a program that encodes the definitions as a satisfiability problem and
shares no code with ours (`review/REPORT_J.md`, `review/referee_J/sat.cpp`): it finds a schedule
with sinks for none of the 769 graphs, and a schedule with sinks and couplings for exactly
the 758. The partition relations proved in this note and the classification of Theorem 11.2 do
not depend on these two negative statements. They enter only into the words "758 further ones" of
Theorem F and into the remarks that compare the methods, and they say where the methods of this
section stop. As a test of the program, and in accordance with Proposition 9.15(b),
`scripts/couplec.c` finds no sequence for any of the 1 852 triangle-free graphs with at most 13
vertices that have no Hasse orientation without triple diamond.

## 10. A limit under CH: Hasse orientations without triple diamonds

An acyclic orientation of a graph is a **Hasse orientation** if no arc x → y is accompanied by
another directed path from x to y. A finite graph has a Hasse orientation if and only if it is a
*cover graph*, i.e. the graph of the Hasse diagram of a finite partially ordered set: if D is a
Hasse orientation, the reflexive-transitive closure of D is a partial order whose covering pairs
are exactly the arcs of D; conversely, orient the Hasse diagram upwards. A **triple diamond** in
an orientation consists of two vertices u, z and three vertices w₁, w₂, w₃ with u → w_i → z for
i = 1, 2, 3.

**Theorem 10.1 (CH).** Assume the continuum hypothesis. Then there is a graph Γ on ω × ω₁ such
that, with V_n = {n} × ω₁,
(i) (Γ, (V_n)_{n<ω}) is a tight row system with independent rows;
(ii) the orientation of Γ in which every edge is directed from its end in the lower row to its
end in the higher row has no arc x → y accompanied by another directed path from x to y, and has
no triple diamond.

**Corollary 10.2 (CH).** Under CH every ω-forced graph has a Hasse orientation without triple
diamond. In particular it is a cover graph, and it is triangle-free.

*Proof of the corollary.* An ω-forced graph H is contained in the graph Γ of Theorem 10.1. The
orientation of Γ restricted to a copy of H is acyclic, because arcs go to higher rows, and a
directed path or a triple diamond of the copy is one of Γ. ∎

*Proof of Theorem 10.1.* The point (n, α) has *row* n and *column* α. A **pattern** is a countable
set P ⊆ ω × ω₁ such that P ∩ V_n is infinite for infinitely many n. There are ℵ₁^{ℵ₀} = 2^{ℵ₀} = ℵ₁
countable subsets of ω × ω₁ (by CH), so the patterns can be enumerated as P_ν, ν < ω₁. Order the
points by column first and row second: x′ = (m′, β′) *precedes* x = (m, β) if β′ < β, or β′ = β
and m′ < m. This is a well-ordering in which every point has only countably many predecessors.

We define, by recursion along this well-ordering, a set N⁺(x) for every point x = (m, β), such
that every element of N⁺(x) has a row greater than m and a column smaller than β. We write
x → y for y ∈ N⁺(x), and D(p) for the set of points q ≠ p that can be reached from p by a
directed path; D(p) is known as soon as N⁺ is defined for p and its predecessors. The recursion
maintains:

- (i′) N⁺(x) contains at most one point of each row;
- (ii′) N⁺(x) ∩ N⁺(x′) is finite whenever x′ precedes x.

By (i′), D(p) ∩ V_n is finite for every p and n: a directed path from p to a point of V_n is
determined by the set of rows it visits.

Let x = (m, β) and suppose N⁺ is defined for all predecessors of x. Let ν₀, ν₁, … be an
enumeration (finite or of type ω) of the set of all ν < β with P_ν ⊆ ω × β, and let x′₀, x′₁, …
be an enumeration of the predecessors of x. Choose points p_j ∈ P_{ν_j} recursively such that

- (a) the row of p_j is greater than m and greater than the rows of all p_i, i < j;
- (b) p_j ∉ D(p_i) for all i < j;
- (c) p_j ∉ N⁺(x′_i) for all i < j;
- (d) there are no i < i′ < j and no point z with z ∈ N⁺(p_i) ∩ N⁺(p_{i′}) ∩ N⁺(p_j).

This is possible. The set Z = ⋃_{i<i′<j} (N⁺(p_i) ∩ N⁺(p_{i′})) is finite by (ii′). Choose a row n
that is greater than m, greater than the rows of the p_i (i < j) and greater than the rows of the
points of Z, and such that P_{ν_j} ∩ V_n is infinite. A point of V_n cannot violate (d), because
every q with z ∈ N⁺(q) lies in a row below that of z. Conditions (b) and (c) exclude only
finitely many points of V_n, by (i′). So p_j can be taken in P_{ν_j} ∩ V_n. Put
N⁺(x) = {p₀, p₁, …}. Then (i′) holds by (a), and (ii′) holds because N⁺(x) ∩ N⁺(x′_i) ⊆
{p₀, …, p_i} by (c). All points p_j have columns smaller than β.

Let Γ be the graph in which x and y are adjacent if y ∈ N⁺(x) or x ∈ N⁺(y). Every edge joins two
different rows, the rows are independent, and the orientation of (ii) is x → y for y ∈ N⁺(x).

*Tightness.* Let A ⊆ ω × ω₁ be large, and let n₀ be a row with A ∩ V_{n₀} uncountable. For each of
the infinitely many rows n > n₀ with A ∩ V_n uncountable choose a countably infinite subset of
A ∩ V_n; the union P of these sets is a pattern, say P = P_ν, and P ⊆ ω × β₀ for some β₀ < ω₁.
Choose x = (n₀, β) ∈ A with β > ν and β > β₀. Then ν is one of the indices ν_j in the definition
of N⁺(x), so N⁺(x) contains a point of P ⊆ A. Hence A is not independent.

*No shortcut.* Suppose x → y and x → z₁ → ⋯ → y, a directed path of length at least 2. Then
z₁ = p_i and y = p_j in the enumeration of N⁺(x); the row of y is greater than the row of z₁, so
i < j by (a); and y ∈ D(p_i), contradicting (b).

*No triple diamond.* Suppose u → w_k → z for three points w₁, w₂, w₃. They are p_i, p_{i′}, p_j in
the enumeration of N⁺(u), for some i < i′ < j, and z ∈ N⁺(p_i) ∩ N⁺(p_{i′}) ∩ N⁺(p_j),
contradicting (d). ∎

*Remarks.* (1) *What is taken from the literature.* The recursion is that of Erdős and Hajnal
[EH71, proof of Theorem 1/A], who prove ω₁·ω ↛ (ω₁·ω, 3)² under GCH in this way: the points are
well-ordered by column first, every point x receives a set f(x) of points in higher rows and
earlier columns, with at most one point in each row, which meets every earlier countable set of
the relevant kind and is independent in the graph built so far; the independence makes the graph
triangle-free. (For ω × ω₁ their proof needs only CH. The existence of f(x) is only outlined
there.) Howe, Huffman, Kohlmeyer and Kruer [HHKK1, §4] use a recursion of the same kind on ω₁²,
with further rules, to exclude an ordered octahedron; the word "pattern" and the proof of
tightness above are theirs (their Lemma 4.2; their patterns have infinitely many points in every
row that they meet, ours in infinitely many rows, which makes no difference to the argument).
They describe their construction as an instance of the nested-interval method of [BH87] and
[CGW]; we could not consult [BH87]. S. Mele's Lean development [Me] of Baumgartner's statement
about K_{ℵ₀,ℵ₀} uses, according to its README, a recursion of this kind with the additional rule
that every set is almost disjoint from the earlier ones, which is our (ii′) and (c); there it
serves to exclude K_{ℵ₀,ℵ₀}. A rule of this kind is also in [CGW, §3]: in the proof given there
that a stick principle implies κ⁺ ↛ (κ⁺, (κ : 2))², which according to [CGW] combines a method of
Takahashi with an argument of Todorčević, sets B_α ⊆ α are chosen by recursion so that they are
pairwise almost disjoint and so that B_α meets every earlier set of a guessing sequence that is
not covered by fewer than κ of the sets chosen before. What is added here: rule (b), which
strengthens "independent" to "no point is reachable from another"; rule (d), for which (c) is
needed; and the consequence, Corollary 10.2. We have not found cover graphs in the literature on
ordinal partition relations.
(2) A diamond u → w₁, w₂ → z cannot be excluded in this way, and it should not be: every Hasse
orientation of the Wagner graph contains one (computer search; there are 64), and the Wagner
graph is ω-forced.

**Fact 10.3 (computer search).**
(a) The Grötzsch graph has no Hasse orientation, i.e. it is not a cover graph.
(b) The Andrásfai graph And(4) has exactly 176 Hasse orientations, and every one of them contains
    a triple diamond.

Statement (a) is known: by a theorem of Lih, Lin and Tong [LLT], which we quote from
[LLLT, Theorem 7], the generalized Mycielskian M_m(C_n) is a cover graph if and only if n is
even, and the Grötzsch graph is M₁(C₅). By contrast And(4) is a cover graph, as is every graph
whose chromatic number is smaller than its girth ([LLLT, Theorem 1], where the result is
attributed to Aigner and Prins and to Pretzel and Youngs); so (b) is an obstruction of a
different kind. The program `scripts/orientations.py` verifies (a) and (b) in two ways, by a
backtracking search and by brute force over all 2²⁰, respectively 2²², orientations.

**Corollary 10.4.** Under CH, ω₁·ω ↛ (ω₁·ω, H)² when H is the Grötzsch graph or the Andrásfai
graph And(4), and more generally when H has no Hasse orientation without triple diamond. Under
MA(ℵ₁) the relation holds for every finite H (Proposition 6.1(b)). So for these graphs the
relation ω₁·ω → (ω₁·ω, H)² is independent of ZFC (if ZFC is consistent), although they are
triangle-free. By contrast, ω₁² → (ω₁·ω, H)² is a theorem of ZFC for both graphs: for the Grötzsch
graph by Corollary D, and for And(4) by Theorem A, because And(4) is 3-colourable (give the
vertex i ∈ {0, 1, …, 10} the colour i mod 3; the differences between the ends of an edge are
1, 4, 7 and 10, none of which is divisible by 3).

In particular it cannot be proved in ZFC (if ZFC is consistent) that every finite triangle-free
graph is ω-forced.

*Remark (an infinite family).* By a theorem of Lai, Lih, Lin and Tong, which we quote and have
not verified, the Mycielskian M(G) of a graph G is a cover graph if and only if G is bipartite
[LLLT, Theorem 8, the case m = 1]. Hence, under CH, M(G) is not ω-forced for any non-bipartite
graph G (Corollary 10.2), although M(G) is triangle-free when G is. If moreover G is ω-forced, for
instance an odd cycle C_{2k+1} with k ≥ 2, then ω₁² → (ω₁·ω, M(G))² is a theorem of ZFC by
Corollary D. So for the infinitely many graphs H = M(C_{2k+1}), k ≥ 2, the relation
ω₁·ω → (ω₁·ω, H)² is independent of ZFC, while ω₁² → (ω₁·ω, H)² is a theorem of ZFC. The Grötzsch
graph is the case k = 2. That M(C_{2k+1}) is not a cover graph we have checked by computer for
k = 2 and k = 3 only (`scripts/orientations.py examples`); for k ≥ 4 the statement rests on the
quoted theorem.

### Admissible orders

The proof of Theorem 10.1 gives more than is stated in (ii), and the surplus is the counterpart,
under CH, of condition (C) of Theorem 9.14.

**Definition (admissible orders).** Let H be a finite graph. A linear order ≺ of V(H) is
**admissible** if the orientation in which every edge is directed from its ≺-smaller end to its
≺-larger end has the following two properties:

- **(L1)** no arc x → y is accompanied by another directed path from x to y;
- **(L2)** there are no five distinct vertices u, a, b, c, z with u → a, u → b, u → c, a → z,
  b → z, a ≺ c, b ≺ c and c ≺ z.

In (L2) the vertex c need not be adjacent to z: a third out-neighbour of u must not lie between
the two middle vertices of a diamond u → a, b → z and its top z. If c → z, the five vertices form
a triple diamond, and every triple diamond is of this form, c being the largest of its three
middle vertices. So the orientation induced by an admissible order is a Hasse orientation without
triple diamond. The converse fails for a given orientation: the orientation

> u → a, b, c;  a → p, q, a′;  b → p, r, b′;  c → q, r, c′;  a′ → r;  b′ → q;  c′ → p

of a graph with 10 vertices and 15 edges is a Hasse orientation without triple diamond, and no
linear order inducing it is admissible. (The diamonds u → a, b → p, u → a, c → q and
u → b, c → r have the third out-neighbours c, b and a of u, and c ≺ p, b ≺ q, a ≺ r because of
the paths c → c′ → p, b → b′ → q, a → a′ → r. So (L2) requires that c precedes a or b, that b
precedes a or c, and that a precedes b or c; the last of the three vertices a, b, c violates
this.) We do not know a *graph* that has a Hasse orientation without triple diamond and no
admissible order (Fact 10.7 and Question 11.4(2)).

**Lemma 10.5.** The class of the finite graphs that have a Hasse orientation without triple
diamond and the class of the finite graphs that have an admissible order are closed under
subgraphs, disjoint unions and one-sums. Consequently a finite graph belongs to one of these
classes if and only if each of its blocks does.

*Proof.* Subgraphs: restrict the orientation, respectively the order; the deletion of vertices or
edges creates no directed path and no configuration as in (L2). Disjoint unions are clear. Let H
be a one-sum of H₁ and H₂ with common vertex v. A directed path of H between two vertices of H_i
lies in H_i, because a path that leaves H_i through v cannot return. For orientations, take the
union of the two orientations: a directed cycle, an arc together with another directed path
between its ends, and a triple diamond are each contained in H₁ or in H₂. For orders, let ≺_i be
an admissible order of H_i, and let ≺ be the following linear order of V(H): first the vertices
that precede v in ≺₁ or in ≺₂ (those of H₁ in the order ≺₁, then those of H₂ in the order ≺₂),
then v, then the vertices of H₁ that follow v, in the order ≺₁, and finally the vertices of H₂
that follow v, in the order ≺₂. It induces ≺_i on V(H_i), so the induced orientation is the union
of the two orientations and (L1) holds. Suppose that u, a, b, c, z are as in (L2). The vertex z
is adjacent to a and to b, which are different, so one of them is not v, and z lies in the same
H_i as that vertex. If u ≠ v, then a, b, c lie in the same H_i as u, hence so does z, and (L2)
fails for ≺_i. Let u = v. If a and b were in different graphs H_i, their common neighbour z would
be v = u, which is impossible because u → a → z. So a, b, z lie in one graph H_i, and c, which
follows v, lies in the other one, since otherwise (L2) fails for ≺_i. If i = 1, then c follows
all vertices of H₁, in particular z; if i = 2, then c precedes a. Both contradict the choice of
u, a, b, c, z. The last statement follows, since a graph is obtained from its blocks (and
isolated vertices) by disjoint unions and one-sums. ∎

**Proposition 10.6.** (a) (CH) The graph Γ of Theorem 10.1 has, in addition to (i) and (ii), the
following property: (iii) if u → a, u → b and u → c, where a ≠ b and the rows of a and b are
below the row of c, then every point z with a → z and b → z lies in a row below the row of c.

(b) (CH) Every ω-forced graph has an admissible order.

(c) (ZFC) If H has a schedule with sinks and couplings, then the order in which the vertices of
H are created is admissible.

*Proof.* (a) In the enumeration N⁺(u) = {p₀, p₁, …} of the proof of Theorem 10.1 let a = p_i,
b = p_{i′} and c = p_j; we may assume i < i′. By rule (a) the rows increase with the index, so
i′ < j. When p_j was chosen, its row was taken greater than the rows of all points of the set Z,
which contains N⁺(p_i) ∩ N⁺(p_{i′}).

(b) Let H be a subgraph of Γ, and let ≺ be a linear order of V(H) such that x ≺ y whenever the
row of x is below the row of y. Adjacent vertices lie in different rows, so the orientation
induced by ≺ is the restriction of the orientation of Γ, and (L1) follows from (ii). Suppose that
u, a, b, c, z are as in (L2). The points a, b, c ∈ N⁺(u) lie in three different rows, by (i′);
since a ≺ c and b ≺ c, the rows of a and b are below the row of c. By (iii) the row of z is below
the row of c, so z ≺ c, a contradiction.

(c) This is Proposition 9.15(b). ∎

So for a finite graph H, with 9.14 and 10.6:

> H has a schedule with sinks and couplings ⟹ H is ω-forced (ZFC) ⟹ H has an admissible order
> (under CH) ⟹ H has a Hasse orientation without triple diamond.

**Fact 10.7 (computer search).** Every graph with at most 14 vertices that has a Hasse
orientation without triple diamond has an admissible order.

By Lemma 10.5 it suffices to consider two-connected graphs. For those with a schedule with sinks
and couplings this is Proposition 10.6(c); by Theorem 11.1 and Fact 9.16 this leaves the 11
graphs of Fact 9.16(c), for which `data/open_14.txt` gives an admissible order
(`scripts/admissible.py check` verifies the orders against (L1) and (L2); the program
`scripts/admissible.c` decides for a given graph whether it has an admissible order). So
admissible orders do not decide these 11 graphs. The same program finds an admissible order for
each of the 128 015 graphs with 15 vertices that have a Hasse orientation without triple diamond
and arise from one of the 769 graphs of Fact 9.16(c) by adding a vertex (joined to at least two
vertices). The commands for these graphs are in `data/README.md` (the extensions are produced by
`scripts/extend.py`). Two of the referees confirmed the orders of the eleven graphs and the
statement about the 128 015 graphs with programs of their own (`review/REPORT_J.md`,
`review/REPORT_K.md`).

## 11. Small graphs

**Theorem 11.1 (graphs with at most 13 vertices).** Assume that ZFC is consistent, and let H be a
graph with at most 13 vertices. The following are equivalent:

- (i) ω₁·ω → (ω₁·ω, H)² is a theorem of ZFC;
- (ii) H has a Hasse orientation without triple diamond;
- (iii) H has a schedule with sinks;
- (iv) H contains none of the 40 graphs listed in `data/minimal_obstructions.txt`: the triangle,
  the Grötzsch graph, the Andrásfai graph And(4), three graphs with 12 vertices and 34 graphs
  with 13 vertices.

If H does not satisfy these conditions, then ω₁·ω → (ω₁·ω, H)² fails under CH and holds under
MA(ℵ₁). The triangle-free graphs with at most 13 vertices that do not satisfy them are the
Grötzsch graph and And(4), 35 graphs with 12 vertices (marked `cover` and `noncover` in
`data/no_schedule_12.txt`) and 1 815 graphs with 13 vertices (`data/no_sink_schedule_13.txt`):

| vertices | triangle-free graphs | without a Hasse orientation without triple diamond | of these, not cover graphs | minimal |
|---|---|---|---|---|
| ≤ 10 | 14 651 | 0 | 0 | 0 |
| 11 | 105 071 | 2 | 1 | 2 |
| 12 | 1 262 180 | 35 | 24 | 3 |
| 13 | 20 797 002 | 1 815 | 1 105 | 34 |

*Proof.* (iii) ⇒ (i) holds for every finite graph, by Theorem 9.7 and Proposition 6.1(a).

(i) ⇒ (ii) holds for every finite graph: if H has no orientation as in (ii), then under CH the
graph H is not ω-forced (Corollary 10.2), so ω₁·ω ↛ (ω₁·ω, H)² by Proposition 6.1(a); and CH is
consistent with ZFC. (Whether a given finite graph has such an orientation does not depend on
the model of set theory.)

(ii) ⇒ (iii) is where the computer is used. Let H have at most 13 vertices and an orientation as
in (ii). Then H is triangle-free, because every acyclic orientation of a triangle contains an arc
x → y together with a path x → z → y. If H has at most 10 vertices it has a schedule by
Fact 9.4(a). If H has 11 vertices, it is neither the Grötzsch graph nor And(4), which have no
such orientation (Fact 10.3), so it has a schedule by Fact 9.4(b). If H has 12 vertices, it has a
schedule by Fact 9.4(c) unless it is one of 37 graphs. Two of these have a schedule with sinks
(Fact 9.9). The other 35 have no orientation as in (ii): 24 of them have no Hasse orientation at
all, and in the remaining 11 every Hasse orientation contains a triple diamond
(`scripts/orientations.py classify`; the 37 graphs and the result are in
`data/no_schedule_12.txt`). So H is not one of the 35. If H has 13 vertices, it has a schedule
with sinks by Fact 9.10.

(ii) ⇔ (iv). Call a graph *bad* if it has no orientation as in (ii). A subgraph of a graph that
is not bad is not bad (restrict the orientation), so every bad graph contains a *minimal* bad
graph, one all of whose proper subgraphs are not bad; and a graph that contains a bad graph is
bad. By the previous paragraph and Proposition 9.8(b), the bad graphs with at most 13 vertices
are the graphs with a triangle and the 2 + 35 + 1 815 triangle-free graphs named in the
statement. The triangle is a minimal bad graph, and it is contained in every graph with a
triangle. A bad graph is minimal if and only if it has no isolated vertex and the deletion of any
one edge leaves a graph that is not bad. This test, applied to each of the 2 + 35 + 1 815 graphs
(`scripts/orientations.py minimal`), finds that exactly 2 + 3 + 34 of them are minimal. So a
graph with at most 13 vertices is bad if and only if it contains one of the 40 graphs of (iv).

The statement about MA(ℵ₁) is Proposition 6.1(b), which rests on [Ba89]. ∎

*What the computations are, and how they were checked.* The positive statements, that a graph has
a schedule or a schedule with sinks, come with a sequence that is verified against the definition
by a separate program (Facts 9.4, 9.9 and 9.10). The negative statements needed here all say that
a certain graph has no Hasse orientation without triple diamond: this is used for the 2 + 35 +
1 815 graphs themselves and, in the test for minimality, for the graph that is left when a
suitable edge is deleted from one of them that is not minimal. They rest on exhaustive searches
over the orientations of graphs with at most 13 vertices and at most 42 edges. These searches
were run with three programs that do not share code: `scripts/orientations.py` (which also
contains a brute-force count over all 2^m orientations, used for the two graphs with 11
vertices), the C program `scripts/orientc.c`, and a program written by one of the referees, which
uses another criterion (chordless cycles) and with which the test of all these graphs and the
tests for minimality were repeated (`review/REPORT_J.md`; the program of an earlier referee had
confirmed the graphs with at most 12 vertices, `review/REPORT_I.md`). In addition
`scripts/orientc.c` was run on all 1 262 180 and all 20 797 002 triangle-free graphs with 12 and
13 vertices and found the same 35 and 1 815 graphs as the search for schedules with sinks, which
is a different computation. The list of the 34 minimal graphs with 13 vertices was also obtained
in a third way, by the search for schedules with sinks applied to all graphs obtained by deleting
one edge.

*Remarks.* (1) Of the 35 bad triangle-free graphs with 12 vertices, 28 contain the Grötzsch
graph or And(4), and the other 7 contain one of the three minimal ones. These three have graph6
codes ``K?`DAboU_^Si`` (24 edges, chromatic number 3; a cover graph, every Hasse orientation of
which has a triple diamond), `K?AAF@S]?}TS` and `K?BD@hWFf_HW` (22 edges each, chromatic number
4, not cover graphs). Of the 34 minimal graphs with 13 vertices, 25 are cover graphs and 9 are
not. So both obstructions, "not a cover graph" and "every Hasse orientation has a triple
diamond", produce minimal graphs with 11, 12 and 13 vertices.
(2) For graphs with at most 13 vertices the theorem turns the question into a finite one: (ii)
and (iv) can be decided by inspection of H. We do not know whether (i) ⇔ (ii) holds for all
finite graphs (Question 11.4(2)). Since (iii) ⇒ (i) ⇒ (ii) always holds, the first graph for
which the theorem could fail is a graph with at least 14 vertices that has an orientation as in
(ii) and no schedule with sinks. There are 769 two-connected graphs of this kind with 14
vertices; they are the subject of the next theorem.

**Theorem 11.2 (graphs with 14 vertices).** Assume that ZFC is consistent, and let H be a graph
with 14 vertices.

(a) Suppose that H is not isomorphic to one of the eleven graphs listed in `data/open_14.txt`.
Then ω₁·ω → (ω₁·ω, H)² is a theorem of ZFC if and only if H has a Hasse orientation without
triple diamond. If H has no such orientation, the relation fails under CH and holds under
MA(ℵ₁).

(b) H has a Hasse orientation without triple diamond if and only if H contains none of the 40
graphs of Theorem 11.1(iv) and none of the 153 graphs with 14 vertices listed in
`data/minimal_obstructions_14.txt`.

(c) The eleven graphs of `data/open_14.txt` are two-connected and triangle-free, they have 29, 30
or 31 edges, each of them has between 2 and 18 Hasse orientations without triple diamond, and
each has an admissible order (§10). For them the relation holds under MA(ℵ₁), and we do not know
whether it is a theorem of ZFC, nor whether it holds under CH.

Among the 263 036 202 two-connected triangle-free graphs with 14 vertices, 121 254 have no Hasse
orientation without triple diamond; 62 414 of these are not cover graphs, and 153 of the 121 254
are minimal:

| vertices | two-connected triangle-free graphs | without a Hasse orientation without triple diamond | of these, not cover graphs | minimal | undecided |
|---|---|---|---|---|---|
| 14 | 263 036 202 | 121 254 | 62 414 | 153 | 11 |

*Proof.* (a) "Only if" is the implication (i) ⇒ (ii) of Theorem 11.1, which holds for all finite
graphs. For "if", let H have 14 vertices and a Hasse orientation without triple diamond. Every
block B of H has one (Lemma 10.5). If B has at most 13 vertices, it has a schedule with sinks by
Theorem 11.1, so it is ω-forced. Otherwise B = H is two-connected and triangle-free, and by
Fact 9.16 it has a schedule with sinks, or a schedule with sinks and couplings, unless it is one
of the eleven graphs; so it is ω-forced by Theorem 9.7 or Theorem 9.14. Now H is obtained from
its blocks and its isolated vertices by disjoint unions and one-sums, and the ω-forced graphs are
closed under both (properties 2 and 3 in the proof of Theorem 6.2). So H is ω-forced, and
Proposition 6.1(a) applies. The last statement of (a) is proved as in Theorem 11.1.

(b) As in the proof of Theorem 11.1, call a graph bad if it has no Hasse orientation without
triple diamond; a graph is bad if and only if it contains a minimal bad graph. By Lemma 10.5 a
graph is bad if and only if one of its blocks is, so a minimal bad graph is two-connected. Let H
be a bad graph with 14 vertices. If H has a triangle or a bad block with at most 13 vertices, it
contains one of the 40 graphs of Theorem 11.1(iv). Otherwise H is one of the 121 254 graphs of
Fact 9.16(b). For 116 964 of these the deletion of a suitable vertex leaves a bad graph (see the
explanations after Fact 9.16), so they are not minimal and contain a minimal bad graph with at
most 13 vertices. For each of the other 4 290 graphs the test for minimality of Theorem 11.1 was
carried out (`scripts/orientations.py minimal`, and again by two of the referees with the
programs mentioned after Fact 9.16): 153 of them are minimal. Hence the minimal bad graphs with
14 vertices are exactly these 153, and H contains one of them or a minimal bad graph with at most
13 vertices, i.e. one of the 40. Conversely a graph that contains a bad graph is bad.

(c) Fact 9.16(c), Fact 10.7 and Proposition 6.1(b). The numbers of edges and of orientations are
listed in `data/open_14.txt`; the numbers of orientations are those printed by
`scripts/admissible.c -a` (the command is in `data/README.md`). ∎

*What parts (a) and (b) rest on.* The implication "if" of (a) uses Fact 9.16 in this form: every
two-connected triangle-free graph with 14 vertices that has a Hasse orientation without triple
diamond, and is not one of the eleven graphs, has a schedule with sinks or a schedule with sinks
and couplings. Every such sequence was checked against the definition. That no graph was
overlooked depends on three things: that `geng` generated all the graphs; that the census was run
as described, its sequences without couplings not being stored; and that the 121 254 graphs which
`scripts/orientc.c` set aside indeed have no Hasse orientation without triple diamond, which was
confirmed in three other ways. All three are discussed in the explanations after Fact 9.16. Part
(b), the numbers in the table before the proof and the equivalence (ii) ⇔ (iii) of Corollary H
for graphs with 14 vertices depend on them too: a two-connected triangle-free graph without a
Hasse orientation without triple diamond that `geng` did not produce, or that was lost in the
run, would be missing from the 121 254 graphs, and a minimal one would be missing from the list
of the 153. The statements about graphs with 14 vertices in Fact 10.7 and in Corollary 11.3(b)
depend on the same three things.

*Remarks.* (1) Up to 13 vertices the graphs with a Hasse orientation without triple diamond are
exactly the graphs with a schedule with sinks (Theorem 11.1). With 14 vertices this is no longer
true: the 769 graphs of Fact 9.16(c) have such an orientation and no schedule with sinks. In each
of these graphs the orientation is nearly unique (there are at most 24), and for 753 of them
every such orientation contains three out-neighbours of a vertex any two of which have a common
descendant, which is the configuration excluded by Proposition 9.11. Theorem 9.14 was found by
looking at the smallest of them; it settles 758 of the 769.

(2) The eleven graphs that remain are listed in `data/open_14.txt`; ten of them are maximal
triangle-free graphs with a Hasse orientation without triple diamond, in the sense that every
edge that can be added without creating a triangle destroys all such orientations, and the
eleventh is obtained from one of the ten by deleting an edge. We tried several further rules of
the kind of Theorem 9.14 on them, without success; and the necessary condition of
Proposition 10.6 does not exclude them (Fact 10.7). An independent argument, by a different
technique, that some of the 769 graphs are ω-forced was produced by the second AI system named in
the Disclosure; it has not been reviewed and is not part of this note. If it is correct, it
covers one of the eleven graphs, the one with graph6 code ``M?AADBO\@\VOVOA{?``; we count this
graph as undecided.

**Corollary 11.3 (the relation on ω₁²).** Let G be a finite graph that has an independent set A
such that every block of G − A has a schedule with sinks and couplings. Then
ω₁² → (ω₁·ω, G)². In particular this holds
(a) for every graph G with at most 11 vertices that has an independent set meeting all its
    triangles;
(b) for every graph G with at most 15 vertices that has a non-empty independent set A such that
    G − A has a Hasse orientation without triple diamond and is not one of the eleven graphs of
    Theorem 11.2.

*Proof.* The blocks of G − A are ω-forced by Theorem 9.14, hence so is G − A (properties 2 and 3
in the proof of Theorem 6.2); apply Theorem B. (a) Let G have at most 11 vertices and let A be an
independent set meeting all triangles. If G has 11 vertices and A = ∅, then G is triangle-free,
and we replace A by a set consisting of one vertex. In all cases G − A is a triangle-free graph
with at most 10 vertices, and Fact 9.4(a) applies. (b) G − A has at most 14 vertices and is
triangle-free, and each of its blocks has a Hasse orientation without triple diamond. A block
with at most 13 vertices has a schedule with sinks by Theorem 11.1; a block with 14 vertices is
G − A itself, and it has a schedule with sinks or a schedule with sinks and couplings by
Fact 9.16. ∎

A graph with an independent set meeting all triangles is K₄-free, and every 3-colourable graph
has such a set (a colour class). If a graph has such a set, so has each of its subgraphs. A count
with `geng -k` and `scripts/transversals.py` gives:

| vertices | K₄-free graphs | 3-colourable | with an independent set meeting all triangles | without |
|---|---|---|---|---|
| ≤ 6 | 166 | 165 | 166 | 0 |
| 7 | 685 | 667 | 684 | 1 |
| 8 | 6 431 | 6 024 | 6 407 | 24 |
| 9 | 103 164 | 88 500 | 101 901 | 1 263 |
| 10 | 2 894 632 | 2 109 828 | 2 787 110 | 107 522 |

So ω₁² → (ω₁·ω, G)² is a theorem of ZFC for 2 896 268 of the 3 005 078 K₄-free graphs with at
most 10 vertices. For the remaining 108 810 graphs we do not know. Lemma 7.3 does not help for
them: by that lemma it would suffice that every block of G has an independent set meeting all its
triangles, but each of the 108 810 graphs has a block without such a set (same script). Each of
them contains a graph that is minimal, with respect to subgraphs, among the graphs without an
independent set meeting all triangles. There are 1, 5, 21 and 133 such minimal graphs with
7, 8, 9 and 10 vertices: C̄₇, five graphs with 8 vertices, and so on (`data/`).

**Questions 11.4.**
1. Is ω₁² → (ω₁·ω, C̄₇)² a theorem of ZFC (Question 7.4)? The same question for the other minimal
   graphs just mentioned, for instance the five graphs with 8 vertices.
2. For a finite graph H consider the four properties: (α) every block of H has a schedule with
   sinks and couplings; (β) ω₁·ω → (ω₁·ω, H)² is a theorem of ZFC; (γ) H has an admissible order;
   (δ) H has a Hasse orientation without triple diamond. Then (α) ⟹ (β) by Theorem 9.14 and
   Proposition 6.1(a), because the ω-forced graphs are closed under disjoint unions and one-sums;
   (β) ⟹ (γ) by Proposition 10.6(b), if ZFC is consistent; and (γ) ⟹ (δ). Assume that ZFC is
   consistent. Then for graphs with at most 13 vertices the four properties are equivalent
   (Theorem 11.1; a schedule with sinks for H gives one for every block of H), and for graphs
   with 14 vertices they are equivalent except possibly for the eleven graphs of Theorem 11.2
   (see its proof), which satisfy (γ) and (δ) and for which we found no schedule with sinks and
   couplings. Are these eleven graphs ω-forced, in ZFC or under CH? Is there a finite graph with
   (δ) and without (γ)? Such a graph would not be ω-forced under CH. And does (γ) imply (β): is
   ω₁·ω → (ω₁·ω, H)² a theorem of ZFC for every finite graph H that has an admissible order?
3. Can the conditions of Theorems 9.7 and 9.14 be weakened? The remark after Theorem 9.7 names
   two directions for (S3): allowing w_u = w_{u′} for two neighbours of a sink, and allowing a
   vertex that is not picked at once to be created under the conditions of (S3). Is the class of
   the graphs with a schedule with sinks closed under one-sums? (It is closed under the deletion
   of edges, Proposition 9.8(a).) Is the class of the graphs with a schedule with sinks and
   couplings closed under one-sums and under the deletion of edges?
4. Is ω₁² → (ω₁·ω, K₁ + M)² a theorem of ZFC when M is the Grötzsch graph? This cone is K₄-free,
   has 12 vertices and chromatic number 5, and Theorem B cannot be applied to it in ZFC (if ZFC is
   consistent): for an independent set A, either A is the apex and G − A = M is not ω-forced under
   CH, or A ⊆ V(M) and G − A contains a triangle through the apex, because M − A has an edge.

## Appendix. Proof of Lemma 7.3

Call X ⊆ 𝔾 *fat* if X ∩ R_a is uncountable for uncountably many rows a. If X is fat and I is the
set of those rows, then ⋃_{a∈I} (X ∩ R_a) has order type ω₁² (an ω₁-sum of sets of type ω₁). Hence:

(†) if ω₁² → (ω₁·ω, G)², Γ is a graph on 𝔾 without independent set of type ω₁·ω and X ⊆ 𝔾 is
fat, then Γ[X] contains G.

Let G₁, G₂ satisfy the relation and let Γ be a graph on 𝔾 without independent set of type ω₁·ω.
*Disjoint unions:* embed G₁ in Γ; the complement of its image is fat, so by (†) it contains a copy
of G₂. *One-sums:* let v_i ∈ V(G_i), and let R be the set of x ∈ 𝔾 such that x = φ(v₁) for some
embedding φ : G₁ → Γ. For x ∈ R fix such an embedding φ_x and let F(x) = φ_x(V(G₁)) ∖ {x}. By
(†), 𝔾 ∖ R is not fat, so the set I of rows a with R ∩ R_a uncountable is uncountable.

*Claim.* There is a fat set Z ⊆ R with F(x) ∩ Z = ∅ for every x ∈ Z.

Given the claim, (†) yields an embedding ψ : G₂ → Γ[Z]. Let x = ψ(v₂) ∈ Z ⊆ R. Then
φ_x(G₁) ∩ ψ(G₂) = {x}, and φ_x ∪ ψ embeds the one-sum of G₁ and G₂.

*Proof of the claim.* As in the proof of Lemma 2.3, for each a ∈ I there are an uncountable
Y_a ⊆ R ∩ R_a and a finite set r_a such that every point u ∉ r_a belongs to F(x) for only
countably many x ∈ Y_a. The same argument applied to the map a ↦ r_a gives an uncountable
I′ ⊆ I and a finite set ρ such that every point u ∉ ρ belongs to r_a for only countably many
a ∈ I′. Fix e : ω₁ → ω₁ taking every value uncountably often. By recursion on ξ < ω₁ we choose
points z_ξ and, along the way, pairwise distinct rows a_η ∈ I′ (a_η is chosen at the first step ξ
with e(ξ) = η). At step ξ let η = e(ξ) and P_ξ = {z_ζ : ζ < ξ}, a countable set. If a_η is not yet
defined, choose a_η ∈ I′ different from the rows chosen so far and with P_ξ ∩ r_{a_η} = ∅; this
is possible because every point of P_ξ lies outside ρ, hence in r_a for only countably many
a ∈ I′. Then choose z_ξ ∈ Y_{a_η} ∖ ρ such that
(1) z_ξ ∉ P_ξ, and z_ξ ∉ F(y) for all y ∈ P_ξ;
(2) z_ξ ∉ r_a for every row a chosen so far (including a_η);
(3) F(z_ξ) ∩ P_ξ = ∅.
Conditions (1) and (2) exclude countably many points. So does (3): every y ∈ P_ξ lies outside
r_{a_η} (by the choice of a_η if y was chosen before a_η, and by (2) otherwise), hence y ∈ F(x)
for only countably many x ∈ Y_{a_η}. Let Z = {z_ξ : ξ < ω₁}. By (1) and (3), F(x) ∩ Z = ∅ for
every x ∈ Z. For each η the set Z ∩ R_{a_η} ⊇ {z_ξ : e(ξ) = η} is uncountable, and there are
uncountably many rows a_η; so Z is fat. ∎

## References

- [EH66] P. Erdős, A. Hajnal, *On chromatic number of graphs and set-systems*, Acta Math. Acad.
  Sci. Hungar. 17 (1966), 61–99.
- [EH71] P. Erdős, A. Hajnal, *Ordinary partition relations for ordinal numbers*, Period. Math.
  Hungar. 1 (1971), 171–185.
- [Er87] P. Erdős, *Some problems on finite and infinite graphs*, in: Logic and combinatorics
  (Arcata, Calif., 1985), Contemp. Math. 65 (1987), 223–228.
- [BH87] J. E. Baumgartner, A. Hajnal, *A remark on partition relations for infinite ordinals with
  an application to finite combinatorics*, Contemp. Math. 65 (1987), 157–167.
- [Ba89] J. E. Baumgartner, *Remarks on partition ordinals*, in: Set theory and its applications
  (Toronto, 1987), Lecture Notes in Math. 1401, Springer (1989), 5–17.
- [CGW] W. Chen, S. Garti, T. Weinert, *Cardinal characteristics of the continuum and
  partitions*, Israel J. Math. 235 (2020), 13–38; arXiv:1801.00238 (page numbers refer to the
  arXiv version).
- [Ko25] P. Komjáth, *The Erdős–Hajnal problem list*, Bull. Symb. Log. 31 (2025), 418–461 (problem
  numbers refer to the arXiv version of 18 September 2024).
- [HHKK1] W. Howe, G. Huffman, J. Kohlmeyer, L. Kruer, *Erdős problem 597 and finite-target
  independence*, manuscript dated 12 November 2026, Hexagon preprint 2611.00783v1,
  https://hexagonmath.org/abs/2611.00783; repository `Ghuffy1/erdos-597`.
- [HHKK2] W. Howe, G. Huffman, J. Kohlmeyer, L. Kruer, *A finite-color partition relation for ω₁²*,
  manuscript dated 11 November 2026, Hexagon preprint 2611.00584v1,
  https://hexagonmath.org/abs/2611.00584.
- [Yu1] Yi Yu, *Erdős Problem 597: a common-apex partition relation and the cases C₄ and K₄ − e*,
  Zenodo (1 December 2026), https://doi.org/10.5281/zenodo.24732899. (The title of the Zenodo
  record begins with "Erdős Problem 597 Holds for Finite Graphs Made Bipartite by Deleting One
  Vertex".)
- [Yu2] Yi Yu, *Linked cones in Erdős Problem 597: a ZFC partition relation*, Zenodo
  (3 December 2026), https://doi.org/10.5281/zenodo.24765683. (The title of the Zenodo record
  begins with "Erdős Problem 597 Holds for the Linked-Cones Graph T⁺".)
- [Yu3] Yi Yu, *Erdős Problem 597: a ZFC counterexample and a sharp positive relation at
  countable ranks*, Zenodo (3 December 2026), https://doi.org/10.5281/zenodo.24765879. (The title
  of the Zenodo record begins with "Erdős Problem 597 Has a ZFC Counterexample with an
  Uncountable Target".)
- [Li] A. C. Li, *A Nonuniversality Obstruction to an Ordinal Graph Partition Relation*, Zenodo
  (September 2026), https://doi.org/10.5281/zenodo.22671917.
- [Me] S. Mele, *Erdős Problem 597, Baumgartner variant: independent of ZFC*, repository
  `ssmele/erdos597-baumgartner-independence` (December 2026),
  https://github.com/ssmele/erdos597-baumgartner-independence.
- [LLLT] H.-H. Lai, K.-W. Lih, C.-Y. Lin, L.-D. Tong, *When is the direct product of generalized
  Mycielskians a cover graph?*, arXiv:1202.5720 (2012); according to the arXiv record, accepted
  by Ars Combinatoria. We read the arXiv version.
- [LLT] K.-W. Lih, C.-Y. Lin, L.-D. Tong, *Non-cover generalized Mycielski, Kneser, and Schrijver
  graphs*, Discrete Math. 308 (2008), 4653–4659 (quoted from [LLLT]).
- [Pr85] O. Pretzel, *On graphs that can be oriented as diagrams of ordered sets*, Order 2 (1985),
  25–40 (quoted from [LLLT]).
