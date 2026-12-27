# Report N: the passage on the notes of Yi Yu

The revised account of the colouring of $T^+$ is correct. All the finite subgraphs of the
three positive targets are 3-colourable. None of the three targets contains the octahedron.
The main point about credit is that [Yu1] already gives **the infinite case**
$K_{1,t,\aleph_1}$ for every finite $t$. The positive theorem of [Yu3] also deserves a
description. I found no reason in these sources to dispute the claimed advance for $s,t\ge 2$.

## Objections

I use TYPO for small textual corrections, including qualifications that are clear from context.
The line numbers refer to the supplied versions. The MINOR objections concern completeness and
precision of attribution.

**N1 (MINOR). The infinite consequence of [Yu1] and the scope of “incomparable”.**
PROOF.md 48–50, “its finite form being in [Yu1]”, and 273–276, “For finite graphs” and
“the two infinite statements are incomparable”. See also README.md 71–73 and 187–188.

The finite attribution is true but understates the overlap. In $T$, the apex and just one
base of size $t$ by $\aleph_1$ give $K_{1,t,\aleph_1}$ for $t\ge1$. The case $t=0$ follows
by taking a subgraph. The non-inclusions in the parenthesis are correct. They compare targets
by subgraph inclusion and do not establish logical independence of two partition statements.
In particular, the comparison with $T$ changes at $\min(s,t)=2$.

In both files I suggest “The case $s=1$ also follows directly from [Yu1], whose
single infinite target contains $K_{1,t,\aleph_1}$ for every finite $t$.” In the longer
account add “For $s,t\ge2$, neither $T$ nor $K_{s,t,\aleph_1}$ embeds in the other.”

**N2 (MINOR). The two results of [Yu3].** PROOF.md 286–289, “[Yu3] and A. C. Li [Li]
concern infinite targets”, and README.md 191, “[Yu3], [Li]: infinite targets.”

This is true but leaves “its positive theorem” without a description. Remark 2 cites [Yu3]
for the negative answer. Its positive theorem includes [Yu1] and has finite consequences
beyond the finite class of [Yu1], just as [Yu2] does. For example, it gives two disjoint
triangles joined by an edge. Yu explicitly acknowledges prior coverage of that example
(yu3.tex 31).

I suggest adding “[Yu3] gives a ZFC counterexample to the infinite question and proves
the positive relation for the disjoint union of all its graphs $F_\alpha$ of countable
rank. This union contains $T$ and is 3-colourable, so its finite subgraphs too are covered
by Theorem A.” A short version of this would suffice in README.md.

**N3 (MINOR). Multiplicity and disjointness in the description of $T^+$.** PROOF.md
271–272 and 279–281, “for every m” and “two cones over copies”.

The edges are right. The paraphrase leaves implicit how many gadgets there are and which
vertices may be shared. This matters when assigning colours independently. I suggest making the
quantifiers explicit with “Start with one apex $x$ joined to
all vertices of $\aleph_1$ disjoint copies of $K_{m,\aleph_1}$ for each positive integer
$m$. For each such $m$ add $\aleph_1$ gadgets, pairwise disjoint and disjoint from $T$
except at $x$. Each uses two disjoint cones over $K_{m,\aleph_1}$.” Keep the stated
edges $xa,xb,pq$.

**N4 (MINOR). Scope of the provenance statement.** PROOF.md 269–271, “no formalization”.

The abstract says “not formalized in Lean” (yu1.tex 16). The provenance paragraph
(yu1.tex 96) gives no broader disclaimer. Replace “no formalization” with “no Lean
formalization”. The other parts of this attribution are supported.

**N5 (TYPO). The summary still singles out the seven-vertex graph.** PROOF.md 370–372,
“all the positive ZFC results listed above” and “the seven-vertex graph of [Yu2]”.

The parenthetical list reads as exhaustive but retains the old description after the
revision at 277–286. The inclusion itself is correct. Replace its last item with
“the finite subgraphs of $T^+$ and of the positive target of [Yu3]”, or mark the list
as illustrative.

