import FormalConjectures.ErdosProblems.«597»
/-
Erdős Problem 597, finite case: `ω₁² → (ω₁·ω, G)²` for every finite graph `G` of chromatic number
at most three.

Author: Víctor Uceda Uceda (victoruceda2@gmail.com).
Written with AI assistance; see the README of the repository for the disclosure, the written
proof and the credits.

Licensed under the Apache License, Version 2.0.

Part 1 of this file (the declarations `W`, `V`, `w_big`, `w_iic`, `v_count`, `count_slice`, `thin`,
`pick`, `emb_big`, `emb_inf`, `big_diff`, `Edge`, `Pattern`, `lex_initial`) is taken, with two small
changes (an explicit set in `thin`; `Set.insert_Iio` instead of a deprecated name in `w_iic`), from
the formal proof of the Erdős–Hajnal relation `ω₁² → (ω₁·ω, 3)²` in the repository
`lefttosolve2/open-math-agents` (`proofs/Erdos597.erdos_597.variants.erdos_hajnal.lean`, git blob
`de093fa3`, Apache License 2.0). The lemmas `sparse_in` and `red_of_pattern` are rearrangements of
the lemmas `sparse` and `square_rel` of that file. Everything else is new.
-/
import Mathlib.SetTheory.Cardinal.Aleph
import Mathlib.SetTheory.Cardinal.Arithmetic
import Mathlib.SetTheory.Ordinal.Exponential
import Mathlib.Data.Set.Countable
import Mathlib.Data.Fintype.Card
import Mathlib.Data.Fintype.EquivFin
import Mathlib.Data.Fintype.Sum
import Mathlib.Data.Fintype.Option
import Mathlib.Combinatorics.SimpleGraph.Clique
import Mathlib.Combinatorics.SimpleGraph.Coloring.Vertex
import Mathlib.Tactic
import FormalConjecturesForMathlib.SetTheory.Ordinal.PartitionRelation

set_option linter.style.moduleDocstring false

/-!
# `ω₁² → (ω₁·ω, G)²` for every finite 3-colourable graph `G`

View `ω₁²` as the lexicographically ordered grid `ω₁ × ω₁`, with rows `{i} × ω₁`. The blue graph
is a relation `E i a j b` (the points `(i, a)` and `(j, b)` are joined). An *independent rectangle*
(`Pattern`) is a choice of `ω` rows and of an uncountable set in each of them with no blue edge
inside the union; it is a red set of order type `ω₁·ω`.

An edge between `(i, a)` and `(j, b)` with `i < j` is *descending* if `b < a` and *ascending*
otherwise. A point has only countably many ascending neighbours in each earlier row and only
countably many descending neighbours in each later row.

* `row_clique`, `stock_sparse`, `stock_clique`, `reduction` (Part 4): if there is neither an
  independent rectangle nor a clique with `n` points, one can pass to uncountable subsets of all
  rows on which the graph of descending edges still has no independent rectangle.
* `lemmaAB` (Part 5): in a graph with independent rows and countable forward degrees, without
  independent rectangle, there is a set `X` with uncountably many uncountable rows such that for
  every uncountable piece `U` of a row of `X`, all points of `X` in later rows, except those of
  a set with only countably many uncountable rows, have uncountably many neighbours in `U`.
* `tops`: hence, for every `s`, there are `s` points and uncountable pieces of `ω` rows, all of
  whose points are joined to the `s` points.
* `core`: `max_heavy`/`heavy_or_pat` (complete bipartite graphs in `ω` rows) inside these pieces
  give three families of `N` points, points of different families being joined: `K_{N,N,N}`.
* `erdos_597_finite_of_colorable_three` : **the finite case of Erdős Problem 597 for every finite
  graph with a proper 3-colouring**. Its statement is the Formal Conjectures statement
  `Erdos597.erdos_597.variants.finite` with the hypothesis `G.CliqueFree 4` replaced by the
  stronger hypothesis `G.Colorable 3`.
* `erdos_597_finite_of_apex_bipartite`, `erdos_597_finite_of_card_le_five` : two corollaries; the
  second is the Formal Conjectures statement with the extra hypothesis `Fintype.card W ≤ 5`.
-/

open Set Ordinal Cardinal
universe u
namespace ThreeCol597

/-! ## Part 1: counting lemmas (from the Erdős–Hajnal formalisation, see the header) -/

private abbrev W := (ω₁ : Ordinal.{u}).ToType
private abbrev V := (ω : Ordinal.{u}).ToType

private theorem w_big : ¬ (univ : Set W.{u}).Countable := by
  rw [← Cardinal.le_aleph0_iff_set_countable, Cardinal.mk_univ, Cardinal.mk_toType,
    Ordinal.card_omega]
  exact not_le.mpr Cardinal.aleph0_lt_aleph_one

private theorem w_iic (x : W) : (Iic x).Countable := by
  have h : (Iio x).Countable := by
    apply Cardinal.le_aleph0_iff_set_countable.mp
    apply Cardinal.lt_aleph_one_iff.mp
    have a := Cardinal.mk_Iio_lt x (by simp [W])
    simpa [W] using a
  simpa only [Set.insert_Iio] using h.insert x

private instance v_count : Countable V.{u} := by
  apply Cardinal.mk_le_aleph0_iff.mp
  simp [V]

private theorem count_slice {α : Type*} (X : Set α) (hX : ¬X.Countable) (f : α → ℕ) :
    ∃ n : ℕ, ¬ {x ∈ X | f x = n}.Countable := by
  by_contra! h
  apply hX
  apply (countable_iUnion h).mono
  intro a ha
  exact mem_iUnion.mpr ⟨f a, ha, rfl⟩

/-- Thin an uncountable family of finite sets until all but finitely many coordinates
occur only countably often. Maximize the size of a common finite subset. -/
private theorem thin {α β : Type*} (X : Set α) (hX : ¬X.Countable) (F : α → Finset β) :
    ∃ (Y : Set α) (r : Finset β), Y ⊆ X ∧ ¬Y.Countable ∧
      ∀ b ∉ r, {x ∈ Y | b ∈ F x}.Countable := by
  classical
  obtain ⟨n, hn⟩ := count_slice X hX (fun x => (F x).card)
  let U := {x ∈ X | (F x).card = n}
  let P (k : ℕ) := ∃ r : Finset β, r.card = k ∧ ¬ {x ∈ U | r ⊆ F x}.Countable
  have p0 : P 0 := ⟨∅, rfl, by simpa [U] using hn⟩
  obtain ⟨r, hr, hY⟩ := Nat.findGreatest_spec (P := P) (Nat.zero_le n) p0
  refine ⟨{x ∈ U | r ⊆ F x}, r, fun x hx => hx.1.1, hY, ?_⟩
  intro b hb
  by_contra H
  let T := {x ∈ U | insert b r ⊆ F x}
  have ht : ¬T.Countable := fun h => H (h.mono (fun x hx =>
    (show x ∈ T from ⟨hx.1.1, Finset.insert_subset_iff.mpr ⟨hx.2, hx.1.2⟩⟩)))
  obtain ⟨x,hx⟩ : T.Nonempty := Set.nonempty_iff_ne_empty.mpr fun h => ht (h ▸ countable_empty)
  have hle : (insert b r).card ≤ n := (Finset.card_le_card hx.2).trans_eq hx.1.2
  refine Nat.findGreatest_is_greatest (P := P) ?_ hle ⟨_, rfl, ht⟩
  rw [Finset.card_insert_of_notMem hb, hr]
  omega

/-- Choose along a well-order with countable initial segments, avoiding countably
many exceptions imposed by each earlier choice. -/
private theorem pick {D : Type*} [LinearOrder D] [WellFoundedLT D]
    (hc : ∀ d : D, (Iio d).Countable) {α : Type*}
    (X : D → Set α) (hX : ∀ d, ¬(X d).Countable)
    (B : D → α → D → Set α) (hB : ∀ i a, a ∈ X i → ∀ j, (B i a j).Countable) :
    ∃ f : D → α, (∀ i, f i ∈ X i) ∧ ∀ i j, i < j → f j ∉ B i (f i) j := by
  classical
  have step (j : D) (g : ∀ i, i < j → X i) :
      ∃ x : X j, ∀ i (h : i < j), x.val ∉ B i (g i h).val j := by
    let T := ⋃ i : Iio j, B i.val (g i.val i.property).val j
    have : Countable (Iio j) := hc j
    have hT : T.Countable := countable_iUnion fun i => hB _ _ (g _ i.property).property _
    have hns : ¬ X j ⊆ T := fun h => hX j (hT.mono h)
    obtain ⟨x, hx, hn⟩ := Set.not_subset.mp hns
    exact ⟨⟨x,hx⟩, fun i hi hm => hn (mem_iUnion.mpr ⟨⟨i,hi⟩,hm⟩)⟩
  let f : (j : D) → X j := wellFounded_lt.fix fun j g => (step j g).choose
  refine ⟨fun j => (f j).val, fun j => (f j).property, ?_⟩
  intro i j hij
  have heq : f j = (step j (fun i _ => f i)).choose := WellFounded.fix_eq _ _ _
  exact (show (f j).val ∉ B i (f i).val j from by
    nth_rw 1 [heq]
    exact (step j (fun i _ => f i)).choose_spec i hij)

private theorem emb_big {X : Set W.{u}} (hX : ¬ X.Countable) :
    ∃ f : W.{u} → W.{u}, StrictMono f ∧ ∀ x, f x ∈ X := by
  have h : typeLT W ≤ typeLT X := by
    calc
      _ = (ℵ₁ : Cardinal.{u}).ord := (Ordinal.type_toType _).trans (Cardinal.ord_aleph 1).symm
      _ ≤ _ := Cardinal.ord_le.mpr (by simpa only [Ordinal.card_type, Cardinal.aleph_one_le_iff,
        lt_iff_not_ge, Cardinal.le_aleph0_iff_set_countable] using hX)
  obtain ⟨e⟩ := Ordinal.type_le_iff'.mp h
  exact ⟨fun x => (e x).val, fun _ _ h => e.map_rel_iff.mpr h, fun x => (e x).property⟩

