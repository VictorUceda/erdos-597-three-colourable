# Adversarial referee report H · Sinks

## 1. Summary

No mathematical error or proof gap found in the new results. The verdict on Fact 9.9 concerns the printed graphs and words. Its program description needs correction. The live-triple change is essential and sufficient. I verified the two printed certificates and independently reproduced the classification up to 12 vertices. The authors’ examples command checks a different H₁ word. The old note also contains an invalid And(4) colouring, unrelated to the new implications. Line references A and P refer to ADDENDUM.md and PROOF_snapshot.md.

## 2. Individual verdicts

### Lemma 9.5 — verified, no error found

A16–28, P801–839. In ZFC, infinitely many occupied uncountable rows of Y survive deleting the first m+1 rows. Their countable union of chosen ℵ₁-subsets is large and has size exactly ℵ₁, regardless of the original sizes. Failure for every countable P ⊆ Y applies to each initial segment of the enumeration of Y′, including the empty one. At stage δ there are uncountably many eligible points in A and only countably many previous choices. W consists of ℵ₁ distinct points of A ⊆ X in row m. At most ξ+1 of these points can see y_ξ. This is countable, and y_ξ ∈ X lies above m. Thus Y′ ⊆ E_X(W). Largeness is upward closed, contradicting 9.1 for this **one** W. No simultaneous bound on exceptions for different slices, CH or uniformity over all slices is needed. The truncation in the Conventions is legitimate by heredity of richness. In 9.1 itself, countably many finite values of h permit thinning even for larger rows. The increasing rows allow the finite exclusions in the subsequence. In both directions each remaining vertex sees countably many points per other slice and none in its own, so 2.1 applies.

### Lemma 9.6 — verified, no error found

A30–45. The bad set Y is a subset of X. Under its assumed largeness, 9.5 supplies P ⊆ Y hitting A off a countable A₀. The equality at A40 is exact in both directions. For each c the left side is uncountable by heaviness. A countable union of countable sets is countable, first for the sets indexed by d in P and then for the fibres of c ↦ d(c). Thus one *bad* d is good, impossible. Negating largeness gives finitely many rows where the bad part is uncountable. Restricting to R leaves countably many bad points at most in every remaining row, each of which is uncountable in X. No fixed order of the rows of A and C is assumed.

In the CH graph of 10.1 a point has at most one neighbour in each higher row, so h is finite. A pattern taken inside Y above m already hits a tail of row m by P1109–1133, since its index and column bound are countable. This independently gives 9.5 there. The common neighbours counted in 9.6 are many possible **lower** vertices, not three intermediate vertices of paths with fixed endpoints. No tight rich counterexample to either lemma is possible by the arguments above.

### Definition — verified, no error found

A47–62, P841–857. Evaluate the disjunction once for the whole creation, not separately for each edge. The w variables and injectivity apply only where an open upper exists. A vertex satisfying both rules is ordinary. (S1) alone gives c(u)<c(v)<p(v)<p(u) on each oriented edge. Thus every neighbour of an (S3) vertex is open at its creation, and no other event observes the intermediate state of a sink. If there are no old open uppers at its neighbours, (S2) holds vacuously.

### Theorem 9.7 — verified, no error found

**Induction and α (A69–73, P878–885).** Deleting x preserves relative order, openness at every retained creation, immediate adjacency of surviving consecutive events and the pertinent inequalities. Open upper sets shrink by deletion, so every remaining witness w was already a witness and the restrictions on it persist. The status of a former sink may change to ordinary, harmlessly. For nonempty H, the induction hypothesis for H−x applies after reindexing h(v), which is countably infinite in α. The rows N(v) ∩ V_n are uncountable, independent, pairwise disjoint and tight by (1.1). Their union excludes v. Extra edges to v do not matter for a non-induced copy. The empty graph is automatic in either case.

**State boundaries and replacements (A75–79, P887–920).** Treat c(y)p(y) of a sink as a single transition. At all boundaries every open vertex has its uncountable slice, every created vertex its own row, every picked vertex its point. No invariant is required halfway through a transition. The old definition of live would retain a picked sink in the third position, which would be wrong. The new one requires both uppers now open, in creation order. By (S1) their lower vertex is open. On ordinary schedules the old definition is equivalent since (S2) at the later creation forces the earlier upper to be picked first. In the new proof no use is made of that inference for a sink.