**N6 (TYPO). The range of Step 1 and the reference to Lemma 2.2.** PROOF.md 290–291,
“states and proves … for every finite m” and “the bipartite case of our Lemma 2.2”.

Yu fixes a **positive** integer (yu1.tex 34). In PROOF.md, finite parameters include zero.
The $m=0$ result is immediate for non-induced copies but is outside the stated range.
Lemma 2.2 concerns complete bipartite graphs throughout. I suggest
“Step 1 of [Yu1] states and proves the relation on $\omega_1\cdot\omega$ for
$K_{m,\aleph_1}$ for each positive integer $m$. This is equivalent to Lemma 2.2 for
positive parameters.” The equivalence is explained below.

**N7 (TYPO). The red alternative.** PROOF.md 271, “proves in ZFC that the blue graph
contains”.

As a standalone claim this fails for the all-red colouring. The surrounding discussion
makes the intended hypothesis clear. Insert “if there is no red clique of order type
$\omega_1\cdot\omega$” before describing the blue graph, or state the arrow for $T$.

**N8 (TYPO). Quantifiers in the comparison with Howe et al.** PROOF.md 318–319,
“states the relation for K₂,₂,₂ or for 3-colourable graphs”.

Yu does state the relation for many 3-colourable graphs. The sources also recall a
conditional result covering all finite targets. To avoid both ambiguities, end with
“states in ZFC the relation for $K_{2,2,2}$ or the relation for **all** finite
3-colourable graphs”. I checked the Yu side of this comparison only.

**N9 (TYPO). Bibliographic titles.** PROOF.md 2472–2477 and README.md 398–403,
the three entries beginning “[Yu1]”, “[Yu2]” and “[Yu3]”.

All three titles differ from the titles in the manuscripts. They may be correct titles
of the Zenodo records. The local evidence establishes only the difference. Use the
manuscript titles below or identify the entries as record titles if verified.

**N10 (TYPO). The first finite example.** PROOF.md 50–51, “the first of which is the
octahedron”, and README.md 72–73, “the first being the octahedron”.

The first new parameter pair gives $K_{2,2,\aleph_1}$. The octahedron is a finite
consequence obtained by taking two vertices of the last part. I suggest
“The new cases are $s,t\ge2$. The case $s=t=2$ already gives the octahedron
$K_{2,2,2}$.”

## What I verified

### 1. Text, dates and proofs

The new lines marked `>` in PROOF.diff and README.diff agree exactly with PROOF.md 277–286
and README.md 189–191. The revision correctly expands the account of [Yu2] from its named
finite corollary to the whole positive target and its finite subgraphs.

The author fields agree with the attribution. Lines 6 and 8 of the three TeX files give
these manuscript titles and dates, in the same chronological order as the bibliography.

| Manuscript | Title | Date |
|---|---|---|
| yu1.tex | *Erdős Problem 597: a common-apex partition relation and the cases $C_4$ and $K_4-e$* | 1 December 2026 |
| yu2.tex | *Linked cones in Erdős Problem 597: a ZFC partition relation* | 3 December 2026 |
| yu3.tex | *Erdős Problem 597: a ZFC counterexample and a sharp positive relation at countable ranks* | 3 December 2026 |

All three dates precede the date on PROOF.md, 26 December 2026. These dates establish the
chronology of the supplied manuscripts. They do not determine the order of the two notes
dated 3 December.

- **Provenance.** The phrases “produced by AI models” and “in an automated pipeline”
  occur in yu1.tex 96. It describes AI checks, says “There was no human peer review”
  and assigns responsibility to the author. Line 16 says “AI-reviewed, not formalized
  in Lean”. The other two notes give similar status and provenance statements
  (yu2.tex 17, 127 and yu3.tex 17, 117). N4 is the only discrepancy here.
