# Report N: the passage on the notes of Yi Yu

Scope: the bullet "**Yi Yu** [Yu1] ..." in the section "Prior work" of PROOF.md, the sentences
elsewhere in PROOF.md that describe [Yu1]–[Yu3] (Theorem A and remark 2 in section 0, the end of the
bullet on Howe et al., the end of "Prior work", the bibliography), and the corresponding places of
README.md. They were compared with the TeX sources yu1.tex, yu2.tex, yu3.tex. Line numbers refer to
the versions examined. A short script, check_yu.py, accompanies this report; it only makes sanity
checks on finite truncations, and the arguments below do not depend on it.

Summary. I found no false mathematical statement about the finite graphs, and nothing that affects
what the note claims as new. The new text on T⁺ is correct, including the 3-colouring. The
objections concern the *infinite* part of [Yu1] and the content of [Yu3], both of which are
understated, and some wording.

## Objections

**N1 (MINOR). The whole case s = 1 of Theorem A is in [Yu1], not only "its finite form".**
Location: PROOF.md, section 0, after Theorem A (lines 49–50), "the case s = 1 follows from classical
theorems of Erdős and Hajnal, its finite form being in [Yu1]"; README.md, Theorem A (lines 71–73),
"the finite form of the case s = 1 is in [Yu1]"; PROOF.md, the bullet on Yu (lines 273–276), "For
finite graphs this is the case s = 1 of Theorem A" and "so the two infinite statements are
incomparable".

The theorem of [Yu1] is the relation for the graph T that has "for every positive integer m, ℵ₁
disjoint copies of K_{m,ℵ₁}" and "one vertex adjacent to every vertex in every copy" (yu1.tex, lines
22–25). The apex together with a single copy of K_{t,ℵ₁} is K_{1,t,ℵ₁}. So T ⊇ K_{1,t,ℵ₁} for every
t ≥ 1, and the case s = 1 of Theorem A, with its infinite target, is an immediate consequence of
[Yu1]. The quoted sentences are literally true, but they suggest that [Yu1] has only the finite
consequence. The parenthesis on incomparability reinforces this: it is right for the family of all
K_{s,t,ℵ₁} and for K_{2,2,ℵ₁}, and it does not say that for s = 1 the target of the note *is*
contained in Yu's. The README bullet does not mention that [Yu1] has an infinite target at all.
I grade this MINOR because the note already says that the case s = 1 is not new; but it is the
description of another author's result in the statement of the main theorem, and it should be
corrected.

Suggested correction. Section 0: "... and the case s = 1 follows from classical theorems of Erdős and
Hajnal; it is also contained in [Yu1], whose infinite target contains K_{1,t,ℵ₁} for every t".
Bullet: "This contains the case s = 1 of Theorem A, K_{1,t,ℵ₁} included, and for finite graphs it is
equivalent to it. (... Neither the target of [Yu1] nor K_{2,2,ℵ₁} contains the other, so for s, t ≥ 2
neither infinite statement follows from the other by inclusion of the targets.)" The same change in
the README, both in Theorem A and in the bullet.

**N2 (MINOR). [Yu3] is not described: its positive theorem, which has finite consequences and
contains the theorem of [Yu1], is missing, and so is its main result.**
Location: PROOF.md, bullet on Yu (lines 286–287), "[Yu3] and A. C. Li [Li] concern infinite targets";
README.md (line 191), "[Yu3], [Li]: infinite targets."

yu3.tex proves two things (lines 39–49). (i) *Negative*: ω₁² ↛ (ω₁·ω, F_{ω₁})² in ZFC, and the same
colouring omits a tree with ℵ₁ vertices; so the infinite question of Problem 597 has a negative
answer. In PROOF.md this appears only through a citation in remark 2 of section 0. (ii) *Positive*:
ω₁² → (ω₁·ω, ⨆_{α<ω₁} F_α)², where F_α is obtained by attaching F_β (β < α) at the vertices of cones
over copies of a bipartite graph H with sides {a_i : i < ω} and ⋃B_n, a_i being joined to all of B_n
for i ≤ n.

The positive theorem matters for the comparison made in the passage:

- H contains K_{m,ℵ₁} for every m (the vertices a_0, ..., a_{m−1} and the set B_{m−1}). Hence F_1, a
  vertex joined to all vertices of ℵ₁ disjoint copies of H, contains the target T of [Yu1]. The
  positive theorem of [Yu3] therefore contains the theorem of [Yu1] and the case s = 1 of Theorem A.
- It gives finite graphs outside the class of [Yu1], for example two disjoint triangles joined by an
  edge, contained in F_2. (yu3.tex, line 31, mentions this graph and says that it is already covered
  by the block-graph claim of White.) All these finite graphs are 3-colourable (see task 3 below), so
  they are contained in Theorem A, and they are prior to the note.
- Part 1 of yu3.tex proves ω₁·ω → (ω₁·ω, H)² for the infinite bipartite graph H. This is stronger
  than Step 1 of [Yu1], which the passage does credit.

The passage now makes for [Yu2] the statement "for finite graphs [Yu2] too is contained in Theorem
A, and it is prior to this note"; the same has to be said for [Yu3]. As it stands, the reader meets
"its positive theorem does not yield K₂,₂,₂" two lines later without having been told that there is a
positive theorem. In fairness, yu3.tex itself says "The new content concerns infinite targets"
(line 31), so this is an omission and not a contradiction with the source.

Suggested correction: "[Yu3] (3 December 2026) shows in ZFC that the infinite question has a negative
answer, and proves the relation for the disjoint union of certain graphs F_α (α < ω₁), built from
cones over infinite bipartite graphs glued along single vertices. This union contains the target of
[Yu1]. It is 3-colourable, because each of its blocks becomes bipartite after deleting one vertex;
so for finite graphs this too is contained in Theorem A, and it is prior to this note. A. C. Li [Li]
concerns an infinite target." In the README: "[Yu3]: a ZFC counterexample to the infinite question
and a positive relation for another infinite 3-colourable graph. [Li]: an infinite target."

**N3 (MINOR). The definition of T⁺ is paraphrased without the multiplicities and without the
disjointness.**
Location: PROOF.md, bullet on Yu (lines 279–281), "T⁺ consists of the target of [Yu1] (a vertex x
joined to all vertices of disjoint copies of K_{m,ℵ₁}) and of "gadgets": two cones over copies of
K_{m,ℵ₁}, with ...".

yu2.tex (line 33) has, "for each m ≥ 1, ℵ₁ gadgets, all disjoint from one another and from T off x",
and each gadget has two *disjoint* cones, with the same m. The passage gives neither the number of
gadgets, nor the range of m, nor the fact that different gadgets, and T, meet only in x. The last
point is used in the colouring that follows: it is what allows every gadget to be coloured
separately. The colouring itself is correct for the graph as defined in yu2.tex (task 2).

Suggested correction: "T⁺ consists of the target of [Yu1] (a vertex x joined to all vertices of ℵ₁
disjoint copies of K_{m,ℵ₁} for every m ≥ 1) and, for every m ≥ 1, of ℵ₁ "gadgets", which are disjoint
from each other and from the rest except for x: two disjoint cones over copies of K_{m,ℵ₁}, with ...".

**N4 (MINOR). Step 2 of [Yu1] is not credited, and "by a different route" is not accurate.**
Location: PROOF.md, "Classical results" (lines 224–225), "It was stated and proved, by a different
route, in [Yu1]"; bullet on Yu (lines 290–291), where only Step 1 of [Yu1] is matched with a lemma of
the note.

The proof in [Yu1] has the same plan as the derivation sketched in the note: a vertex whose
neighbourhood is large (Step 2), then a complete bipartite graph inside that neighbourhood (Step 1),
with the case of a row without an uncountable independent set treated separately. What is different
is that both ingredients are proved from scratch instead of being quoted from [EH71] and [EH66].
(The separate case is also handled differently: again by Step 1, on one block, instead of by
cliques.) Step 2 of [Yu1] is a complete proof of the neighbourhood statement that the note quotes
from [EH71, (4.3)] and identifies with the case s = 1 of its Proposition 4.2: if every row is
independent and there is no independent set of type ω₁·ω, some vertex has uncountably many neighbours
in infinitely many rows. Since the note remarks that the proof of (4.3) in [EH71] rests on a lemma
whose proof is omitted there, this is worth saying. Part 2 of yu2.tex proves the same relative to an
arbitrary set that is uncountable in uncountably many blocks. No novelty claim of the note is
affected, because it attributes the case s = 1 to [EH71].