For a shrink at v, (I1) at an upper endpoint, (I2) at a lower endpoint and (I4) in the middle slot are restrictions of universal assertions. (I3) only uses fixed points. In the last slot of (I4) only the row matters. This leaves precisely (I1) to open uppers and (I4) with first slot v. For a countable loss heaviness and ex on all relevant intersections are unchanged by (9.2), proving (A). For arbitrary uncountable subsets the two exceptions are (B). These are local implications for each still true clause, so one may preserve the valid clauses during a repair without assuming an as-yet-unrepaired clause. In particular (A) cannot undo an earlier repair.

**Ordinary creation (A81–82, P922–940).** Work first on the pre-creation state. All lower neighbours are open. At each u with an old open upper, (S2) gives unique w and no open upper of w. For each c in its current slice, (I1) gives a slice S(u) ∩ N(c) in X. Its ex is finite and only countably many values are possible. Shrink S(w) to an uncountable constant fibre. Neither exception of (B) occurs. If w repeats across u, use its current slice, so earlier constants persist. A source u of such a constant has an open upper and hence cannot be any target w. In fact w cannot be in L since (S1) would require p(y)<p(w), contradicting (S2). Step 2 avoids finitely many old rows, initial rows and finite exceptional sets in infinite R. The intersection of the finitely many co-countable heavy sets in this row is uncountable by (9.1), also when L is empty. This gives (I1) on new edges, no (I2) or (I3) arises and the only added (I4) clauses are exactly the prepared (u,w,y), with n(y) outside the relevant constant. Previously picked sinks enter only via inherited (I2).

**Ordinary pick (A84–87, P942–966).** The point φ(v) is chosen before any changes. By (S1) all upper neighbours are picked, including any earlier sinks. (I2) before the transition gives (I3) with each, while (I1) gives the uncountable slices S₀(u) ∩ N(φ(v)) for open lower neighbours, satisfying the new (I2). Here S₀ means pre-pick. Use all these replacements before countable repairs. For Claim 1, let x be a remaining open upper of u. Both x and v were open before the pick and neither is a sink. Hence (S2) at the later creation forces v earlier in creation order. Thus (u,v,x) was live and (I4) with c=φ(v) gives n(x) outside ex of the new S(u). Since n(x)>n(u), (9.1) permits the countable repair in S(x). Even a repair affecting several edges is harmless by (A). Moreover x cannot itself be a lower neighbour of v, whose creation is earlier than x. For Claim 2, a surviving triple based at u would give three distinct ordinary open uppers just before the pick. At the last creation the other two were open, violating (S2). Thus (B) costs no residual (I4). Triples involving v expire. No new triple arises by picking. All remaining (I1)–(I4) clauses persist.

**Atomic sink (A89–124).** All L are open and ordinary. With W={w_u : u ∈ L′}, the following are the exact roles of the restrictions.

- No open upper of w_u permits arbitrary uncountable shrinkage without either exception of (B). This condition is inherited from (S2). It also rules out an upper edge within W and the long shortcut in 9.8(b).
- Nonadjacency to y gives W disjoint from L, so no first-step target is a second-step target or a slice on which first-step goodness depends. It also rules out an edge inside L, since its upper endpoint would be such a w. It excludes the triangle in 9.8(b).
- Pairwise distinctness makes one goodness requirement per target sufficient. It excludes the need to intersect two possibly disjoint uncountable subsets. If another member of L were a lower neighbour of w_u, it too would have w_u as its unique upper. A member of W cannot be a lower neighbour of another member of W. Other lower neighbours of w_u are harmless, as shrinking the upper preserves (I1) towards each of them.

A member of L or W may occur in another live triple as middle or last. Neither can be first, as this would require two open uppers. The middle-slot shrink simply restricts c, and last-slot changes leave the row unchanged. No further disjointness hypothesis is needed.