- **[Yu1].** Lines 19 and 22–26 specify unordered, non-induced blue copies, “for every
  positive integer $m$” and “one vertex adjacent to every vertex in every copy”. There is
  one common apex for all the copies and all $m$. Line 26 states the finite consequence.
  Line 77 embeds the bipartite remainder in one sufficiently large base and maps the
  deleted vertex to the apex. Conversely, deleting the apex leaves a bipartite graph.
  Thus the finite subgraphs of $T$ are exactly the graphs made bipartite by deleting at
  most one vertex. Equivalently these are the finite subgraphs of $K_{1,t,\aleph_1}$
  as $t$ varies.
- **[Yu2].** Lines 33–40 specify “all disjoint from one another and from $T$ off $x$”,
  “two disjoint cones” and “one edge $pq$” between the uncountable sides. They give a
  ZFC theorem for $T^+$ and explicitly name the pentagon with triangles on “two
  vertex-disjoint edges, using one new vertex for each triangle”. Line 113 gives the
  cycle $x,a,p,q,b,x$. One vertex from each finite side completes the triangles on
  $ap$ and $qb$. This gives seven vertices and nine required edges. The triangles
  are disjoint, so the graph cannot occur in $T$. In particular $T^+$ is strictly
  larger by inclusion, though both have cardinality $\aleph_1$. The extra conclusion
  about every finite subgraph follows immediately by restricting an embedding.
- **Discussion.** In yu2.tex 117 the “general finite $K_4$-free variant” remains open
  and “the argument does not settle $K_{2,2,2}$”. In yu3.tex 14 the “full finite-target
  problem” remains open, and line 105 says “the positive theorem does not yield
  $K_{2,2,2}$”. Both paraphrases are accurate reports of what these notes say. They
  make no claim about the subsequent status of the problem.
- **[Yu3].** Lines 39–51 give a simultaneous positive result and a negative result at
  the first uncountable rank. The distinction matters for both N2 and remark 2. The
  targets and the proofs are detailed below.
- **Conditional results.** The comments about Martin's axiom in yu1.tex 85–86,
  yu2.tex 121 and yu3.tex 109 refer to earlier work. They do not state a ZFC proof
  of either finite assertion in N8.

**Step 1 of [Yu1].** I checked both arrows displayed in yu1.tex 40–46. For a fixed
$m\ge1$, absence of a blue $K_{m,\aleph_1}$ makes the set of common neighbours of
every $m$-set countable. Closing a countable set under this operation takes only
countably many stages, since each $m$-set occurs at a finite stage. In the increasing
continuous cover by countable closed sets, a vertex has at most $m-1$ blue neighbours
of lower rank. Otherwise the closed set at the largest of their ranks would already
contain it. Choose uncountably many vertices per block with all ranks distinct. The
schedule has length $\omega_1$, and at every step only countably many vertices have
excluded ranks. Greedy colouring by rank gives $m$ red cliques. In one block some
clique is uncountable. In an increasing sequence of $\omega$ blocks some fixed clique
is uncountable in infinitely many blocks, hence has order type $\omega_1\cdot\omega$.
This proves both stated relations for every positive integer $m$.

$$
\omega_1\cdot\omega\longrightarrow(\omega_1\cdot\omega,K_{m,\aleph_1})^2,
\qquad \omega_1\longrightarrow(\omega_1,K_{m,\aleph_1})^2.
$$

For the comparison with PROOF.md 404–409 and 427–429, first restrict each of the
countably many rows to $\aleph_1$ points and order them as $\omega_1$. Tightness
passes to this restriction. Step 1 gives the biclique, and its uncountable side must
meet some row uncountably because there are only countably many rows. This recovers
even the single-row conclusion of Lemma 2.2. Conversely that lemma applied to the
consecutive blocks gives the displayed arrow on $\omega_1\cdot\omega$.