Suggested correction: "... It was stated and proved in [Yu1] (below), with self-contained proofs of
the two ingredients"; and in the bullet, after the sentence on Step 1: "Step 2 there proves the case
s = 1 of our Proposition 4.2 (which is also classical, [EH71, (4.3)])".

**N5 (TYPO). A list was not updated together with the passage.**
Location: PROOF.md, end of "Prior work" (lines 370–372), "Theorem A contains, for finite targets, all
the positive ZFC results listed above (... graphs made bipartite by deleting a vertex, the
seven-vertex graph of [Yu2])". The revised bullet says that [Yu2] gives all finite subgraphs of T⁺,
and by N2 there are also the finite subgraphs of the positive target of [Yu3]. The inclusion is still
true; the list is incomplete. Suggested correction: replace "the seven-vertex graph of [Yu2]" by "the
finite subgraphs of the targets of [Yu2] and of the positive theorem of [Yu3]".

**N6 (TYPO). "the bipartite case of our Lemma 2.2".**
Location: PROOF.md, bullet on Yu (lines 290–291). Lemma 2.2 speaks only of complete bipartite graphs,
so it has no "bipartite case". Step 1 of [Yu1] is its last sentence ("In particular Γ[U] contains
K_{s,ℵ₁}"), translated by (1.3). Suggested correction: "this is the last sentence of our Lemma 2.2
(which is classical, ...)". The same expression occurs in the item on [EH66] (line 218) and in the
title of the remark after Lemma 2.3.

**N7 (TYPO). A missing hypothesis.**
Location: PROOF.md, bullet on Yu (line 271), "proves in ZFC that the blue graph contains a vertex
joined to ℵ₁ disjoint copies of K_{m,ℵ₁} for every m". This holds only if there is no red set of type
ω₁·ω. Suggested correction: "proves in ZFC that, if there is no red set of order type ω₁·ω, the blue
graph contains ...".

**N8 (TYPO). "states the relation for K₂,₂,₂ or for 3-colourable graphs" needs "in ZFC".**
Location: PROOF.md, last sentence of the bullet on Howe et al. (lines 318–319). Without the
qualification it is contradicted by the sources: yu1.tex (line 86) and yu2.tex (line 121) recall
that under MA(ℵ₁) the full finite variant holds, and the same bullet of PROOF.md says that [HHKK1] has
the relation under MA(ℵ₁) "for every finite graph". Suggested correction: "... states the relation in
ZFC for K₂,₂,₂ or for all finite 3-colourable graphs".

**N9 (TYPO). Titles in the bibliography.**
Location: PROOF.md and README.md, entries [Yu1], [Yu2], [Yu3]. The titles given are not those of the
papers. The TeX sources have: "Erdős Problem 597: a common-apex partition relation and the cases C₄
and K₄−e" (yu1.tex, line 6), "Linked cones in Erdős Problem 597: a ZFC partition relation" (yu2.tex,
line 6) and "Erdős Problem 597: a ZFC counterexample and a sharp positive relation at countable
ranks" (yu3.tex, line 6). Presumably the entries give the titles of the Zenodo records, which I could
not check. Suggested correction: give both titles, or say that the titles are those of the records.

**N10 (TYPO). Remark 2, "[Yu1]–[Yu3] contain further infinite targets".**
Location: PROOF.md, section 0, remark 2 (lines 184–185). The statement is true (task 4), but it is
vague at a place where [Yu3] has just been cited for the *failure* of the relation, and it does not
say that K_{1,t,ℵ₁} is among the graphs already covered. Suggested correction: "It is not the first
such instance: K_{n,ℵ₁} is classical, K_{1,t,ℵ₁} is contained in the target of [Yu1], and each of
[Yu1]–[Yu3] proves the relation for an infinite target that is not contained in any K_{s,t,ℵ₁}".

## What I verified

### Task 1. The description against the sources