private theorem emb_inf {X : Set W.{u}} (hX : X.Infinite) :
    ∃ f : V.{u} → W.{u}, StrictMono f ∧ ∀ x, f x ∈ X := by
  have := hX.to_subtype
  have h : typeLT V.{u} ≤ typeLT X := by
    rw [Ordinal.type_toType, ← Cardinal.ord_aleph0, Cardinal.ord_le, Ordinal.card_type]
    exact Cardinal.aleph0_le_mk _
  obtain ⟨e⟩ := Ordinal.type_le_iff'.mp h
  exact ⟨fun x => (e x).val, fun _ _ h => e.map_rel_iff.mpr h, fun x => (e x).property⟩

private theorem big_diff {α : Type*} {X T : Set α} (hX : ¬X.Countable) (hT : T.Countable) :
    ¬(X \ T).Countable := by
  intro h
  apply hX
  exact (h.union hT).mono (fun x hx => by by_cases ht : x ∈ T <;> simp [hx, ht])

/-- The blue graph on the grid: `E i a j b` says that `(i, a)` and `(j, b)` are joined. -/
private abbrev Edge := W.{u} → W.{u} → W.{u} → W.{u} → Prop

/-- An independent rectangle: `ω` rows and an uncountable set in each, with no edge. -/
private def Pattern (E : Edge.{u}) : Prop :=
  ∃ (f : V.{u} → W.{u}) (c : V.{u} → W.{u} → W.{u}), StrictMono f ∧
    (∀ i, StrictMono (c i)) ∧ ∀ i a j b, ¬E (f i) (c i a) (f j) (c j b)

private theorem lex_initial (d : W.{u} ×ₗ V.{u}) : (Iio d).Countable := by
  have h := ((w_iic (ofLex d).1).prod (countable_univ (α := V.{u}))).image toLex
  refine h.mono ?_
  intro e he
  exact ⟨ofLex e, ⟨(Prod.Lex.lt_iff.mp he).elim le_of_lt (fun h => h.1.le), trivial⟩, rfl⟩

/-! ## Part 2: selection inside prescribed sets -/

/-- Selection lemma. If every chosen point has only countably many neighbours in every `X j`,
there is an independent rectangle inside the sets `X i`. -/
private theorem sparse_in (E : Edge.{u}) (hsym : ∀ i a j b, E i a j b → E j b i a)
    (hloop : ∀ i a, ¬E i a i a)
    (f : V.{u} → W.{u}) (X : V.{u} → Set W.{u})
    (hX : ∀ i, ¬(X i).Countable)
    (hs : ∀ i a, a ∈ X i → ∀ j, {b ∈ X j | E (f i) a (f j) b}.Countable) :
    ∃ c : V.{u} → W.{u} → W.{u}, (∀ i, StrictMono (c i)) ∧ (∀ i a, c i a ∈ X i) ∧
      ∀ i a j b, ¬E (f i) (c i a) (f j) (c j b) := by
  let row (d : W.{u} ×ₗ V.{u}) := (ofLex d).2
  let B (d : W.{u} ×ₗ V.{u}) (a : W) (e : W.{u} ×ₗ V.{u}) :=
    Iic a ∪ {b ∈ X (row e) | E (f (row d)) a (f (row e)) b}
  obtain ⟨c, hc, hb⟩ := pick lex_initial (fun d => X (row d)) (fun d => hX _)
    B (fun d a ha e => (w_iic a).union (hs _ _ ha _))
  refine ⟨fun i a => c (toLex (a,i)), ?_, fun i a => hc (toLex (a,i)), ?_⟩
  · intro i a b hab
    exact lt_of_not_ge fun hn => hb _ _ (Prod.Lex.toLex_lt_toLex.mpr (Or.inl hab)) (Or.inl hn)
  · intro i a j b he
    let d := toLex (a,i)
    let e := toLex (b,j)
    rcases lt_trichotomy d e with h|h|h
    · exact hb d e h (Or.inr ⟨hc e, he⟩)
    · have hij : i = j := congrArg (fun x => (ofLex x).2) h
      have hab : a = b := congrArg (fun x => (ofLex x).1) h
      subst j; subst b
      exact hloop _ _ he
    · exact hb e d h (Or.inr ⟨hc d, hsym _ _ _ _ he⟩)

/-! ## Part 3: complete bipartite graphs in `ω` rows; red sets; the two target configurations -/

/-- Among the finite sets `S` with `{b ∈ Y | ∀ a ∈ S, R a b}` uncountable, take one of maximal
size below `s`. If no such set has `s` elements, every point outside `S` is related to only
countably many points of that common neighbourhood. -/
private theorem max_heavy {α β : Type*} (R : α → β → Prop) (Y : Set β) (hY : ¬Y.Countable)
    (s : ℕ) (hs : ∀ S : Finset α, S.card = s → {b ∈ Y | ∀ a ∈ S, R a b}.Countable) :
    ∃ S : Finset α, ¬{b ∈ Y | ∀ a ∈ S, R a b}.Countable ∧
      ∀ w, w ∉ S → {b ∈ Y | (∀ a ∈ S, R a b) ∧ R w b}.Countable := by
  classical
  let P (k : ℕ) := ∃ S : Finset α, S.card = k ∧ ¬{b ∈ Y | ∀ a ∈ S, R a b}.Countable
  have p0 : P 0 := by
    refine ⟨∅, rfl, fun h => hY (h.mono ?_)⟩
    intro b hb
    exact And.intro hb (fun a ha => absurd ha (Finset.notMem_empty a))
  have hspec : P (Nat.findGreatest P s) := Nat.findGreatest_spec (P := P) (Nat.zero_le s) p0
  obtain ⟨S, hS, hbig⟩ := hspec
  refine ⟨S, hbig, ?_⟩
  intro w hw
  by_contra H
  have hP : P (S.card + 1) := by
    refine ⟨insert w S, Finset.card_insert_of_notMem hw, fun hc => H (hc.mono ?_)⟩
    intro b hb
    refine And.intro hb.1 (fun a ha => ?_)
    rcases Finset.mem_insert.mp ha with rfl | ha'
    · exact hb.2.2
    · exact hb.2.1 a ha'
  have hle : Nat.findGreatest P s ≤ s := Nat.findGreatest_le s
  rcases Nat.lt_or_ge (Nat.findGreatest P s) s with hlt | hge
  · have h1 : Nat.findGreatest P s < S.card + 1 := by omega
    have h2 : S.card + 1 ≤ s := by omega
    exact Nat.findGreatest_is_greatest (P := P) (n := s) h1 h2 hP
  · have h3 : S.card = s := by omega
    exact hbig (hs S h3)

/-- Complete bipartite graphs. For `ω` rows `f i` and uncountable sets `X i` in them: if no `s`
points have uncountably many common neighbours in a single `X i`, the sets `X i` contain an
independent rectangle. -/
private theorem heavy_or_pat (E : Edge.{u}) (hsym : ∀ i a j b, E i a j b → E j b i a)
    (hloop : ∀ i a, ¬E i a i a) (f : V.{u} → W.{u}) (X : V.{u} → Set W.{u})
    (hX : ∀ i, ¬(X i).Countable) (s : ℕ)
    (hs : ∀ (i : V.{u}) (S : Finset (W.{u} × W.{u})), S.card = s →
      {b ∈ X i | ∀ p ∈ S, E p.1 p.2 (f i) b}.Countable) :
    ∃ c : V.{u} → W.{u} → W.{u}, (∀ i, StrictMono (c i)) ∧ (∀ i a, c i a ∈ X i) ∧
      ∀ i a j b, ¬E (f i) (c i a) (f j) (c j b) := by
  classical
  have h1 (i : V.{u}) := max_heavy (fun (p : W.{u} × W.{u}) (b : W.{u}) => E p.1 p.2 (f i) b)
    (X i) (hX i) s (hs i)
  choose S hbig hmax using h1
  let bad (j : V.{u}) : Set W.{u} := ⋃ i, {b | (f j, b) ∈ S i}
  have hbad (j : V.{u}) : (bad j).Countable := by
    apply countable_iUnion
    intro i
    apply Set.Finite.countable
    apply ((S i).image Prod.snd).finite_toSet.subset
    intro b hb
    exact Finset.mem_coe.mpr (Finset.mem_image.mpr ⟨(f j, b), hb, rfl⟩)
  let X' (j : V.{u}) : Set W.{u} := {b ∈ X j | ∀ p ∈ S j, E p.1 p.2 (f j) b} \ bad j
  have hX' (j : V.{u}) : ¬(X' j).Countable := big_diff (hbig j) (hbad j)
  obtain ⟨c, hc, hmem, hno⟩ := sparse_in E hsym hloop f X' hX' (by
    intro i a ha j
    have hnot : (f i, a) ∉ S j := fun hin => ha.2 (mem_iUnion.mpr ⟨j, hin⟩)
    apply (hmax j (f i, a) hnot).mono
    intro b hb
    exact ⟨hb.1.1.1, hb.1.1.2, hb.2⟩)
  exact ⟨c, hc, fun i a => (hmem i a).1.1, hno⟩