**Remaining positive proof steps.** In yu1.tex 50–75, suppose each block contains an
uncountable red clique. If no apex has uncountably many neighbours in infinitely many
blocks, each vertex has only finitely many blocks in which its neighbourhood is
uncountable. Within each chosen red clique, thin these finite sets to a Δ-system.
Bounded root sizes
and infinite Ramsey give infinitely many mutually avoiding indices. Petal disjointness
costs only countably many vertices per selected block. This leaves locally countable
blue edges on the selected red sets and gives the forbidden red clique by recursion.
In the other case a single block without an uncountable red clique supplies a vertex
of uncountable degree. Partitioning the resulting neighbourhood by labels $(m,\gamma)$
and applying Step 1 to each label supplies the simultaneous copies.

In yu2.tex 49–111, in the many-block case, a positive set meets infinitely many blocks
uncountably and a full set meets uncountably many blocks uncountably. In the single-block
case both words mean uncountable. Every full set contains an apex with a positive
neighbourhood in that set. Applying this first to rule out a full set of ineligible
vertices and then to the full set of eligible ones gives the required apex $x$.
Disjoint uncountable refinements reserve the old target and separate bases. In each
reserved $D_y$, deleting the eligible endpoints $P_y$ leaves a nonpositive set by
the extraction lemma. Thus $P_y$ is positive. Without a linking edge, a transversal
in the one-block case, or uncountable red cliques in an increasing sequence of
distinct blocks in the other case, would give the forbidden red alternative.
The disjointness of the reservations makes the choices for different labels compatible.

### 2. The colouring of the linked cones

The assignment in PROOF.md 281–284 gives $x$ colour 0 and both gadget apices $a,b$
colour 1. In $T-x$ each base has colours 1 and 2. In a gadget let $p$ have colour 0
and $q$ colour 2, as permitted by the stated order of the two bases. Here is the full
edge check against yu2.tex 33.

| Edges | Endpoint colours |
|---|---|
| $x$ to either side of an original base | 0–1 or 0–2 |
| Across an original base | 1–2 |
| $xa$ and $xb$ | 0–1 |
| $a$ to the finite and uncountable sides of its base | 1–2 and 1–0 |
| $b$ to the finite and uncountable sides of its base | 1–0 and 1–2 |
| Across each of the two gadget bases | 0–2 |
| $pq$ | 0–2 |

There is no required edge from $x$ to a gadget base or between $a$ and $b$. The
pieces agree at $x$. This is a proper colouring of the entire target. Extra edges
in a host graph do not enter the test. The triangle in $T$ shows that three colours
are necessary.

### 3. Targets and implications

**Inclusion comparisons.** Every edge of $K_{s,t,\aleph_1}$ meets the set of
$s+t$ vertices in the first two parts. In $T$ take one edge in each of the disjoint bases for $m=1$.
This uncountable matching excludes an embedding into any such tripartite graph.
It also excludes one for $T^+$, which contains $T$ by construction. In the other
direction, deleting any one vertex from $K_{2,2,\aleph_1}$ leaves a triangle, while
$T-x$ is bipartite. This proves both non-inclusions in PROOF.md 274–276, with the
qualification in N1.

**Exactly what [Yu3] forces.** In yu3.tex 35–37, $H$ has one side
$\{a_i:i<\omega\}$ and the other side the disjoint union of sets $B_n$ of size
$\aleph_1$ for $n<\omega$. A vertex of $B_n$ is adjacent precisely to
$a_0,\ldots,a_n$. The graph $F_0$ is a single rooted vertex. For each $\beta<\alpha$,
the new root of $F_\alpha$ is joined to every vertex in $\aleph_1$ fresh disjoint
copies of $H$. At each vertex of each of these copies one attaches a fresh $F_\beta$
by identifying its root with that vertex. Pieces for different labels are otherwise
disjoint. The single positive target in lines 39–43 is

$$
U=\bigsqcup_{\alpha<\omega_1}F_\alpha,\qquad
\omega_1^2\longrightarrow(\omega_1\cdot\omega,U)^2.
$$