For every u ∈ L′, (I1) gives the full hypothesis of 9.6 on the pre-step slices. There are finitely many exceptional rows for each goodness condition and each heaviness condition. Choose an unused strictly higher row in R avoiding their finite union. In it a single d meets every condition by finite intersection of co-countable sets. This assigns n(y), φ(y) without an intermediate S(y). Each first-step restriction is uncountable by goodness. By the role checks above (B) preserves all old clauses. In step two each S(u) is still its original slice just before its own replacement. Heaviness gives an uncountable new slice and hence (I2) for uy. The sole possible surviving open upper w_u has just the points c ensuring (I1) to S(u) ∩ N(d). No (I4) clause based at u can survive or be added. No neighbour of y was already picked, so no new (I3) yet. At the end y is picked and no new (I1) or live triple involves y. Read intermediate preservation claims on the old clauses, introducing the new (I2) clauses as the corresponding lower sets are updated.

Finally all created rows, including those for sinks, strictly increase in creation order. All φ are in the assigned rows and hence distinct. The final (I3) on every edge gives a subgraph embedding. The last line A124 uses S(u) just before u is picked.

### Remark “why only sinks” — verified, no error found

A126–135. All w_u that exist are open just before c(y), so the immediate pick precedes theirs. The single d is obtained by the finite intersection argument, with uncountable residual slices sufficient by (B). If y has an upper neighbour, (S1) puts that neighbour's two events strictly inside y's interval. In this construction the row must already be fixed for that interval. Later shrinkage can invalidate a guarantee concerning a previous slice. “Long before” only means earlier with intervening events. The unknown choice of row concerns trying to reverse the usual pick order, since ordinary (S2) is already handled by 9.2. The necessity of distinctness is for this particular proof. No general impossibility result for other methods follows. Finally in the proposed triangle the only conflict at c(y) is u with w. All other tests pass, including (S2) at the first two creations. Dropping nonadjacency would admit the triangle, violating the asserted orientation conclusion and, under CH, forcing.

**Stress test for the shared-w sentence.** In fact the simultaneous version of the lemma needed by that proof can fail under CH. This is separate from the proof of 9.7. Take the rich subsystem given by 9.1 in the graph of 10.1 as a tail, reindex its occupied rows increasingly and enumerate each by d(n,ξ), ξ<ω₁. Prepend three independent rows A₀,A₁,C. Write their points as a(i,α,β) in Aᵢ and c(α) in C, with all ordinal indices below ω₁. Join a(i,α,β) to c(α) only among C. Join c(α) to d(n,ξ) when ξ<α.

By CH list all countably infinite subsets of ω₁ as B_ν. For each α choose a binary colouring b_α of α splitting into two infinite parts every B_ν ⊆ α with ν<α. There are only countably many such demands and one can repeatedly give each two fresh points of opposite colours. Join a(i,α,β) to d(n,ξ) exactly when either ξ<α and b_α(ξ)=i, or α≤ξ<β. Add no other edges.

For uncountable J ⊆ ω₁ and either i, all but countably many ξ have uncountably many α ∈ J above ξ with b_α(ξ)=i. Otherwise take a countably infinite B_ν of failing ξ. The union of their countable sets of successful α is countable. Choose α ∈ J outside it above ν and sup B_ν, contradicting splitting. Consequently every uncountable W ⊆ Aᵢ with uncountable α-projection is seen heavily by co-countably many points of each tail row. With countable projection some fibre is uncountable, so all ξ at least that fibre index suffice. For a slice of C this is immediate from unboundedness. Thus the enlarged union is rich, with only finitely many possible exceptional early rows. It is tight since every large set is large on the tail, and h remains finite since each added vertex sees at most countably many points of each tail row.

Every c(α) is heavy to both Aᵢ. But for fixed d(n,ξ) only α≤ξ can give uncountable common neighbourhoods in **both** Aᵢ, since above ξ only one colour is available. That is at most countably many c. There are nevertheless uncountably many suitable c for each i separately for co-countably many d in each tail row. This confirms precisely the limitation in A131–133 and does not refute 9.6.

### Proposition 9.8(a) — verified, no error found

A137–146. Vertex deletion was checked in the induction. An edge deletion can only remove lower neighbours, witnesses or open uppers, and cannot turn a required nonedge into an edge. A remaining immediate pick stays immediate. Concatenation introduces no cross-edge, no split pair of consecutive events and no interaction between rules on the components.

### Proposition 9.8(b) — verified, no error found