/-- An independent rectangle of the blue graph is a red set of order type `ω₁·ω`. -/
private theorem red_of_pattern {A : Type} [LinearOrder A] [WellFoundedLT A]
    (e : W.{0} ×ₗ W.{0} ≃o A)
    (red blue : SimpleGraph A) (hcomp : IsCompl red blue)
    (hpat : Pattern (fun i a j b => blue.Adj (e (toLex (i, a))) (e (toLex (j, b))))) :
    ∃ s : Set A, red.IsClique s ∧ typeLT s = ω₁ * ω := by
  obtain ⟨f, c, hf, hc, hnone⟩ := hpat
  let g (x : V.{0} ×ₗ W.{0}) : A := e (toLex (f (ofLex x).1, c (ofLex x).1 (ofLex x).2))
  have hg : StrictMono g := by
    intro x y h
    apply e.lt_iff_lt.mpr
    apply Prod.Lex.toLex_lt_toLex.mpr
    rcases Prod.Lex.lt_iff.mp h with h|⟨he,h⟩
    · exact Or.inl (hf h)
    · exact Or.inr ⟨congrArg f he, by simp only [he]; exact hc _ h⟩
  refine ⟨Set.range g, ?_, ?_⟩
  · rintro _ ⟨x,rfl⟩ _ ⟨y,rfl⟩ hne
    have hab : (red ⊔ blue).Adj (g x) (g y) := by rw [hcomp.sup_eq_top]; exact hne
    exact hab.resolve_right (hnone _ _ _ _)
  · have ht := (hg.orderIso g).toRelIsoLT.ordinalType_congr
    calc
      _ = typeLT (V.{0} ×ₗ W.{0}) := ht.symm
      _ = ω₁ * ω := by
        change type (Prod.Lex (α := V.{0}) (β := W.{0}) (· < ·) (· < ·)) = _
        rw [type_prod_lex, type_toType, type_toType]

/-- Three families of `N` points, points of different families being joined: `K_{N,N,N}`. -/
private def HasTri (E : Edge.{u}) (N : ℕ) : Prop :=
  ∃ σ : Fin 3 → Fin N → W.{u} × W.{u}, (∀ k, Function.Injective (σ k)) ∧
    ∀ k l, k ≠ l → ∀ x y, E (σ k x).1 (σ k x).2 (σ l y).1 (σ l y).2

/-- A clique with `n` points. -/
private def HasClique (E : Edge.{u}) (n : ℕ) : Prop :=
  ∃ K : Finset (W.{u} × W.{u}), K.card = n ∧ ∀ p ∈ K, ∀ q ∈ K, p ≠ q → E p.1 p.2 q.1 q.2

/-! ## Part 4: reduction to "descending" edges -/

/-- Initial segments of `V = ω` are finite. -/
private theorem v_iio (d : V.{u}) : (Iio d).Finite := by
  apply Cardinal.lt_aleph0_iff_set_finite.mp
  have a := Cardinal.mk_Iio_lt d (by simp [V])
  simpa [V] using a

private theorem v_iic (d : V.{u}) : (Iic d).Finite := by
  simpa only [Set.insert_Iio] using (v_iio d).insert d

private instance v_inf : Infinite V.{u} := Cardinal.infinite_iff.mpr (by simp [V])

/-- A finite version of `pick`: choose along a well-order with finite initial segments,
avoiding finitely many exceptions imposed by each earlier choice. -/
private theorem pick_fin {D : Type*} [LinearOrder D] [WellFoundedLT D]
    (hc : ∀ d : D, (Iio d).Finite) {α : Type*}
    (X : D → Set α) (hX : ∀ d, (X d).Infinite)
    (B : D → α → D → Set α) (hB : ∀ i a, a ∈ X i → ∀ j, (B i a j).Finite) :
    ∃ f : D → α, (∀ i, f i ∈ X i) ∧ ∀ i j, i < j → f j ∉ B i (f i) j := by
  classical
  have step (j : D) (g : ∀ i, i < j → X i) :
      ∃ x : X j, ∀ i (h : i < j), x.val ∉ B i (g i h).val j := by
    let T := ⋃ i : Iio j, B i.val (g i.val i.property).val j
    have : Finite (Iio j) := (hc j).to_subtype
    have hT : T.Finite := Set.finite_iUnion fun i => hB _ _ (g _ i.property).property _
    have hns : ¬ X j ⊆ T := fun h => hX j (hT.subset h)
    obtain ⟨x, hx, hn⟩ := Set.not_subset.mp hns
    exact ⟨⟨x,hx⟩, fun i hi hm => hn (mem_iUnion.mpr ⟨⟨i,hi⟩,hm⟩)⟩
  let f : (j : D) → X j := wellFounded_lt.fix fun j g => (step j g).choose
  refine ⟨fun j => (f j).val, fun j => (f j).property, ?_⟩
  intro i j hij
  have heq : f j = (step j (fun i _ => f i)).choose := WellFounded.fix_eq _ _ _
  exact (show (f j).val ∉ B i (f i).val j from by
    nth_rw 1 [heq]
    exact (step j (fun i _ => f i)).choose_spec i hij)

/-- Free sets for a set mapping on `ω` with finite values (forward direction only). -/
private theorem free_rows_V (R : V.{u} → Finset V.{u}) :
    ∃ g : V.{u} → V.{u}, StrictMono g ∧ ∀ k l, k < l → g l ∉ R (g k) := by
  obtain ⟨g, -, h⟩ := pick_fin (D := V.{u}) v_iio (fun _ => univ) (fun _ => Set.infinite_univ)
    (fun _ a _ => Iic a ∪ ↑(R a)) (fun _ a _ _ => (v_iic a).union (R a).finite_toSet)
  exact ⟨g, fun k l hkl => lt_of_not_ge fun hle => h k l hkl (Or.inl hle),
    fun k l hkl hm => h k l hkl (Or.inr hm)⟩

/-- An infinite subset of `ω` contains an increasing `ω`-sequence. -/
private theorem emb_inf_V {M : Set V.{u}} (hM : M.Infinite) :
    ∃ g : V.{u} → V.{u}, StrictMono g ∧ ∀ k, g k ∈ M := by
  have := hM.to_subtype
  have h : typeLT V.{u} ≤ typeLT M := by
    rw [Ordinal.type_toType]
    calc (ω : Ordinal.{u}) = (ℵ₀ : Cardinal.{u}).ord := Cardinal.ord_aleph0.symm
      _ ≤ _ := Cardinal.ord_le.mpr (by rw [Ordinal.card_type]; exact Cardinal.aleph0_le_mk _)
  obtain ⟨e⟩ := Ordinal.type_le_iff'.mp h
  exact ⟨fun x => (e x).val, fun _ _ h => e.map_rel_iff.mpr h, fun x => (e x).property⟩

/-- Finite Dushnik–Miller inside one row: an uncountable set contains either an uncountable
subset with countable internal degrees or an `n`-clique. -/
private theorem row_clique (E : Edge.{u}) (hsym : ∀ i a j b, E i a j b → E j b i a)
    (hloop : ∀ i a, ¬E i a i a) (i : W.{u}) (n : ℕ) :
    ∀ D : Set W.{u}, ¬D.Countable →
      (∃ X : Set W.{u}, X ⊆ D ∧ ¬X.Countable ∧ ∀ a ∈ X, {b ∈ X | E i a i b}.Countable) ∨
      (∃ K : Finset W.{u}, (↑K : Set W.{u}) ⊆ D ∧ K.card = n ∧
        ∀ a ∈ K, ∀ b ∈ K, a ≠ b → E i a i b) := by
  classical
  induction n with
  | zero => intro D _; exact Or.inr ⟨∅, by simp, rfl, by simp⟩
  | succ n ih =>
    intro D hD
    by_cases hall : ∀ a ∈ D, {b ∈ D | E i a i b}.Countable
    · exact Or.inl ⟨D, subset_rfl, hD, hall⟩
    · push Not at hall
      obtain ⟨a, haD, ha⟩ := hall
      rcases ih _ ha with ⟨X, hXD, hX, hXs⟩ | ⟨K, hKD, hK, hKc⟩
      · exact Or.inl ⟨X, hXD.trans (fun b hb => hb.1), hX, hXs⟩
      · have haK : a ∉ K := fun h => hloop i a (hKD h).2
        refine Or.inr ⟨insert a K, ?_, ?_, ?_⟩
        · rw [Finset.coe_insert]
          exact Set.insert_subset haD (hKD.trans fun b hb => hb.1)
        · rw [Finset.card_insert_of_notMem haK, hK]
        · intro x hx y hy hxy
          rcases Finset.mem_insert.mp hx with hx' | hx' <;>
            rcases Finset.mem_insert.mp hy with hy' | hy'
          · exact absurd (hx'.trans hy'.symm) hxy
          · rw [hx']; exact (hKD hy').2
          · rw [hy']; exact hsym _ _ _ _ (hKD hx').2
          · exact hKc x hx' y hy' hxy