Thus every subgraph of this disjoint union is covered, including each countable-rank
$F_\alpha$ and the corresponding rooted trees obtained by retaining just the requisite
root-to-child edges. The theorem simultaneously supplies disjoint copies at all
countable ranks. It excludes $F_{\omega_1}$ from the positive assertion.

- Part 1 (59–67) also proves the arrows for $H$ on $\omega_1$ and $\omega_1\cdot\omega$,
  with the red alternative of the domain's own type. Closing only under common
  neighbours of “poor” sets (nonempty finite sets with countably many common
  neighbours) makes every nonempty finite set of strictly lower-rank neighbours
  of a vertex non-poor. Infinitely many such neighbours would provide the $a_i$
  and allow disjoint uncountable refinements for the $B_n$. Otherwise the lower
  neighbourhoods are finite. Distinct ranks, Δ-systems in each block and removal of
  their countably many root vertices give a locally countable blue subgraph on
  uncountably many points per block. The red recursion then works.
- Parts 2–3 (71–91) first produce $F_1$ and then retain eligible roots in decreasing
  sets $X_\delta$. Each countable stage loses only a small set, one meeting at most
  countably many blocks uncountably. A nonsmall loss at a
  successor would contain a copy of the domain on which Part 2 contradicts that loss.
  Countable unions of small sets are small. A request at rank $\delta$ with label
  $\beta<\delta$ uses $X_\delta\subseteq X_{\beta+1}$. Placing the countable side at
  once and choosing individual vertices of $B_n$ later keeps the number of used
  vertices countable before each choice. Strict rank descent gives each request only
  finitely many prerequisites. This checks the simultaneous embedding.
- Each $H$ contains $K_{m,\aleph_1}$ on $a_0,\ldots,a_{m-1}$ and $B_{m-1}$. Partition
  the copies of $H$ at the root of $F_1$ into countably many groups of size $\aleph_1$,
  one for each $m\ge1$. This embeds the whole $T$ with its common apex. The extraction
  for $H$ therefore also strengthens the local biclique conclusion of [Yu1].
- Colour a root arbitrarily, use the other two colours on the sides of each adjacent
  copy of $H$, then extend from each already coloured attachment vertex. Transfinite
  induction on rank justifies the extension, since all attached ranks are smaller.
  This colours all of $U$ with three colours.

**Exact finite subgraph test for $U$.** I derive the following criterion from the
construction. In each connected component of a finite graph choose a root vertex. For each block $B$ let $v_B$ be its vertex nearest the root,
that is, the root itself if it lies in $B$ and otherwise the cut vertex through which
one enters $B$ from the root. Count bridges as two-vertex blocks. The graph embeds in
$U$ if and only if the roots can be chosen so that **every $B-v_B$ is bipartite**.
Isolated vertices need no test.

For necessity, choose a vertex of least depth in the embedding of each component,
counting the successive attachments down from the top root. By yu3.tex 99, “every
2-connected subgraph” lies “in a single cone over $H$”. A nonbipartite block in
that cone must contain its apex. All vertices on the base side and below it have
strictly greater depth than the apex. Their only access to the rest of the graph is
through the apex. Thus the chosen root is either that apex or enters the block
through it. Deleting it leaves a subgraph of $H$. Bipartite blocks already pass the test.

For sufficiency, start a connected component at the root of $F_k$ for a finite $k$
at least the total number of blocks in that component. At rank $j>0$, assign a different fresh copy of $H$ with label
$j-1$ to each outgoing block. Embed its bipartite remainder in that copy, using a
large enough finite biclique. All edges from the entry vertex are available. Each
new vertex roots an $F_{j-1}$, so the procedure continues. Different components can
use different sufficiently large finite ranks.

This distinction has concrete consequences.

- Two disjoint triangles joined by an edge occur already in $F_2$. In a top cone
  take a triangle through the root, and from the root take an edge to a vertex in
  a different base carrying an attached $F_1$. The second triangle can use that
  vertex as its apex. No single deletion destroys both triangles.