A148–157. Creation times give a topological ordering. Along a directed path the strict pick inequalities reverse the order. For a shortcut ending at y, z₁ is an open upper of x just before c(y). Under (S2) its required early pick is impossible. Under (S3) it equals w_x, and for k=1 its adjacency to y is forbidden, while for k≥2 its still-open upper z₂ is forbidden. For three distinct intermediates wᵢ on paths u→wᵢ→z, the earlier two are still open at creation of the third because their picks follow p(z). The common bound of one old upper rules this out. Pairwise distinctness of the w_u in (S3) is not used here. Every acyclic orientation of a triangle has a shortcut.

The graph in 10.1 poses no contrary example. Its earlier-column recursion only needs countably many requirements at each point. Reachable vertices in a fixed row are finite by strictly increasing rows and at most one outgoing choice per row. Pairwise finite intersections of earlier out-neighbourhoods give a finite set of potential common targets to clear by the next row. This verifies the key exclusions (b)–(d) at P1113–1124. The pattern argument gives tightness. Restricting this orientation to any embedded non-induced copy preserves all forbidden configurations' absence, as required in 10.2.

### Fact 9.9 — verified, no error found

A159–210. I checked the actual printed words and graphs independently. The image of labels 0,…,11 of H₁ in the first graph6 graph is (0,2,4,6,8,10,1,3,5,7,9,11). All 24 edges agree. All 23 edges for H₂ agree literally with the second code. Both words have the correct multiplicities, matching events, nested intervals for every edge and precisely the listed nonempty conflicts. The full conflict list (creation followed by ordered pairs (u,w)) is

- H₁ — 2 (0,3), 8 (6,3), 4 (6,8), 10 (0,2), 9 (0,2) (6,8).
- H₂ — 8 (1,5) (2,6), 9 (0,4) (2,6), 10 (0,4) (1,5), 7 (0,4) (1,5) (2,6).

Every w has no open upper there. For 4,10 in H₁ and 8,9,10 in H₂, the w's are distinct non-neighbours, the full neighbourhood has been created and y is picked next, ahead of the w's. Elsewhere all existing w's are picked first. The proof by hand is correct. The claim about the supplied program at A203–204 is independently false (objection 1).

### New Theorem 11.1(c) — verified, no error found

A216–222. The ordinary positive certificates in 9.4(c) and 9.2 cover all triangle-free 12-vertex graphs outside the original 37. The two words above and 9.7 cover H₁,H₂. The 24 noncovers plus 11 covers with no admissible orientation fail under CH by the contrapositive of 10.2 and 6.1(a). The MA(ℵ₁) statement follows from 6.1(b) and (a), not from the orientation computation. This citation is missing from A221–222 but already present at P1175–1177. The word “unless” is an exception to the ZFC guarantee, not an unconditional assertion of non-forcing for those 35.

### New Corollary H — verified, no error found

A224–239. Read this as a metamathematical assertion for each fixed finite graph, up to isomorphism.

- (iii) ⇒ (ii) and (i). For up to 10 vertices use 9.4(a), at 11 use 9.4(b), at 12 use the positive part of 9.4(c) plus 9.9. The empty graph has the empty word. Use 9.3(d) or 9.8(b) for the orientation, 9.2 or 9.7 for forcing, and 6.1(a) for the partition relation.
- (ii) ⇒ (iii). A triangle has no Hasse orientation. The 11-vertex exclusions follow from 10.3, the 35 at order 12 from the exhaustive orientation check. Each lacks the orientation in (ii).
- (i) ⇒ (ii). If that concrete orientation fails to exist, the finite obstruction is absolute and checkable in ZFC. Under CH, 10.2 with 6.1(a) then refutes the relation. Relative consistency Con(ZFC) ⇒ Con(ZFC+CH) rules out a ZFC proof. No inference from mere consistency to truth of arbitrary arithmetic is required. The last sentence on MA(ℵ₁) again uses 6.1. No consistency assumption about MA is needed for that conditional.

The proof discloses computational dependence, but the positive coverage requires exhaustive **graph generation** and valid certificates, while each negative orientation assertion requires exhaustive **orientation** exclusion or an equivalent proof. Neither new conclusion needs the claimed nonexistence of ordinary schedules on H₁,H₂, nor a complete search for schedules with sinks. The two new positive cases are checkable by hand. The cross-reference from A206–210 to §11 is harmless provided the classification computation is retained as an independent input there.