| claim in the passage | source | result |
|---|---|---|
| [Yu1] is dated 1 December 2026, [Yu2] and [Yu3] 3 December 2026 | `\date` in the three files | correct |
| [Yu1]: produced by AI models in an automated pipeline; AI review, no formalization, no human peer review | yu1.tex, line 96: "The result and proof were produced by AI models (...) in an automated pipeline"; line 16: "AI-reviewed, not formalized in Lean; no human peer review" | correct |
| [Yu1] proves the relation for the common-apex graph, hence for every finite graph that becomes bipartite after deleting one vertex | yu1.tex, lines 21–27 | correct (see N1, N7) |
| [Yu2] proves the relation for T⁺, "a larger graph on ℵ₁ vertices" | yu2.tex, lines 33–39 | correct; T⁺ contains T by definition |
| hence for every finite subgraph of T⁺; the finite graph stated is a pentagon with a triangle attached along each of two disjoint edges, with seven vertices | yu2.tex, line 40: "a pentagon with a triangle attached along each of two vertex-disjoint edges, using one new vertex for each triangle" | correct: 5 + 2 = 7 vertices, 9 edges; the first half is an immediate consequence and is not attributed to the text of [Yu2] |
| the definition of T⁺ | yu2.tex, line 33 | correct but incomplete (N3) |
| [Yu2], discussion section: the general finite K₄-free problem remains open; the argument does not settle K₂,₂,₂ | yu2.tex, line 117: "The full problem and the general finite K₄-free variant remain open; in particular, the argument does not settle K_{2,2,2}" | correct |
| [Yu3]: the full finite problem remains open; its positive theorem does not yield K₂,₂,₂ | yu3.tex, line 14: "The full finite-target problem (...) remains open"; line 105: "the positive theorem does not yield K_{2,2,2}" | correct |
| [Yu3] concerns infinite targets | yu3.tex, lines 31, 39–49 | correct but incomplete (N2) |
| Step 1 of the proof in [Yu1] states and proves ω₁·ω → (ω₁·ω, K_{m,ℵ₁})² for every finite m | yu1.tex, lines 33–46: "Fix a positive integer m (...) This proves, in ZFC, that" followed by this relation and by ω₁ → (ω₁, K_{m,ℵ₁})² | correct, see below |
| none of [Yu1]–[Yu3] states the relation for K₂,₂,₂ or for 3-colourable graphs | full reading of the three files | correct for theorems of ZFC (N8) |

*Step 1 of [Yu1].* I checked the proof. If D has no blue K_{m,ℵ₁}, every m-subset has countably many
common blue neighbours in D, so the closure of a countable set is countable. In the increasing
continuous cover by countable closed sets, a vertex has at most m − 1 blue neighbours of strictly
smaller rank, since m of them would put it in the closed set at the largest of their ranks. A set
with distinct ranks that is uncountable in every block exists because each rank class is countable.
Colouring it greedily with m colours in the order of the ranks gives red classes, one of which is
uncountable in infinitely many blocks. The proof is correct and complete.

I also followed the proofs of the main theorems, since the passage says "proves", and found no gap:
Steps 2 and 3 of yu1.tex; Parts 1–4 of yu2.tex (in Part 4, the set of the points of D_y that lie on
the uncountable side of no K_{m,ℵ₁} in D_y cannot be positive, which gives the edge pq); Parts 1–4 of
yu3.tex.

*The class in [Yu1].* A finite graph is contained in T if and only if it becomes bipartite after
deleting at most one vertex, and the same holds for being contained in K_{1,t,ℵ₁} for some t. So "for
finite graphs this is the case s = 1 of Theorem A" is exact.

### Task 2. The 3-colouring of T⁺

The colouring in the passage is: x ↦ 0; cone vertices ↦ 1; in the copies of K_{m,ℵ₁} joined to x, the
sides ↦ 1 and 2; in a gadget, first base: side of size ℵ₁ ↦ 0, finite side ↦ 2; second base: side of
size ℵ₁ ↦ 2, finite side ↦ 0. Every edge of T⁺ as defined in yu2.tex is of one of these kinds:

| kind of edge | colours |
|---|---|
| x – either side of a copy of K_{m,ℵ₁} in T | 0–1, 0–2 |
| between the two sides of such a copy | 1–2 |
| x – cone vertex (xa, xb) | 0–1 |
| cone vertex a – the two sides of the first base | 1–0, 1–2 |
| cone vertex b – the two sides of the second base | 1–2, 1–0 |
| between the two sides of the first base, and of the second | 0–2 |
| pq, with p and q on the sides of size ℵ₁ of the two bases | 0–2 |

The colouring is proper. The vertex x and the vertices of colour 0 in the bases of the gadgets are
not adjacent in T⁺. Different gadgets, and T, share only x, so the colourings of the pieces fit
together. As a check of the transcription, check_yu.py builds T⁺ with m ≤ 3, sides of size 5 in place
of ℵ₁, two copies and two gadgets for each m (139 vertices, 8 kinds of edge) and finds no edge with
equal colours, no K₄, no K₂,₂,₂, and a copy of the seven-vertex graph.

### Task 3. Comparison with Theorem A

*"For finite graphs [Yu2] too is contained in Theorem A."* Correct: a finite subgraph of T⁺ is
3-colourable by task 2, hence a subgraph of some K_{n,n,n}.

*"T⁺, which contains the target of [Yu1], is not contained in any K_{s,t,ℵ₁}", and the same for the
target of [Yu1].* Correct. In K_{s,t,ℵ₁} every edge meets the finite set of s + t vertices formed by
the two finite sides, so there is no infinite set of pairwise disjoint edges. T has one, with an edge
in each of its ℵ₁ disjoint copies of K_{m,ℵ₁}.

*"K_{2,2,ℵ₁} is not contained in Yu's target."* Correct. T minus its apex is bipartite, while
K_{2,2,ℵ₁} minus any one vertex contains a triangle.

*The positive theorem of [Yu3].* The target is ⨆_{α<ω₁} F_α (see N2). By yu3.tex, line 99, every
2-connected subgraph of an F_α lies in a single cone over a copy of H, and H is bipartite. Hence
every F_α is 3-colourable: colour the root arbitrarily, give the two sides of every copy of H joined
to it the other two colours, and continue in the same way at each vertex of the copies, which is the
root of the graphs attached there; ranks decrease, so every vertex is reached after finitely many
steps. So every finite subgraph of the target is 3-colourable, and each of its blocks becomes
bipartite after deleting one vertex. Not every finite graph with this property occurs: every vertex of
F_α is a non-apex vertex of at most one cone, so two copies of K₄ − e glued at a vertex of degree 2 of
each are not contained in any F_α. For that graph the relation follows from [Yu1] and closure under
one-sums (Lemma 7.3 of the note), and of course from Theorem A. The finite classes given by [Yu2] and
[Yu3] are both larger than that of [Yu1]. The seven-vertex graph is not in the class of [Yu3]: it is
2-connected and needs two deletions to become bipartite. The script confirms, on a truncation of F_3
with 1000 vertices, the 3-colouring, the absence of K₄ and K₂,₂,₂, the presence of two triangles
joined by an edge and the absence of the one-sum just mentioned.

*Is there a finite graph for which one of the three notes proves the relation in ZFC and which is not
3-colourable?* No. T, T⁺ and ⨆F_α are all 3-colourable. In particular the sentence of PROOF.md after
Corollary D, that the targets of all earlier positive results found are 3-colourable, is correct for
these three notes.

*Does any of the three notes give K₂,₂,₂, all finite 3-colourable graphs, or some K_{s,t,ℵ₁} with
s, t ≥ 2?* Not by its statements: each of these contains or includes K₂,₂,₂, and K₂,₂,₂ is contained in
none of the three targets.
- T: K₂,₂,₂ minus any vertex contains a triangle.
- T⁺: every edge of K₂,₂,₂ lies in a triangle. In T⁺ the edge pq lies in no triangle, because p and q
  have no common neighbour; and xa, xb lie in no triangle, because x, a have no common neighbour. So a
  copy would lie in a cone over K_{m,ℵ₁}, which becomes bipartite after deleting its apex.
- ⨆F_α: a copy would lie in one cone over H, with the same contradiction (yu3.tex says this, line 105).