- Merely requiring *some* suitable deletion in each block is weaker. Glue two
  diamonds $K_4-e$ at a vertex of degree two in each. For any root, at least one
  diamond is entered at the shared vertex. Removing it leaves a triangle. This
  distinction concerns direct containment in $U$. The one-point-sum rule quoted
  in PROOF.md 799–800 would give the arrow for this graph from [Yu1] separately.
- The seven-vertex graph in [Yu2] is 2-connected, since adding a triangle along
  an edge of a cycle preserves 2-connectivity. It has two disjoint triangles, so
  it fails the test for $U$. Conversely a chain of six vertex-disjoint triangles,
  with one bridge joining each successive pair, passes the test for $U$. It cannot
  embed in $T^+$. Removing $x$ from $T^+$ leaves components with at most two
  vertex-disjoint triangles apiece. Deleting a vertex from one of the six triangles
  leaves the other five in at most two runs, one of length at least three. If $x$
  is unused, all six remain connected.

**The octahedron and larger claims.** Write $O=K_{2,2,2}$. Every edge of $O$ is
in a triangle, $O$ is 2-connected, and deleting any vertex leaves a triangle.
Thus $O$ cannot occur in $T$ or in a cone over a bipartite graph. In $T^+$ none of
$xa,xb,pq$ lies in a triangle, since the endpoints of each have no common neighbour.
After discarding those edges a connected copy would be in $T$ or in just one gadget
cone. In $U$ the single-cone argument applies by yu3.tex 99 and 105.

Consequently none of the three positive targets gives $O$ by inclusion. Every
$K_{s,t,\aleph_1}$ with $s,t\ge2$ contains $O$, and a theorem for all finite
3-colourable graphs would include $O$. Conversely every finite subgraph of each
positive target is 3-colourable and embeds in some $K_{n,n,n}$, hence is covered by
Theorem A. This verifies the new sentence about [Yu2] in both files. I found no
ZFC theorem in these notes for a finite graph of chromatic number greater than three.

**Can the proofs be iterated easily?** I found no such deduction. In the many-block
case the apex arguments start with uncountably many uncountable blocks. They may
return a neighbourhood large in only countably many blocks. The distinction is
essential. Restrict the inversion colouring of yu3.tex 95 to the first $\omega$
blocks. A red clique still embeds in $\omega_1$ under the map $e$, so none has type
$\omega_1\cdot\omega$. Yet each vertex has only finitely many earlier blocks, no
blue neighbours in its own block and only countably many blue neighbours in later
blocks combined. No vertex has a neighbourhood uncountable in infinitely many blocks.
Thus the same apex step cannot simply be reapplied on a set of type $\omega_1\cdot\omega$.

In the easier single-block case, successive restrictions to uncountable neighbourhoods
do work, since the absence of an uncountable red clique is inherited. In the other
case [Yu2] explicitly warns that the neighbours found for $y$ need not lie in $N(x)$
(line 83). The attachments of [Yu3] guarantee fresh descendants, with no required
second common apex. Disjoint unions and one-point sums cannot introduce a new
2-connected target across pieces. These checks explain the obstacle to the immediate
deductions. They cannot rule out every possible short argument.

### 4. Remark 2 of section 0

The remark is correct. The tripartite target has $\aleph_1$ vertices and no $K_4$.
Both sides of a putative $K_{\aleph_0,\aleph_0}$ would meet the same independent
infinite part, which is impossible. The stated classical consequence for
$K_{n,\aleph_1}$ follows already by restricting the domain to the first $\omega$
blocks and applying Step 1 of [Yu1]. Its attribution to [EH66] is outside this review.
Each of the three earlier positive targets has size $\aleph_1$ and satisfies the
same exclusions.

- For $T$, deleting the apex would leave a connected biclique with two infinite
  sides in a single finite-sided base (yu1.tex 80).