/-- Erdős–Hajnal reduction for `ω` rows with countable backward degrees. -/
private theorem stock_sparse (E : Edge.{u}) (hsym : ∀ i a j b, E i a j b → E j b i a)
    (hloop : ∀ i a, ¬E i a i a)
    (f : V.{u} → W.{u}) (hf : StrictMono f) (Y : V.{u} → Set W.{u}) (hY : ∀ k, ¬(Y k).Countable)
    (hin : ∀ k, ∀ a ∈ Y k, {b ∈ Y k | E (f k) a (f k) b}.Countable)
    (hback : ∀ k l, k < l → ∀ b ∈ Y l, {a ∈ Y k | E (f k) a (f l) b}.Countable)
    (hfin : ∀ k, ∀ a ∈ Y k, {l | ¬{b ∈ Y l | E (f k) a (f l) b}.Countable}.Finite) :
    Pattern E := by
  classical
  let F (k : V.{u}) (a : W.{u}) : Finset V.{u} :=
    if h : a ∈ Y k then (hfin k a h).toFinset else ∅
  have memF (k : V.{u}) (a : W.{u}) (h : a ∈ Y k) (l : V.{u}) :
      l ∈ F k a ↔ ¬{b ∈ Y l | E (f k) a (f l) b}.Countable := by
    simp only [F, h, ↓reduceDIte]
    exact (hfin k a h).mem_toFinset
  have th (k : V.{u}) := thin (Y k) (hY k) (F k)
  choose Y' r hY'Y hY' hr using th
  obtain ⟨g, hg, hfree⟩ := free_rows_V r
  let T (k l : V.{u}) : Set W.{u} := if k < l then {a ∈ Y' (g k) | g l ∈ F (g k) a} else ∅
  have ht (k l : V.{u}) : (T k l).Countable := by
    by_cases h : k < l
    · simpa [T, h] using hr (g k) (g l) (hfree k l h)
    · simp [T, h]
  let Z (k : V.{u}) := Y' (g k) \ ⋃ l, T k l
  have hZ (k : V.{u}) : Z k ⊆ Y (g k) := fun b hb => hY'Y _ hb.1
  obtain ⟨c, hc, -, hnone⟩ := sparse_in E hsym hloop (f ∘ g) Z
    (fun k => big_diff (hY' _) (countable_iUnion (ht k))) (by
      intro k a ha l
      have hcnt : {b ∈ Y (g l) | E (f (g k)) a (f (g l)) b}.Countable := by
        rcases lt_trichotomy k l with h | rfl | h
        · by_contra H
          exact ha.2 (mem_iUnion.mpr ⟨l, by
            simpa [T, h] using And.intro ha.1 ((memF _ _ (hZ k ha) _).mpr H)⟩)
        · exact hin _ _ (hZ _ ha)
        · apply (hback (g l) (g k) (hg h) a (hZ k ha)).mono
          intro b hb
          exact And.intro hb.1 (hsym _ _ _ _ hb.2)
      apply hcnt.mono
      intro b hb
      exact And.intro (hZ _ hb.1) hb.2)
  exact ⟨f ∘ g, c, hf.comp hg, hc, hnone⟩

/-- Finding cliques along `ω` rows with countable backward degrees, when there is no
independent rectangle. -/
private theorem stock_clique (E : Edge.{u}) (hsym : ∀ i a j b, E i a j b → E j b i a)
    (hloop : ∀ i a, ¬E i a i a) (hpat : ¬Pattern E) (n : ℕ) :
    ∀ (f : V.{u} → W.{u}) (Y : V.{u} → Set W.{u}), StrictMono f → (∀ k, ¬(Y k).Countable) →
      (∀ k, ∀ a ∈ Y k, {b ∈ Y k | E (f k) a (f k) b}.Countable) →
      (∀ k l, k < l → ∀ b ∈ Y l, {a ∈ Y k | E (f k) a (f l) b}.Countable) →
      ∃ K : Finset (W.{u} × W.{u}), K.card = n ∧ (∀ p ∈ K, ∃ k, p.1 = f k ∧ p.2 ∈ Y k) ∧
        ∀ p ∈ K, ∀ q ∈ K, p ≠ q → E p.1 p.2 q.1 q.2 := by
  classical
  induction n with
  | zero => intro f Y _ _ _ _; exact ⟨∅, rfl, by simp, by simp⟩
  | succ n ih =>
    intro f Y hf hY hin hback
    by_cases hfin : ∀ k, ∀ a ∈ Y k, {l | ¬{b ∈ Y l | E (f k) a (f l) b}.Countable}.Finite
    · exact absurd (stock_sparse E hsym hloop f hf Y hY hin hback hfin) hpat
    · push Not at hfin
      obtain ⟨k, a, ha, hM⟩ := hfin
      obtain ⟨g, hg, hgM⟩ := emb_inf_V hM
      let Y' (m : V.{u}) : Set W.{u} := {b ∈ Y (g m) | E (f k) a (f (g m)) b}
      obtain ⟨K, hK, hKmem, hKc⟩ := ih (f ∘ g) Y' (hf.comp hg) (fun m => hgM m)
        (fun m b hb => (hin (g m) b hb.1).mono fun x hx => And.intro hx.1.1 hx.2)
        (fun m m' hmm' b hb =>
          (hback (g m) (g m') (hg hmm') b hb.1).mono fun x hx => And.intro hx.1.1 hx.2)
      have adj (q : W.{u} × W.{u}) (hq : q ∈ K) : E (f k) a q.1 q.2 := by
        obtain ⟨m, h1, h2⟩ := hKmem q hq
        rw [h1]
        exact h2.2
      have hnot : (f k, a) ∉ K := fun h => hloop (f k) a (adj _ h)
      refine ⟨insert (f k, a) K, ?_, ?_, ?_⟩
      · rw [Finset.card_insert_of_notMem hnot, hK]
      · intro p hp
        rcases Finset.mem_insert.mp hp with hp' | hp'
        · exact ⟨k, by rw [hp'], by rw [hp']; exact ha⟩
        · obtain ⟨m, h1, h2⟩ := hKmem p hp'
          exact ⟨g m, h1, h2.1⟩
      · intro p hp q hq hpq
        rcases Finset.mem_insert.mp hp with hp' | hp' <;>
          rcases Finset.mem_insert.mp hq with hq' | hq'
        · exact absurd (hp'.trans hq'.symm) hpq
        · rw [hp']; exact adj q hq'
        · rw [hq']; exact hsym _ _ _ _ (adj p hp')
        · exact hKc p hp' q hq' hpq

/-- Reduction: without independent rectangles and `n`-cliques, one can pass to uncountable
subsets of every row on which only "descending" edges matter. -/
private theorem reduction (E : Edge.{u}) (hsym : ∀ i a j b, E i a j b → E j b i a)
    (hloop : ∀ i a, ¬E i a i a) (n : ℕ) (hpat : ¬Pattern E) (hK : ¬HasClique E n) :
    ∃ e : W.{u} → W.{u} → W.{u}, (∀ i, StrictMono (e i)) ∧
      ¬Pattern (fun i a j b => E i (e i a) j (e j b) ∧
        ((i < j ∧ e j b < e i a) ∨ (j < i ∧ e i a < e j b))) := by
  classical
  have hrow (i : W.{u}) :
      ∃ X : Set W.{u}, ¬X.Countable ∧ ∀ a ∈ X, {b ∈ X | E i a i b}.Countable := by
    rcases row_clique E hsym hloop i n univ w_big with ⟨X, -, hX, hXs⟩ | ⟨K, -, hKc, hK'⟩
    · exact ⟨X, hX, hXs⟩
    · exfalso
      apply hK
      refine ⟨K.image (fun a => (i, a)), ?_, ?_⟩
      · rw [Finset.card_image_of_injective _ (fun a b h => (Prod.mk.inj h).2)]
        exact hKc
      · intro p hp q hq hpq
        obtain ⟨a, ha, rfl⟩ := Finset.mem_image.mp hp
        obtain ⟨b, hb, rfl⟩ := Finset.mem_image.mp hq
        exact hK' a ha b hb (fun h => hpq (h ▸ rfl))
  choose X hX hXs using hrow
  have hemb (i : W.{u}) := emb_big (hX i)
  choose e he hmem using hemb
  refine ⟨e, he, ?_⟩
  rintro ⟨f, c, hf, hc, hnone⟩
  let Y (k : V.{u}) : Set W.{u} := range (fun a => e (f k) (c k a))
  have hY (k : V.{u}) : ¬(Y k).Countable := by
    have hinj : Function.Injective (fun a => e (f k) (c k a)) :=
      ((he (f k)).comp (hc k)).injective
    intro h
    apply w_big
    refine (h.preimage_of_injOn hinj.injOn).mono ?_
    intro x _
    exact mem_range_self x
  have hYX (k : V.{u}) : Y k ⊆ X (f k) := by
    rintro _ ⟨a, rfl⟩
    exact hmem _ _
  obtain ⟨K, hKc, -, hK'⟩ := stock_clique E hsym hloop hpat n f Y hf hY
    (fun k a ha => (hXs (f k) a (hYX k ha)).mono fun b hb => And.intro (hYX k hb.1) hb.2)
    (by
      rintro k l hkl _ ⟨b₀, rfl⟩
      apply (w_iic (e (f l) (c l b₀))).mono
      rintro _ ⟨⟨a₀, rfl⟩, hE⟩
      show e (f k) (c k a₀) ≤ e (f l) (c l b₀)
      by_contra hlt
      exact hnone k a₀ l b₀ ⟨hE, Or.inl ⟨hf hkl, lt_of_not_ge hlt⟩⟩)
  exact hK ⟨K, hKc, hK'⟩

/-! ## Part 5: graphs with independent rows and countable forward degrees -/

/-! ### 5.1: thick rows and the σ-ideal of small sets -/

/-- The rows in which `X` has uncountably many points. -/
private def Thick (X : Set (W.{u} × W.{u})) : Set W.{u} := {i | ¬{a | (i, a) ∈ X}.Countable}

private theorem thick_iUnion {ι : Type*} [Countable ι] (Z : ι → Set (W.{u} × W.{u})) :
    Thick (⋃ k, Z k) ⊆ ⋃ k, Thick (Z k) := by
  intro i hi
  by_contra h
  simp only [mem_iUnion, not_exists] at h
  apply hi
  refine (countable_iUnion fun k => (by by_contra hc; exact h k hc)).mono ?_
  intro a ha
  simpa using ha

private theorem nonempty_of_unc {α : Type*} {X : Set α} (hX : ¬X.Countable) : X.Nonempty :=
  Set.nonempty_iff_ne_empty.mpr fun h => hX (h ▸ countable_empty)

/-- The points of `X` above row `r` that see only countably many points of `U` in row `r`. -/
private def nxt (E : Edge.{u}) (X : Set (W.{u} × W.{u})) (r : W.{u}) (U : Set W.{u}) :
    Set (W.{u} × W.{u}) := {y ∈ X | r < y.1 ∧ {a ∈ U | E r a y.1 y.2}.Countable}

/-! ### 5.2: a full set in which every uncountable piece of a row is seen by almost all rows -/

private theorem lemmaAB (E : Edge.{u}) (hsym : ∀ i a j b, E i a j b → E j b i a)
    (hrow : ∀ i a b, ¬E i a i b) (hfwd : ∀ i a j, i < j → {b | E i a j b}.Countable)
    (hpat : ¬Pattern E) :
    ∃ X : Set (W.{u} × W.{u}), ¬(Thick X).Countable ∧
      ∀ (r : W.{u}) (U : Set W.{u}), ¬U.Countable → (∀ a ∈ U, (r, a) ∈ X) →
        (Thick (nxt E X r U)).Countable := by
  classical
  by_contra hcon
  have H : ∀ X : Set (W.{u} × W.{u}), ¬(Thick X).Countable → ∃ (r : W.{u}) (U : Set W.{u}),
      ¬U.Countable ∧ (∀ a ∈ U, (r, a) ∈ X) ∧ ¬(Thick (nxt E X r U)).Countable := by
    intro X hX
    by_contra h
    exact hcon ⟨X, hX, fun r U hU hUX => by
      by_contra h'
      exact h ⟨r, U, hU, hUX, h'⟩⟩
  have H' : ∀ X : Set (W.{u} × W.{u}), ∃ (r : W.{u}) (U : Set W.{u}), ¬(Thick X).Countable →
      ¬U.Countable ∧ (∀ a ∈ U, (r, a) ∈ X) ∧ ¬(Thick (nxt E X r U)).Countable := by
    intro X
    by_cases hX : ¬(Thick X).Countable
    · obtain ⟨r, U, h⟩ := H X hX
      exact ⟨r, U, fun _ => h⟩
    · obtain ⟨i, -⟩ := nonempty_of_unc w_big.{u}
      exact ⟨i, ∅, fun h => absurd h hX⟩
  choose r U hr using H'
  have hU (X : Set (W.{u} × W.{u})) (hX : ¬(Thick X).Countable) := (hr X hX).1
  have hUX (X : Set (W.{u} × W.{u})) (hX : ¬(Thick X).Countable) := (hr X hX).2.1
  have hnx (X : Set (W.{u} × W.{u})) (hX : ¬(Thick X).Countable) := (hr X hX).2.2
  let step (X : Set (W.{u} × W.{u})) := nxt E X (r X) (U X)
  let Xs (n : ℕ) := step^[n] univ
  have hXs (n : ℕ) : Xs (n + 1) = step (Xs n) := Function.iterate_succ_apply' _ _ _
  have full (n : ℕ) : ¬(Thick (Xs n)).Countable := by
    induction n with
    | zero =>
      intro h
      apply w_big
      refine h.mono ?_
      intro i _
      show ¬{a | (i, a) ∈ (univ : Set (W.{u} × W.{u}))}.Countable
      simpa using w_big
    | succ n ih => rw [hXs]; exact hnx _ ih
  have anti : Antitone Xs := antitone_nat_of_succ_le fun n => by
    rw [hXs]; exact fun y hy => hy.1
  let ρ (n : ℕ) := r (Xs n)
  let Us (n : ℕ) := U (Xs n)
  have hUs (n : ℕ) : ¬(Us n).Countable := hU _ (full n)
  have mem (n : ℕ) : ∀ a ∈ Us n, (ρ n, a) ∈ Xs n := hUX _ (full n)
  have hρ : StrictMono ρ := strictMono_nat_of_lt_succ fun n => by
    obtain ⟨a, ha⟩ := nonempty_of_unc (hUs (n + 1))
    have h1 := mem (n + 1) a ha
    rw [hXs] at h1
    exact h1.2.1
  have back (m n : ℕ) (hmn : m < n) (a : W.{u}) (ha : a ∈ Us n) :
      {b ∈ Us m | E (ρ m) b (ρ n) a}.Countable := by
    have h1 : (ρ n, a) ∈ Xs (m + 1) := anti (Nat.succ_le_of_lt hmn) (mem n a ha)
    rw [hXs] at h1
    exact h1.2.2
  obtain ⟨f, hf, hfr⟩ := emb_inf (Set.infinite_range_of_injective hρ.injective)
  choose ν hν using hfr
  obtain ⟨c, hc, -, hnone⟩ := sparse_in E hsym (fun i a => hrow i a a) f (fun k => Us (ν k))
    (fun k => hUs _) (by
      intro i a ha j
      rcases lt_trichotomy (ν i) (ν j) with h | h | h
      · have hlt : f i < f j := by rw [← hν i, ← hν j]; exact hρ h
        exact (hfwd (f i) a (f j) hlt).mono fun b hb => hb.2
      · have heq : f j = f i := by rw [← hν i, ← hν j, h]
        rw [heq]
        exact countable_empty.mono fun b hb => (hrow _ _ _ hb.2).elim
      · have h1 := back (ν j) (ν i) h a ha
        rw [hν i, hν j] at h1
        refine h1.mono ?_
        intro b hb
        exact And.intro hb.1 (hsym _ _ _ _ hb.2))
  exact hpat ⟨f, c, hf, hc, hnone⟩

/-! ### 5.3: finitely many common neighbours of uncountable pieces of `ω` rows -/

private theorem tops (E : Edge.{u}) (hsym : ∀ i a j b, E i a j b → E j b i a)
    (X : Set (W.{u} × W.{u})) (hX : ¬(Thick X).Countable)
    (hAB : ∀ (r : W.{u}) (U : Set W.{u}), ¬U.Countable → (∀ a ∈ U, (r, a) ∈ X) →
      (Thick (nxt E X r U)).Countable)
    (f : V.{u} → W.{u}) (hfX : ∀ k, f k ∈ Thick X) (s : ℕ) :
    ∃ (S : Finset (W.{u} × W.{u})) (U : V.{u} → Set W.{u}), S.card = s ∧
      (∀ k, ¬(U k).Countable) ∧ (∀ k, ∀ a ∈ U k, (f k, a) ∈ X) ∧
      ∀ p ∈ S, ∀ k, ∀ a ∈ U k, E p.1 p.2 (f k) a := by
  classical
  induction s with
  | zero =>
    exact ⟨∅, fun k => {a | (f k, a) ∈ X}, rfl, fun k => hfX k, fun k a ha => ha,
      fun p hp => absurd hp (Finset.notMem_empty p)⟩
  | succ s ih =>
    obtain ⟨S, U, hS, hU, hUX, hSU⟩ := ih
    let Bad := ⋃ k, nxt E X (f k) (U k)
    have hBad : (Thick Bad).Countable :=
      (countable_iUnion fun k => hAB (f k) (U k) (hU k) (hUX k)).mono (thick_iUnion _)
    have hlow : (⋃ k, Iic (f k)).Countable := countable_iUnion fun k => w_iic _
    obtain ⟨j, hjX, hjn⟩ := Set.not_subset.mp
      (fun h : Thick X ⊆ Thick Bad ∪ ⋃ k, Iic (f k) => hX ((hBad.union hlow).mono h))
    have hjB : {a | (j, a) ∈ Bad}.Countable := by
      by_contra h; exact hjn (Or.inl h)
    have hjS : {a | (j, a) ∈ (S : Set (W.{u} × W.{u}))}.Countable :=
      (S.image Prod.snd).finite_toSet.countable.mono fun a ha =>
        Finset.mem_coe.mpr (Finset.mem_image.mpr ⟨(j, a), ha, rfl⟩)
    obtain ⟨b, hb⟩ := nonempty_of_unc (big_diff hjX (hjB.union hjS))
    have hbX : (j, b) ∈ X := hb.1
    have hbB : (j, b) ∉ Bad := fun h => hb.2 (Or.inl h)
    have hbS : (j, b) ∉ S := fun h => hb.2 (Or.inr h)
    have hfj (k : V.{u}) : f k < j :=
      not_le.mp fun h => hjn (Or.inr (mem_iUnion.mpr ⟨k, h⟩))
    refine ⟨insert (j, b) S, fun k => {a ∈ U k | E (f k) a j b}, ?_, ?_, ?_, ?_⟩
    · rw [Finset.card_insert_of_notMem hbS, hS]
    · intro k h
      exact hbB (mem_iUnion.mpr ⟨k, hbX, hfj k, h⟩)
    · intro k a ha
      exact hUX k a ha.1
    · intro p hp k a ha
      rcases Finset.mem_insert.mp hp with rfl | hp'
      · exact hsym _ _ _ _ ha.2
      · exact hSU p hp' k a ha.1

/-! ### 5.4: the core -/

private theorem core (E : Edge.{u}) (hsym : ∀ i a j b, E i a j b → E j b i a)
    (hrow : ∀ i a b, ¬E i a i b)
    (hfwd : ∀ i a j, i < j → {b | E i a j b}.Countable)
    (hpat : ¬Pattern E) (N : ℕ) : HasTri E N := by
  classical
  obtain ⟨X, hX, hAB⟩ := lemmaAB E hsym hrow hfwd hpat
  obtain ⟨f, hf, hfX⟩ := emb_inf (X := Thick X) (fun h => hX h.countable)
  obtain ⟨S, U, hS, hU, hUX, hSU⟩ := tops E hsym X hX hAB f hfX N
  let E'' : Edge.{u} := fun i a j b =>
    E i a j b ∧ (∀ y ∈ S, E y.1 y.2 i a) ∧ (∀ y ∈ S, E y.1 y.2 j b)
  have hsym'' : ∀ i a j b, E'' i a j b → E'' j b i a :=
    fun i a j b h => ⟨hsym _ _ _ _ h.1, h.2.2, h.2.1⟩
  have hloop'' : ∀ i a, ¬E'' i a i a := fun i a h => hrow i a a h.1
  by_cases hs : ∀ (k : V.{u}) (T : Finset (W.{u} × W.{u})), T.card = N →
      {b ∈ U k | ∀ p ∈ T, E'' p.1 p.2 (f k) b}.Countable
  · obtain ⟨c, hc, hmem, hno⟩ := heavy_or_pat E'' hsym'' hloop'' f U hU N hs
    exact absurd ⟨f, c, hf, hc, fun i a j b he => hno i a j b
      ⟨he, fun y hy => hSU y hy i _ (hmem i a), fun y hy => hSU y hy j _ (hmem j b)⟩⟩ hpat
  · push Not at hs
    obtain ⟨k, T, hT, hC⟩ := hs
    obtain ⟨b₀, hb₀⟩ := nonempty_of_unc hC
    obtain ⟨B, hBC, hB⟩ := Set.Infinite.exists_subset_card_eq (fun h => hC h.countable) N
    let eS := (S.equivFinOfCardEq hS).symm
    let eT := (T.equivFinOfCardEq hT).symm
    let eB := (B.equivFinOfCardEq hB).symm
    have gST (p q : W.{u} × W.{u}) (hp : p ∈ S) (hq : q ∈ T) : E p.1 p.2 q.1 q.2 :=
      (hb₀.2 q hq).2.1 p hp
    have gSB (p : W.{u} × W.{u}) (a : W.{u}) (hp : p ∈ S) (ha : a ∈ B) : E p.1 p.2 (f k) a :=
      hSU p hp k a (hBC ha).1
    have gTB (q : W.{u} × W.{u}) (a : W.{u}) (hq : q ∈ T) (ha : a ∈ B) : E q.1 q.2 (f k) a :=
      ((hBC ha).2 q hq).1
    let σ : Fin 3 → Fin N → W.{u} × W.{u} :=
      ![fun x => (eS x).val, fun x => (eT x).val, fun x => (f k, (eB x).val)]
    refine ⟨σ, ?_, ?_⟩
    · intro k'
      fin_cases k'
      · exact fun x y h => eS.injective (Subtype.ext h)
      · exact fun x y h => eT.injective (Subtype.ext h)
      · exact fun x y h => eB.injective (Subtype.ext (congrArg Prod.snd h))
    · intro k' l' hkl x y
      fin_cases k' <;> fin_cases l'
      · exact absurd rfl hkl
      · exact gST _ _ (eS x).property (eT y).property
      · exact gSB _ _ (eS x).property (eB y).property
      · exact hsym _ _ _ _ (gST _ _ (eS y).property (eT x).property)
      · exact absurd rfl hkl
      · exact gTB _ _ (eT x).property (eB y).property
      · exact hsym _ _ _ _ (gSB _ _ (eS y).property (eB x).property)
      · exact hsym _ _ _ _ (gTB _ _ (eT y).property (eB x).property)
      · exact absurd rfl hkl

/-! ### 5.5: a clique of size `3N` contains `K_{N,N,N}` -/

private theorem clique_tri (E : Edge.{u}) (N : ℕ) (h : HasClique E (3 * N)) : HasTri E N := by
  classical
  obtain ⟨K, hK, hKE⟩ := h
  have hc : Fintype.card (Fin 3 × Fin N) = Fintype.card K := by simp [hK]
  let eq := Fintype.equivOfCardEq hc
  refine ⟨fun k x => (eq (k, x)).val, fun k x y hxy => ?_, fun k l hkl x y => ?_⟩
  · exact congrArg Prod.snd (eq.injective (Subtype.ext hxy))
  · refine hKE _ (eq (k, x)).property _ (eq (l, y)).property fun h' => ?_
    exact hkl (congrArg Prod.fst (eq.injective (Subtype.ext h')))

/-! ## Part 6: the partition relation -/

/-- The main combinatorial statement: an independent rectangle or a copy of `K_{N,N,N}`. -/
private theorem tri_or_pattern (E : Edge.{u}) (hsym : ∀ i a j b, E i a j b → E j b i a)
    (hloop : ∀ i a, ¬E i a i a) (N : ℕ) : Pattern E ∨ HasTri E N := by
  classical
  by_cases hp : Pattern E
  · exact Or.inl hp
  right
  by_cases hc : HasClique E (3 * N)
  · exact clique_tri E N hc
  obtain ⟨e, he, hnp⟩ := reduction E hsym hloop (3 * N) hp hc
  let E' : Edge.{u} := fun i a j b => E i (e i a) j (e j b) ∧
    ((i < j ∧ e j b < e i a) ∨ (j < i ∧ e i a < e j b))
  have hsym' : ∀ i a j b, E' i a j b → E' j b i a :=
    fun i a j b h => ⟨hsym _ _ _ _ h.1, h.2.symm⟩
  have hrow' : ∀ i a b, ¬E' i a i b :=
    fun i a b h => h.2.elim (fun h => lt_irrefl _ h.1) (fun h => lt_irrefl _ h.1)
  have hfwd' : ∀ i a j, i < j → {b | E' i a j b}.Countable := by
    intro i a j hij
    refine (w_iic (e i a)).mono fun b hb => ?_
    rcases hb.2 with h | h
    · exact ((he j).le_apply).trans h.2.le
    · exact absurd (hij.trans h.1) (lt_irrefl _)
  obtain ⟨σ', hinj, hadj⟩ := core E' hsym' hrow' hfwd' hnp N
  refine ⟨fun k x => ((σ' k x).1, e (σ' k x).1 (σ' k x).2), fun k x y hxy => ?_,
    fun k l hkl x y => (hadj k l hkl x y).1⟩
  obtain ⟨h1, h2⟩ := Prod.mk.inj hxy
  rw [h1] at h2
  exact hinj k (Prod.ext h1 ((he _).injective h2))

/-- **Erdős Problem 597, finite case, for 3-colourable graphs.** If `G` is a finite graph of
chromatic number at most three, then `ω₁² → (ω₁·ω, G)²`: every red/blue colouring of the pairs of
`ω₁²` has a red set of order type `ω₁·ω` or a blue copy of `G`. The statement is the formal
statement `Erdos597.erdos_597.variants.finite` of Formal Conjectures with the hypothesis
`G.CliqueFree 4` replaced by the stronger hypothesis `G.Colorable 3`. -/
theorem erdos_597_finite_of_colorable_three :
    ∀ (W : Type) [Fintype W] (G : SimpleGraph W), G.Colorable 3 →
      OrdinalGraphRamsey ((ω_ 1) ^ (2 : ℕ)) ((ω_ 1) * ω) G := by
  classical
  intro W' _ G hG red blue hcomp
  let A := ((ω_ 1) ^ (2 : ℕ) : Ordinal.{0}).ToType
  have htype : typeLT (W.{0} ×ₗ W.{0}) = typeLT A := by
    change type (Prod.Lex (α := W.{0}) (β := W.{0}) (· < ·) (· < ·)) = _
    rw [type_prod_lex, type_toType, type_toType]
    simp [pow_two]
  obtain ⟨e0⟩ := Ordinal.type_eq.mp htype
  let e : W.{0} ×ₗ W.{0} ≃o A := OrderIso.ofRelIsoLT e0
  let loc (i a : W.{0}) : A := e (toLex (i, a))
  let E : Edge.{0} := fun i a j b => blue.Adj (loc i a) (loc j b)
  have hloc : ∀ p q : W.{0} × W.{0}, loc p.1 p.2 = loc q.1 q.2 → p = q := by
    intro p q h
    exact toLex.injective (e.injective h)
  rcases tri_or_pattern E (fun _ _ _ _ h => h.symm) (fun _ _ he => he.ne rfl)
    (Fintype.card W') with hpat | ⟨σ, hσ, hadj⟩
  · exact Or.inl (red_of_pattern e red blue hcomp hpat)
  right
  obtain ⟨C⟩ := hG
  let ε := Fintype.equivFin W'
  refine ⟨fun a => loc (σ (C a) (ε a)).1 (σ (C a) (ε a)).2, ?_, ?_⟩
  · intro a b hab
    by_cases hC : C a = C b
    · have h1 : σ (C a) (ε a) = σ (C b) (ε b) := hloc _ _ hab
      rw [← hC] at h1
      exact ε.injective (hσ _ h1)
    · exact absurd hab (hadj _ _ hC _ _).ne
  · intro a b hab
    exact hadj _ _ (C.valid hab) _ _

/-! ## Part 7: two corollaries -/

/-- **Apex-bipartite graphs.** If `G` is a finite graph with a vertex `v` such that `G - v` is
bipartite (`c` is a proper 2-colouring of `G - v`), then `ω₁² → (ω₁·ω, G)²`. -/
theorem erdos_597_finite_of_apex_bipartite :
    ∀ (W : Type) [Fintype W] (G : SimpleGraph W) (v : W) (c : W → Bool),
      (∀ a b, G.Adj a b → a ≠ v → b ≠ v → c a ≠ c b) →
      OrdinalGraphRamsey ((ω_ 1) ^ (2 : ℕ)) ((ω_ 1) * ω) G := by
  classical
  intro W' _ G v c hc
  apply erdos_597_finite_of_colorable_three W' G
  let col : W' → Fin 3 := fun a => if a = v then 2 else if c a = true then 1 else 0
  refine ⟨SimpleGraph.Coloring.mk col ?_⟩
  intro a b hab
  show col a ≠ col b
  by_cases ha : a = v <;> by_cases hb : b = v
  · exact absurd (ha.trans hb.symm) hab.ne
  · simp only [col, ha, hb, ↓reduceIte]
    split_ifs <;> decide
  · simp only [col, ha, hb, ↓reduceIte]
    split_ifs <;> decide
  · have hne := hc a b hab ha hb
    simp only [col, ha, hb, ↓reduceIte]
    cases hA : c a <;> cases hB : c b <;> simp_all

/-! ### All `K₄`-free graphs on at most five vertices

A purely finite statement: a `K₄`-free graph on at most five vertices has a vertex whose deletion
leaves a bipartite graph. Together with `erdos_597_finite_of_apex_bipartite` this settles the
finite case of Erdős Problem 597 for all `K₄`-free graphs on at most five vertices. -/

/-- Six pairwise distinct elements do not fit in a type with at most five elements. -/
private lemma false_of_six {W : Type} [Fintype W] (hcard : Fintype.card W ≤ 5) (a b c d e f : W)
    (hab : a ≠ b) (hac : a ≠ c) (had : a ≠ d) (hae : a ≠ e) (haf : a ≠ f)
    (hbc : b ≠ c) (hbd : b ≠ d) (hbe : b ≠ e) (hbf : b ≠ f)
    (hcd : c ≠ d) (hce : c ≠ e) (hcf : c ≠ f)
    (hde : d ≠ e) (hdf : d ≠ f) (hef : e ≠ f) : False := by
  classical
  have h6 : ({a, b, c, d, e, f} : Finset W).card = 6 := by
    simp [Finset.card_insert_of_notMem, *]
  have := Finset.card_le_univ ({a, b, c, d, e, f} : Finset W)
  omega

/-- Four pairwise adjacent vertices form a `K₄`. -/
private lemma false_of_four {W : Type} {G : SimpleGraph W} (hG : G.CliqueFree 4) (a b c d : W)
    (hab : G.Adj a b) (hac : G.Adj a c) (had : G.Adj a d) (hbc : G.Adj b c) (hbd : G.Adj b d)
    (hcd : G.Adj c d) : False := by
  classical
  have h3 : G.IsNClique 3 {a, b, c} := SimpleGraph.is3Clique_triple_iff.2 ⟨hab, hac, hbc⟩
  have h4 : G.IsNClique 4 (insert d {a, b, c}) := by
    refine h3.insert ?_
    intro w hw
    simp only [Finset.mem_insert, Finset.mem_singleton] at hw
    rcases hw with rfl | rfl | rfl
    · exact had.symm
    · exact hbd.symm
    · exact hcd.symm
  exact hG _ h4

/-- Turn a "no monochromatic edge" statement about a predicate into the colouring form. -/
private lemma colouring_of_pred {W : Type} (G : SimpleGraph W) (v : W) (P : W → Prop) [DecidablePred P]
    (h : ∀ a b, G.Adj a b → a ≠ v → b ≠ v → (P a ↔ P b) → False) :
    ∃ (v : W) (c : W → Bool), ∀ a b, G.Adj a b → a ≠ v → b ≠ v → c a ≠ c b :=
  ⟨v, fun t => decide (P t), fun a b hab ha hb heq => h a b hab ha hb (by simpa using heq)⟩

/-- Case of an independent set of size three. -/
private lemma case_indep {W : Type} [Fintype W] (G : SimpleGraph W) (hcard : Fintype.card W ≤ 5)
    (x y z : W) (hxy : x ≠ y) (hxz : x ≠ z) (hyz : y ≠ z)
    (nxy : ¬ G.Adj x y) (nxz : ¬ G.Adj x z) (nyz : ¬ G.Adj y z) :
    ∃ (v : W) (c : W → Bool), ∀ a b, G.Adj a b → a ≠ v → b ≠ v → c a ≠ c b := by
  classical
  -- both endpoints in `{x, y, z}` is impossible
  have hin : ∀ a b, G.Adj a b → (a = x ∨ a = y ∨ a = z) → (b = x ∨ b = y ∨ b = z) → False := by
    intro a b hab ha hb
    have hne := hab.ne
    rcases ha with rfl | rfl | rfl <;> rcases hb with rfl | rfl | rfl <;>
      first
        | exact hne rfl
        | exact nxy hab | exact nxy hab.symm
        | exact nxz hab | exact nxz hab.symm
        | exact nyz hab | exact nyz hab.symm
  by_cases hu : ∃ u, u ≠ x ∧ u ≠ y ∧ u ≠ z
  · obtain ⟨u, hux, huy, huz⟩ := hu
    refine colouring_of_pred G u (fun t => t = x ∨ t = y ∨ t = z) ?_
    intro a b hab ha hb hiff
    by_cases hA : a = x ∨ a = y ∨ a = z
    · exact hin a b hab hA (hiff.1 hA)
    · have hB : ¬ (b = x ∨ b = y ∨ b = z) := fun h => hA (hiff.2 h)
      push Not at hA hB
      exact false_of_six hcard a b u x y z hab.ne ha hA.1 hA.2.1 hA.2.2 hb hB.1 hB.2.1 hB.2.2
        hux huy huz hxy hxz hyz
  · push Not at hu
    refine colouring_of_pred G x (fun t => t = x ∨ t = y ∨ t = z) ?_
    intro a b hab ha hb _
    have hA : a = x ∨ a = y ∨ a = z := by
      by_cases h1 : a = y
      · exact Or.inr (Or.inl h1)
      · exact Or.inr (Or.inr (hu a ha h1))
    have hB : b = x ∨ b = y ∨ b = z := by
      by_cases h1 : b = y
      · exact Or.inr (Or.inl h1)
      · exact Or.inr (Or.inr (hu b hb h1))
    exact hin a b hab hA hB

/-- Case of two disjoint non-edges `{p, q}` and `{r, s}`. -/
private lemma case_two_nonedges {W : Type} [Fintype W] (G : SimpleGraph W) (hcard : Fintype.card W ≤ 5)
    (p q r s : W) (hpq : p ≠ q) (hpr : p ≠ r) (hps : p ≠ s) (hqr : q ≠ r) (hqs : q ≠ s)
    (hrs : r ≠ s) (npq : ¬ G.Adj p q) (nrs : ¬ G.Adj r s) :
    ∃ (v : W) (c : W → Bool), ∀ a b, G.Adj a b → a ≠ v → b ≠ v → c a ≠ c b := by
  classical
  -- choose `v` outside `{p, q, r, s}` if possible
  obtain ⟨v, hv⟩ : ∃ v : W, ∀ t, t ≠ v → t = p ∨ t = q ∨ t = r ∨ t = s := by
    by_cases hu : ∃ u, u ≠ p ∧ u ≠ q ∧ u ≠ r ∧ u ≠ s
    · obtain ⟨u, hup, huq, hur, hus⟩ := hu
      refine ⟨u, fun t htu => ?_⟩
      by_contra ht
      push Not at ht
      exact false_of_six hcard t u p q r s htu ht.1 ht.2.1 ht.2.2.1 ht.2.2.2 hup huq hur hus
        hpq hpr hps hqr hqs hrs
    · push Not at hu
      refine ⟨p, fun t htp => ?_⟩
      by_cases h1 : t = q
      · exact Or.inr (Or.inl h1)
      by_cases h2 : t = r
      · exact Or.inr (Or.inr (Or.inl h2))
      exact Or.inr (Or.inr (Or.inr (hu t htp h1 h2)))
  refine colouring_of_pred G v (fun t => t = p ∨ t = q) ?_
  intro a b hab ha hb hiff
  have hne := hab.ne
  by_cases hA : a = p ∨ a = q
  · have hB := hiff.1 hA
    rcases hA with rfl | rfl <;> rcases hB with rfl | rfl <;>
      first | exact hne rfl | exact npq hab | exact npq hab.symm
  · have hB : ¬ (b = p ∨ b = q) := fun h => hA (hiff.2 h)
    push Not at hA hB
    have hA' := hv a ha
    have hB' := hv b hb
    rcases hA' with h | h | h | h
    · exact hA.1 h
    · exact hA.2 h
    · rcases hB' with h' | h' | h' | h'
      · exact hB.1 h'
      · exact hB.2 h'
      · exact hne (h.trans h'.symm)
      · subst h; subst h'; exact nrs hab
    · rcases hB' with h' | h' | h' | h'
      · exact hB.1 h'
      · exact hB.2 h'
      · subst h; subst h'; exact nrs hab.symm
      · exact hne (h.trans h'.symm)

/-- Final case: every two distinct vertices different from `x` are adjacent. -/
private lemma case_star {W : Type} (G : SimpleGraph W) (hG : G.CliqueFree 4) (x : W)
    (hx : ∀ p q, p ≠ x → q ≠ x → p ≠ q → G.Adj p q) :
    ∃ (v : W) (c : W → Bool), ∀ a b, G.Adj a b → a ≠ v → b ≠ v → c a ≠ c b := by
  classical
  by_cases h3 : ∃ t₁ t₂ t₃, t₁ ≠ x ∧ t₂ ≠ x ∧ t₃ ≠ x ∧ t₁ ≠ t₂ ∧ t₁ ≠ t₃ ∧ t₂ ≠ t₃
  · obtain ⟨t₁, t₂, t₃, h1, h2, h3, h12, h13, h23⟩ := h3
    have a12 := hx _ _ h1 h2 h12
    have a13 := hx _ _ h1 h3 h13
    have a23 := hx _ _ h2 h3 h23
    -- every vertex is `x`, `t₁`, `t₂` or `t₃`
    have hall : ∀ w, w = x ∨ w = t₁ ∨ w = t₂ ∨ w = t₃ := by
      intro w
      by_contra hw
      push Not at hw
      exact false_of_four hG t₁ t₂ t₃ w a12 a13 (hx _ _ h1 hw.1 (Ne.symm hw.2.1)) a23
        (hx _ _ h2 hw.1 (Ne.symm hw.2.2.1)) (hx _ _ h3 hw.1 (Ne.symm hw.2.2.2))
    -- general finishing step: `x` is not adjacent to `s₁`; delete `s₂`, colour `s₃`
    have key : ∀ s₁ s₂ s₃ : W, s₁ ≠ x → s₃ ≠ x → s₁ ≠ s₃ → ¬ G.Adj x s₁ →
        (∀ w, w = x ∨ w = s₁ ∨ w = s₂ ∨ w = s₃) →
        ∃ (v : W) (c : W → Bool), ∀ a b, G.Adj a b → a ≠ v → b ≠ v → c a ≠ c b := by
      intro s₁ s₂ s₃ hs1 hs3 hs13 hn hw
      refine colouring_of_pred G s₂ (fun t => t = s₃) ?_
      intro a b hab ha hb hiff
      have hne := hab.ne
      by_cases hA : a = s₃
      · exact hne (hA.trans (hiff.1 hA).symm)
      · have hB : b ≠ s₃ := fun h => hA (hiff.2 h)
        rcases hw a with h | h | h | h
        · rcases hw b with h' | h' | h' | h'
          · exact hne (h.trans h'.symm)
          · subst h; subst h'; exact hn hab
          · exact hb h'
          · exact hB h'
        · rcases hw b with h' | h' | h' | h'
          · subst h; subst h'; exact hn hab.symm
          · exact hne (h.trans h'.symm)
          · exact hb h'
          · exact hB h'
        · exact ha h
        · exact hA h
    have hnot : ¬ G.Adj x t₁ ∨ ¬ G.Adj x t₂ ∨ ¬ G.Adj x t₃ := by
      by_contra hc
      push Not at hc
      exact false_of_four hG x t₁ t₂ t₃ hc.1 hc.2.1 hc.2.2 a12 a13 a23
    rcases hnot with hn | hn | hn
    · exact key t₁ t₂ t₃ h1 h3 h13 hn hall
    · exact key t₂ t₁ t₃ h2 h3 h23 hn (fun w => by rcases hall w with h | h | h | h <;> simp [h])
    · exact key t₃ t₁ t₂ h3 h2 (Ne.symm h23) hn
        (fun w => by rcases hall w with h | h | h | h <;> simp [h])
  · push Not at h3
    by_cases h1 : ∃ t, t ≠ x
    · obtain ⟨t, ht⟩ := h1
      refine colouring_of_pred G x (fun w => w = t) ?_
      intro a b hab ha hb hiff
      have hne := hab.ne
      by_cases hA : a = t
      · exact hne (hA.trans (hiff.1 hA).symm)
      · have hB : b ≠ t := fun h => hA (hiff.2 h)
        exact hB (h3 a b t ha hb ht hne hA)
    · push Not at h1
      exact colouring_of_pred G x (fun _ => True) (fun a _ _ ha _ _ => ha (h1 a))

/-- A `K₄`-free graph on at most five vertices has a vertex whose deletion leaves a bipartite
graph: there are a vertex `v` and a 2-colouring `c` that is proper on `G - v`. -/
theorem exists_apex_of_card_le_five {W : Type} [Fintype W] [Nonempty W] (G : SimpleGraph W)
    (hcard : Fintype.card W ≤ 5) (hG : G.CliqueFree 4) :
    ∃ (v : W) (c : W → Bool), ∀ a b, G.Adj a b → a ≠ v → b ≠ v → c a ≠ c b := by
  classical
  by_cases hA : ∃ x y z, x ≠ y ∧ x ≠ z ∧ y ≠ z ∧ ¬ G.Adj x y ∧ ¬ G.Adj x z ∧ ¬ G.Adj y z
  · obtain ⟨x, y, z, h1, h2, h3, h4, h5, h6⟩ := hA
    exact case_indep G hcard x y z h1 h2 h3 h4 h5 h6
  by_cases hB : ∃ p q r s, p ≠ q ∧ p ≠ r ∧ p ≠ s ∧ q ≠ r ∧ q ≠ s ∧ r ≠ s ∧
      ¬ G.Adj p q ∧ ¬ G.Adj r s
  · obtain ⟨p, q, r, s, h1, h2, h3, h4, h5, h6, h7, h8⟩ := hB
    exact case_two_nonedges G hcard p q r s h1 h2 h3 h4 h5 h6 h7 h8
  push Not at hA hB
  -- all non-edges share a common vertex `x`
  obtain ⟨x, hx⟩ : ∃ x : W, ∀ p q, p ≠ q → ¬ G.Adj p q → p = x ∨ q = x := by
    by_cases hne : ∃ x y, x ≠ y ∧ ¬ G.Adj x y
    · obtain ⟨x, y, hxy, nxy⟩ := hne
      -- every non-edge meets `{x, y}`
      have hmeet : ∀ p q, p ≠ q → ¬ G.Adj p q → p = x ∨ p = y ∨ q = x ∨ q = y := by
        intro p q hpq npq
        by_contra hc
        push Not at hc
        exact npq (hB x y p q hxy (Ne.symm hc.1) (Ne.symm hc.2.2.1) (Ne.symm hc.2.1)
          (Ne.symm hc.2.2.2) hpq nxy)
      by_contra hc
      push Not at hc
      obtain ⟨p, q, hpq, npq, hpx, hqx⟩ := hc x
      obtain ⟨p', q', hpq', npq', hpy, hqy⟩ := hc y
      -- `{p, q}` contains `y`, `{p', q'}` contains `x`
      obtain ⟨a, hay, hax, nya⟩ : ∃ a, a ≠ y ∧ a ≠ x ∧ ¬ G.Adj y a := by
        rcases hmeet p q hpq npq with h | h | h | h
        · exact absurd h hpx
        · subst h; exact ⟨q, Ne.symm hpq, hqx, npq⟩
        · exact absurd h hqx
        · subst h; exact ⟨p, hpq, hpx, fun h => npq h.symm⟩
      obtain ⟨b, hbx, hby, nxb⟩ : ∃ b, b ≠ x ∧ b ≠ y ∧ ¬ G.Adj x b := by
        rcases hmeet p' q' hpq' npq' with h | h | h | h
        · subst h; exact ⟨q', Ne.symm hpq', hqy, npq'⟩
        · exact absurd h hpy
        · subst h; exact ⟨p', hpq', hpy, fun h => npq' h.symm⟩
        · exact absurd h hqy
      by_cases hab : a = b
      · subst hab
        exact nya (hA x y a hxy (Ne.symm hax) (Ne.symm hay) nxy nxb)
      · exact nya (hB x b y a (Ne.symm hbx) hxy (Ne.symm hax) hby (Ne.symm hab)
          (Ne.symm hay) nxb)
    · push Not at hne
      obtain ⟨x⟩ := ‹Nonempty W›
      exact ⟨x, fun p q hpq npq => absurd (hne p q hpq) npq⟩
  refine case_star G hG x (fun p q hp hq hpq => ?_)
  by_contra npq
  rcases hx p q hpq npq with h | h
  · exact hp h
  · exact hq h

/-- **Erdős Problem 597, finite case, for all `K₄`-free graphs on at most five vertices.** This
is the formal statement `Erdos597.erdos_597.variants.finite` of Formal Conjectures with the
extra hypothesis `Fintype.card W ≤ 5`. -/
theorem erdos_597_finite_of_card_le_five :
    ∀ (W : Type) [Fintype W] (G : SimpleGraph W), Fintype.card W ≤ 5 → G.CliqueFree 4 →
      OrdinalGraphRamsey ((ω_ 1) ^ (2 : ℕ)) ((ω_ 1) * ω) G := by
  intro W' _ G hcard hG
  by_cases hne : Nonempty W'
  · obtain ⟨v, c, hc⟩ := exists_apex_of_card_le_five G hcard hG
    exact erdos_597_finite_of_apex_bipartite W' G v c hc
  · intro red blue _
    have : IsEmpty W' := not_nonempty_iff.mp hne
    exact Or.inr ⟨fun a => isEmptyElim a, fun a => isEmptyElim a, fun a => isEmptyElim a⟩

end ThreeCol597

#print axioms ThreeCol597.erdos_597_finite_of_colorable_three
#print axioms ThreeCol597.erdos_597_finite_of_apex_bipartite
#print axioms ThreeCol597.exists_apex_of_card_le_five
#print axioms ThreeCol597.erdos_597_finite_of_card_le_five

/-! ## Link with the Formal Conjectures statement (generated by `make_statement_check.sh`) -/

open Ordinal in
/-- The open Formal Conjectures statement `Erdos597.erdos_597.variants.finite` implies our
theorem, using only that a 3-colourable graph is `K₄`-free: our statement is that statement with
the hypothesis `G.CliqueFree 4` replaced by the stronger hypothesis `G.Colorable 3`. -/
example (h : type_of% @Erdos597.erdos_597.variants.finite) :
    type_of% @ThreeCol597.erdos_597_finite_of_colorable_three :=
  fun W _ G hG => h W G (hG.cliqueFree (by norm_num))

open Ordinal in
/-- Our theorem gives, for 3-colourable graphs, the conclusion of the Formal Conjectures statement,
with the definition `OrdinalGraphRamsey` of Formal Conjectures itself. -/
example (W : Type) [Fintype W] (G : SimpleGraph W) (hG : G.Colorable 3) :
    OrdinalGraphRamsey ((ω_ 1) ^ (2 : ℕ)) ((ω_ 1) * ω) G :=
  ThreeCol597.erdos_597_finite_of_colorable_three W G hG

open Ordinal in
/-- The five-vertex corollary is the Formal Conjectures statement with one extra hypothesis. -/
example (h : type_of% @Erdos597.erdos_597.variants.finite) :
    type_of% @ThreeCol597.erdos_597_finite_of_card_le_five :=
  fun W _ G _ hG => h W G hG