Nor did I find an easy argument from the proofs. All three find *one* vertex with a large
neighbourhood by starting from a set that is uncountable in uncountably many blocks, and what is
obtained inside the neighbourhood is only a set that is uncountable in infinitely many blocks. The
step cannot be repeated there to get a second vertex with a common large neighbourhood. (It can be
repeated when some block has an uncountable subset without uncountable red clique, but that is the
easy case, Lemma 3.1 of the note.) This is the point that Lemma 4.1 and Proposition 4.2 of the note supply, with the credit given to [HHKK2].
Closure under one-sums does not help either, since K₂,₂,₂ is 2-connected. This is an assessment and
not a proof that no short derivation exists.

### Task 4. Remark 2 of section 0

K_{s,t,ℵ₁} has ℵ₁ vertices; it is 3-colourable, so it has no K₄. It contains no K_{ℵ₀,ℵ₀}: both infinite
sides of a copy would have vertices outside the finite set of s + t vertices, that is in the
independent side, and these would have to be adjacent. That the infinite question fails in general is
proved in yu3.tex (F_{ω₁} and a tree). Each of the three notes proves a positive instance for an
infinite target with ℵ₁ vertices, no K₄ and no K_{ℵ₀,ℵ₀}: T (yu1.tex, line 80, verifies the
hypotheses), T⁺ (yu2.tex, lines 36 and 47), and ⨆_{α<ω₁} F_α (the argument of yu3.tex, line 99, is for
every F_α). So "It is not the first such instance" and "[Yu1]–[Yu3] contain further infinite targets"
are correct. See N10 for the wording.

### Task 5. Fairness

- *Does the text understate what Yi Yu proved?* Yes, in three places: N1 (the infinite form of the
  case s = 1), N2 (the positive theorem and the main result of [Yu3]) and N4 (Step 2 of [Yu1]). For
  [Yu2] the revised text is fair; the earlier version mentioned only the seven-vertex graph.
- *Does it overstate what is new?* No. Items 1 and 2 of "What is new here" are restricted to s, t ≥ 2,
  and to s ≥ 2 with H not bipartite; nothing in the three notes covers these cases. The passage says
  of both [Yu1] and [Yu2] that they are prior to the note; the same is missing for [Yu3] (N2).
- *Is anything used without credit?* I found nothing taken from the three notes in the parts of
  PROOF.md that I read (sections 1–5 and the proofs of Property 4 and Proposition 6.3). Lemma 2.2 is proved by a maximality argument and Lemma 2.1, not by the
  rank-and-closure argument of Step 1 of [Yu1]. The case s = 1 of Theorem B would also follow from
  Steps 2 and 3 of [Yu1] with a finite ω-forced graph H in place of K_{m,ℵ₁}, but the note does not
  claim that case. The dichotomy "some vertex is heavy to infinitely many rows, or every vertex is
  heavy to finitely many" occurs in both, but it is a common device in this subject.

### Task 6. The command in data_README.md

`grep ' NONE$' couplings_14.txt | cut -d' ' -f1` gives exactly eleven lines, all different. They are
the same strings as the first column of the eleven lines of open_14.txt that are not comments, **in
the same order** (`cmp` finds no difference). The word NONE also occurs in a comment at the head of
couplings_14.txt, but not at the end of the line, so the pattern does not select it. The file has 769
lines that are not comments, as stated. I also decoded the eleven strings: each has 14 vertices and
the number of edges given in open_14.txt.

## Not checked

- The Zenodo records themselves (titles, dates, DOIs, and whether the TeX files examined are the
  deposited ones), because the network was not used.
- The papers of Erdős–Hajnal, Baumgartner–Hajnal, Howe et al. and Li. I took from the note what it
  says about them, and did not check whether the relation of Part 1 of [Yu3] for the infinite
  bipartite graph H is classical.
- The rest of PROOF.md. I read sections 1–5 and part of section 6 only to compare the methods with
  those of the three notes, not to referee the proofs.
- Lean files, and the programs mentioned in data_README.md; in particular the command of task 6 was
  not run with its last part, `| ./admissible`.

FATAL 0, MAJOR 0, MINOR 4, TYPO 6