- In $T^+$ the neighbours of $p$ other than $q$ have no edges to the neighbours of
  $q$ other than $p$. Thus $pq$ lies on no four-cycle, and after deleting all such
  links the edges $xa,xb$ are bridges. Every edge of $K_{\aleph_0,\aleph_0}$ lies on
  a four-cycle. A copy would therefore be confined to a cone or to $T$, both
  already excluded by the finite sides (yu2.tex 47).
- In $U$ the biclique would lie in one cone. After removing the apex, its infinite
  side among the $a_i$ would have unbounded indices and hence no common neighbour
  in $H$ (yu3.tex 99). The 3-colourings above exclude $K_4$ in all three targets.

The negative citation is also correct. In yu3.tex 95–101, $e$ increases on each
block, and an inversion is blue. A red clique order-embeds into $\omega_1$. A vertex
in block $\xi$ has at most countably many blue neighbours in blocks of index at
least $\xi$. Induction forces a root of $F_\alpha$ into a block of index at least
$\alpha$, since uncountably many neighbours root copies of each smaller rank.
No block can host rank $\omega_1$. The same induction excludes the rank-$\omega_1$
tree. Both negative targets have $\aleph_1$ vertices by induction on the construction.
For $F_{\omega_1}$ the same cone argument still excludes both forbidden graphs, and
the tree is acyclic. So [Yu3] legitimately appears on **both** sides of the remark.

### 5. Fairness and attribution

The revised [Yu2] account credits the full positive theorem, the stated finite
corollary and the priority of the result. N1 and N2 identify where the account of
[Yu1] and [Yu3] is less complete. The case $s=1$ is already expressly excluded from
the novelty claim. I found no overstatement of the advance for $s,t\ge2$ relative
to these manuscripts, and no evidence in the passages examined of an uncredited
use of Yu's work.

One further overlap is worth recording. With independent rows, Step 2 of [Yu1]
gives the $s=1$ conclusion of Proposition 4.2. The single-block alternative is then
impossible. The same applies after identifying each uncountable row subset with a
block. In these rows any set of type $\omega_1\cdot\omega$ meets infinitely many rows
uncountably, since it is bounded in the row index and a countable sum of countable
ordinals is countable. This proves the particular consequence used here of the neighbourhood
theorem quoted in PROOF.md 204–212. The full classical statement quoted there has
different hypotheses and a stronger independent-set conclusion. The words “by a
different route” at 224 are defensible for the proofs of the ingredients. The
overall plan of finding an apex and then extracting bicliques is shared. A more
informative description is “with self-contained proofs of the apex and biclique
steps”. Lemma 2.2 uses a maximality argument, and the passage explicitly credits
[HHKK2] for the method leading to multiple common neighbours.

### 6. The eleven graph6 strings

I ran the two selection stages from data_README.md 233–240 using the supplied
filenames and compared the result with the first field of each non-comment row
of open_14.txt.

```sh
grep ' NONE$' couplings_14.txt | cut -d' ' -f1
grep -v '^#' open_14.txt | cut -d' ' -f1
```

The first command selected **11 distinct strings** from 769 data rows. The second
produced **the same 11 strings in the same order**. A bytewise comparison with
`cmp` found no difference. I also checked graph6 length and padding, decoded the
91 adjacency bits of each graph, verified the listed edge counts and checked that
each graph is triangle-free and remains connected after each single-vertex deletion.

## Not checked

- The Zenodo records, deposit history, public release dates, DOI resolution and the
  assertion about which copies the authors read. The comparison used the supplied
  TeX sources and diffs offline.
- The independent papers cited for classical results, conditional statements or
  other priority claims, including the Howe et al. side of the final comparison.
- A full refereeing of PROOF.md, the Lean developments, the schedule searches or
  the output of `./admissible`. The data check concerned the selection and identity
  of the eleven graphs.

FATAL 0, MAJOR 0, MINOR 4, TYPO 6