## 3. Objections

1. **MINOR — A203–204, code/sinks.py 47–50 and 274–283.** The claim that the examples command checks the two displayed sequences is false for H₁, even up to relabelling. The 10th event repeats the 4th symbol in A170 but the 5th in the program constant. Both are valid certificates, so this is a reproducibility defect only. Replace WORD_C12_23 with `0216435aa688997bb2457013` in the graph6 labelling above and document the map, or check the circulant directly with the printed word. H₂ matches.
2. **ERROR — ancillary, P1180–1181, pre-existing and outside the new implications.** The consecutive blocks do not colour the stated And(4) on ℤ/11. Vertices 0 and 1 already contradict this. Colour vertex i in {0,…,10} by i mod 3 instead. Positive differences of edge endpoints are 1,4,7,10. This fixes the unrelated ω₁² illustration. No step of new Corollary H needs that colouring.
3. **MINOR — A206–210, A221–222 and A232–239, read with P1056–1059, P1162–1165 and P1202–1207.** The compressed proof omits the MA citation and the bridge from forcing to the relation. Fact 10.3 itself classifies only the two order-11 cases, despite the broader citation at P1057–1058. Replacing the §11 proof wholesale would also lose the location and command of the order-12 computation cited from §9. Retain the independent `scripts/orientations.py classify` paragraph, the 24+11 breakdown and data reference. Cite 6.1(a),(b) explicitly in both new conclusions. Say that exhaustive triangle-free generation plus certificates proves positive coverage and exhaustive orientation exclusion settles the bad list. No mathematical gap remains with the existing inputs.
4. **MINOR — integration at A3–6 and A214, P20–21, P294–295, P1058–1059, P1197–1207, P1242–1248 and graphs/no_schedule_12_tags.txt line 3.** A literal insertion plus replacement of only the named statements leaves the two graphs labelled “undecided” and an answered question in the note. Update the scope to 12, remove Question 11.3(2), mark the first inclusion in (3) as strict if invoking the exhaustive ordinary search, and ask about the remaining inclusion or the enlarged class. Update the good-tag legend. Statements about the old ordinary schedules alone should retain their 37 exceptions.
5. **COSMETIC — A12–13, A75–79 and A126–130.** “Two further conditions” counts the two new restrictions on witnesses and leaves the immediate-pick convention implicit. “Long before” has no quantitative meaning. Say “for a vertex with no upper neighbours, picked immediately, subject to nonadjacency and distinctness of the old witnesses.” Explicitly say invariants are checked at block boundaries and the unresolved row choice concerns reversing the pick order for a nonterminal vertex. These readings already follow from the detailed text. In fact for a vertex with no upper neighbours moving its pick immediately after its creation only removes an open vertex at intervening events and can only help constraints there.

## 4. Computations and limits

All commands were run from H, offline, using independent Python standard-library code. The scripts do not import the authors' programs. The graph6 inputs, word constants for comparison and displayed lines are data. Run with assertions enabled.

```sh
/opt/miniconda3/bin/python3 -B certificates.py > certificates.log
/opt/miniconda3/bin/python3 -B exhaustive.py > exhaustive.log
/opt/miniconda3/bin/python3 -B -u search.py small > small.log
/opt/miniconda3/bin/python3 -B -u search.py special > special.log
/opt/miniconda3/bin/python3 -B layers.py > layers.log
/opt/homebrew/bin/geng -u -t 11 2> count11.log
/opt/homebrew/bin/geng -u -t 12 2> count12.log
/opt/homebrew/bin/geng -q -t 12 | /opt/homebrew/bin/pickg -q -j1: > maximal12.g6
/opt/miniconda3/bin/python3 -B -u frontier.py generate > frontier.log
/opt/miniconda3/bin/python3 -B frontier.py check > frontier_check.log
```

**Words and orientations.** certificates.py reads the printed events and H₂ edges from the addendum. It checks multiplicities, interval nesting, open sets, both creation rules, then the creation orientation by reverse topological reachability and counting length-two paths. A direct adjacency-preserving bijection search also identifies both order-11 graphs. In this packet the manuscript paths scripts/ and data/ correspond to code/ and graphs/. The log gives all event conflicts and the mismatch in objection 1. exhaustive.py generates all words up to relabelling by creation order and every compatible graph by subsets of nested pairs. In orders 1 through 5 the legal word/graph counts were 1, 4, 36, 596, 16,324. The counts with actual sinks were 0, 0, 1, 42, 1,965. Zero orientation violations.

**Search.** search.py stores an ordered queue of open uppers at each vertex. Two coexisting ordinary uppers must leave in queue order by (S2). It tries creation orders and takes eligible picks immediately. A legal ordinary pick moved forward has no uncreated neighbour or outstanding earlier pick obligation, and removing one open vertex cannot hurt intervening creations. When legal, an immediate terminal pair can also be moved forward by deleting its later occurrences first. All constraints on vertices already present remain respected. No negative search answer is needed to certify the enlarged classification. Every returned word was checked separately.

| Input via geng or local file | Graphs | Found | Returned word uses a sink |
|---|---:|---:|---:|
| All graphs on 1, 2, 3, 4, 5, 6, 7 vertices respectively | 1, 2, 4, 11, 34, 156, 1,044 | 1, 2, 3, 7, 14, 38, 107 | 0, 0, 0, 0, 1, 4, 23 |
| Triangle-free order 8 | 410 | 410 | 126 |
| Triangle-free order 9 | 1,897 | 1,897 | 840 |
| Triangle-free order 10 | 12,172 | 12,172 | 6,891 |
| two_exceptions_11.g6 | 2 | 0 | 0 |
| no_schedule_12.g6 | 37 | 2 | 2 |

The use of a sink in a returned word need not imply necessity. For the last two successes the ordinary-only search also returned no solution. Output words in no_schedule_12.g6.words give independent alternative certificates.

**Orientation exclusion.** layers.py uses a different search space from the authors' edge backtracking. It enumerates DAGs by their unique successive sets of all sources. Each layer is a nonempty independent set and every vertex after the first layer has a parent in the immediately preceding layer. These conditions suffice, since orienting from earlier layers then recovers exactly these rounds of source removal. For each vertex all earlier neighbours are its parents. A shortcut occurs exactly when two parents are comparable in reachability. Once comparable, deferring the child cannot help. A triple diamond into the vertex occurs exactly when three parents have a common parent. The full log gives graph6, edge count, Hasse count, admissible count and tag.

| Graph or group | Hasse | Without triple diamond |
|---|---:|---:|
| Grötzsch | 0 | 0 |
| And(4) | 176 | 0 |
| H₁ | 240 | 240 |
| H₂ | 256 | 256 |
| 24 order-12 noncovers | 0 each | 0 each |
| 11 remaining order-12 covers | positive each | 0 each |

All tags agreed. The order-12 files match as sets, with exactly the two stated good codes.

**Independent check of all positive cases through 12.** geng counts were 105,071 and 1,262,180. I avoided relying on missing individual ordinary certificates by reducing to 475 positive graphs. A maximal triangle-free graph has a common neighbour for every nonedge and conversely. Filtering for that property gave 147 maximal order-12 graphs, 9 in the original exception list E of 37. The 856 single-edge deletions from E gave 365 distinct types after canonical labelling with labelg, 28 in E. There are 475 distinct types outside E in these two lists combined. All 475 obtained ordinary words, saved in frontier.words and independently rechecked against the required set of canonical representatives. The second pass printed “all ordinary words and orientations checked”.

Indeed any triangle-free 12-vertex graph outside E can be extended one edge at a time to a maximal one. Either that maximal graph lies outside E, or at the first entry into E the previous graph was a single-edge deletion outside E. In either case the original graph inherits a verified word. Adding isolated vertices reduces smaller orders to 12. Exactly two types in E have isolated vertices, each with a single isolate and the stated order-11 exception remaining. This proves the claimed coverage, using only hereditary closure and positive words in addition to the finite generation and isomorphism checks.

**Limits.** I relied on nauty for generation, filtering and canonical labelling. I did not verify nauty itself, search individually for schedules on all 1,262,180 graphs, inspect an external certificate archive, formalize the proof or consult external literature. The MA result is taken from 6.1 as instructed. The ordinary-only negative tests for H₁,H₂ are ancillary. No authors' files were modified.
