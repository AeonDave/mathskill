# Statement fidelity: what the formal statement really says

Every block below compiled on Lean 4.37.0-rc2 with mathlib tag v4.37.0-rc2 (lab, 2026-12-09) after `import Mathlib`. Each one is a true theorem that a careless translation would read as something else. Lean's own reference separates "has a valid proof" from "is the intended statement" and checks only the first ([Validating a Lean proof](https://lean-lang.org/doc/reference/latest/ValidatingProofs/)).

## Total functions and junk values

Mathlib makes partial operations total by returning a default. A statement that never mentions the side condition is still well-typed and may be trivially true, or false only at the junk point.

```lean
example : (3 : ℕ) - 5 = 0 := by decide          -- truncated subtraction
example : (7 : ℕ) / 2 = 3 := by decide          -- floor division
example : (7 : ℤ) / 0 = 0 := by decide          -- x / 0 = 0 in every division ring and in ℕ, ℤ
example : (1 : ℝ) / 0 = 0 := by simp
example : (0 : ℝ)⁻¹ = 0 := inv_zero
example : (-7 : ℤ) / 2 = -4 := by decide        -- Int `/` rounds toward -∞ ...
example : (-7 : ℤ) % 2 = 1 := by decide         -- ... and `%` is nonnegative
example : Int.tdiv (-7) 2 = -3 := by decide     -- C-style truncation is a different function
```

```lean
example : Real.sqrt (-4) = 0 := Real.sqrt_eq_zero'.mpr (by norm_num)
example : Real.log 0 = 0 := Real.log_zero
example : Real.log (-2) = Real.log 2 := Real.log_neg_eq_log 2   -- log |x|, not undefined
example : deriv (fun x : ℝ => |x|) 0 = 0 := by
  simpa using deriv_zero_of_not_differentiableAt (f := fun x : ℝ => |x|) (x := 0)
    not_differentiableAt_abs_zero                                 -- deriv of a kink is 0
example : ∑' _ : ℕ, (1 : ℝ) = 0 := by                           -- tsum of a divergent series is 0
  apply tsum_eq_zero_of_not_summable
  simpa using (Real.summable_one_div_nat_rpow (p := 0)).not.mpr (by norm_num) |>.elim
example : sInf (∅ : Set ℝ) = 0 := Real.sInf_empty
example : sInf (∅ : Set ℕ) = 0 := Nat.sInf_empty
example : ∃ x : ℝ, Real.sqrt x = 0 ∧ x ≠ 0 := ⟨-1, Real.sqrt_eq_zero'.mpr (by norm_num), by norm_num⟩
```

Consequences to check in every statement:
- A conclusion `deriv f x = c`, `∫ x in a..b, f x = c` or `∑' n, f n = c` with `c = 0` is satisfied by a non-differentiable, non-integrable or non-summable `f`. State `HasDerivAt f c x`, `IntervalIntegrable`, `HasSum f c` or add `Summable f` instead.
- `sInf S` and `sSup S` on an empty or unbounded set return junk; carry `S.Nonempty` and `BddBelow S`.
- `Real.sqrt`, `Real.log`, `x⁻¹`, `x / y`, `Real.rpow` with a negative base: the hypothesis that makes the informal statement meaningful must appear explicitly, or the formal statement covers junk cases.
- An existential whose witness can be chosen at a junk point is cheap: the last example "finds" a nonzero real with square root 0.

## Coercion placement

The elaborator inserts casts where types force them, and the result depends on where the first non-ℕ type appears.

```lean
example : ((3 - 5 : ℕ) : ℤ) = 0 := by norm_num              -- subtract in ℕ, then cast
example : ((3 : ℕ) : ℤ) - (5 : ℕ) = -2 := by norm_num       -- cast, then subtract in ℤ
example : (((7 / 2 : ℕ)) : ℝ) = 3 := by norm_num            -- floor happened before the cast
example : ((7 : ℕ) : ℝ) / 2 = 7 / 2 := by norm_num
```

With `(n : ℕ)` in the binder, `(n - 1 : ℝ)` and `((n - 1 : ℕ) : ℝ)` differ at `n = 0`. Hover or `set_option pp.coercions true` with `#check` shows each `↑`; `push_cast` normalizes casts so both versions can be compared.

## Ranges and indexing

```lean
example : Finset.range 3 = {0, 1, 2} := by decide           -- range n = {0, ..., n-1}
example : ∑ i ∈ Finset.range 4, i = 6 := by decide          -- 0+1+2+3, not 1+2+3+4
example : ∑ i ∈ Finset.Icc 1 4, i = 10 := by decide
```

`Finset.range n` starts at 0 and excludes `n`; `Finset.Icc a b` is closed, `Finset.Ico` half-open. `Fin n` indexes from 0; sequences `ℕ → ℝ` start at `a 0`, so "for all `n ≥ 1`" must be written. Check every sum, product and sequence statement on `n = 0, 1, 2` with `decide` or `norm_num [Finset.sum_range_succ]`.

## Cardinalities

```lean
example : Nat.card ℕ = 0 := Nat.card_eq_zero_of_infinite                 -- infinite ⇒ 0
example : Nat.card ℝ = 0 := Nat.card_eq_zero_of_infinite
example : (Set.univ : Set ℕ).ncard = 0 := Set.Infinite.ncard Set.infinite_univ
example : Nat.card (Set.Icc (1 : ℕ) 10) = 10 := by simp
example : ({1, 2, 2} : Finset ℕ).card = 2 := by decide
```

`Nat.card` and `Set.ncard` send infinite types and sets to 0, so "`Nat.card X ≤ 5`" does not imply finiteness: add `Finite X` or use `ENat.card`/`Set.encard` (infinite is `⊤`). `Fintype.card` requires a `Fintype` instance, which makes finiteness part of the statement. `Finset` is finite by construction; a `Set` is not. Cardinal-valued `Cardinal.mk` is the right object for infinite counting.

## Binders, universes and quantifiers

```lean
theorem card_le {α : Type*} [Fintype α] (s : Finset α) : s.card ≤ Fintype.card α :=
  Finset.card_le_univ s
#check @card_le
-- @card_le : ∀ {α : Type u_1} [inst : Fintype α] (s : Finset α), s.card ≤ Fintype.card α
```

- `#check @thm` prints every implicit and instance argument, i.e. the full universal closure. Read it, not the source line: `variable` declarations in a `section` silently add hypotheses (including typeclass assumptions like `[Fact p.Prime]` or `[CharZero K]`) to every theorem that mentions them.
- `Type*` makes the statement universe-polymorphic; usually harmless, but a statement about "all groups" quantifies over one universe level at a time.
- Quantifier order: `∀ ε > 0, ∃ δ > 0, ∀ x` versus `∃ δ > 0, ∀ ε > 0, ∀ x` is pointwise versus uniform; `∀ x, ∃ N` versus `∃ N, ∀ x`. Back-translation catches this; a proof does not.

## Vacuous and inconsistent hypotheses

A theorem whose hypotheses cannot all hold is provable and says nothing.

```lean
theorem t_vac (n : ℕ) (h : n < 0) : n = 37 := absurd h (Nat.not_lt_zero n)
example : ¬ ∃ n : ℕ, n < 0 := by simp                                   -- the test that exposes it
example (x : ℝ) (h1 : x ^ 2 < 0) : False := by nlinarith [sq_nonneg x]  -- derive False from hyps
```

Tests: (1) state `example (hyps) : False` and throw `simp`, `linarith`, `nlinarith`, `omega`, `decide`, `aesop` at it for a few seconds; success means the statement is vacuous. (2) Prove `∃ x, hyps x` with an explicit small witness, which shows the hypotheses are satisfiable. (3) For a structure or class used as hypothesis, construct one instance. A satisfiable hypothesis set is the cheapest certificate against vacuity.

## Testing the statement before proving it

```lean session
example : ∀ n : ℕ, n - 1 < n := by plausible
-- error: Found a counter-example!  n := 0  issue: 0 < 0 does not hold
```

`plausible` (random testing with shrinking; a lake dependency of mathlib) refutes a mis-stated universal claim in seconds. A counterexample is decisive; no counterexample is no evidence. For finite fragments, `decide` evaluates a closed instance (e.g. `∀ n < 3, ...` over `ℕ` with a bounded quantifier); `norm_num` evaluates numerals and primality (`Nat.Prime 1000003` closes by `norm_num`).

## Decidability and classical logic

`decide` needs a `Decidable` instance that reduces. Under `open Classical` every proposition gets the instance `Classical.propDecidable`, which does not compute: in the lab (4.37.0-rc2) `decide` on `Real.pi = 0 ∨ Real.pi ≠ 0` failed with `Tactic 'decide' failed to reduce ... reduction got stuck at choice`, the hint naming `propDecidable` from `open scoped Classical`. This does not change what a statement means, but a definition that branches with `if p then ... else ...` on a classical instance cannot be evaluated by `decide`, `#eval` or `rfl`, so you lose the cheap instance tests above. Keep computable `DecidableEq`/`DecidablePred` instances in definitions you want to test.

## Definition red team

Run on every new `def`, `structure`, `class` or `instance` before proving anything about it; the checks follow the definition section of [mathlib-quality's red-team rubric](https://github.com/CBirkbeck/mathlib-quality/blob/19f70887b0fdd0a7035aae793a08251fbafd8abd/skills/mathlib-quality/references/tauceti-redteam.md) (MIT, commit 19f7088, 2026-11-24); wording and examples are ours.

| Check | Lean form | A failure means |
|---|---|---|
| Witness | `example : IsFoo standardExample := ...` | Too strong, or unusable: you cannot even build the standard case |
| Non-witness | `example : ¬ IsFoo standardNonExample := ...`; also try to prove `IsFoo nonExample` | A provable non-example: too weak |
| Agreement with mathlib | `example : ∀ x, IsFoo x ↔ Mathlib.foo x := ...` | Disagreement: wrong definition. Success: a duplicate; use mathlib's |
| Specialisation | Instantiate the main theorem at a known case: `example : <known fact> := thm ...` | The general statement does not specialise to what it should |
| Degenerate inputs | `n = 0`, empty set, trivial group, zero ring, characteristic 2 | A junk value making something hold for the wrong reason |
| Instance diamond | `example : (inst₁ : C T) = inst₂ := rfl`, then `by with_reducible_and_instances rfl` | Not defeq: two incompatible structures. Defeq only at default transparency: `rw`/`simp` match at instance transparency and fail on visibly equal terms (second witness below) |
| Name against strength | Read `#check @foo_iff`, `@foo_eq`, `@foo_unique` | `_iff` proving one direction, `_eq` proving `≤`, `_unique` without uniqueness: the name overclaims |
| Unexercised `Prop` | A predicate or hypothesis structure with no nontrivial witness | Try to prove it unsatisfiable or always true |

Discriminating example (lab): the textbook-looking definition passes the witness test and fails the non-witness test.

```lean
def MyPrime (n : ℕ) : Prop := ∀ d, d ∣ n → d = 1 ∨ d = n
example : MyPrime 7 := fun d hd => (Nat.prime_seven).eq_one_or_self_of_dvd d hd
example : MyPrime 1 := fun _ hd => Or.inl (Nat.dvd_one.mp hd)    -- 1 is not prime
example : ¬ ∀ n, MyPrime n ↔ n.Prime :=
  fun h => Nat.not_prime_one ((h 1).mp fun _ hd => Or.inl (Nat.dvd_one.mp hd))
example (n : ℕ) (h : n.Prime) : MyPrime n := fun d hd => h.eq_one_or_self_of_dvd d hd
example : (AddMonoidWithOne.toNatCast : NatCast ℤ) = instNatCastInt := by
  with_reducible_and_instances rfl
```

All six compiled. The fifth line is what a one-directional `myPrime_iff (h : n.Prime) : MyPrime n` proves: only reading the name against `#check` catches it. Agreement by `rfl` shows equal values, not equal computational behaviour: a `def` run by `decide` or `#eval` can still be slow or stuck.

Second witness (lab), a diamond whose sides are defeq only at default transparency; the `text` block is the real output:

```lean
class Ctx (α : Type) where val : α
instance instCtx : Ctx ℕ := ⟨1⟩
set_option warn.classDefReducibility false in
def myCtx : Ctx ℕ := ⟨1⟩                     -- semireducible, like the slow path of a real diamond
set_option linter.unreachableTactic false
set_option linter.unusedTactic false
example : myCtx = (instCtx : Ctx ℕ) := rfl
example : myCtx = (instCtx : Ctx ℕ) := by
  first | with_reducible_and_instances rfl | trace "not defeq at instance transparency"; rfl
example (h : myCtx.val = 1) : (instCtx : Ctx ℕ).val = 1 := by
  first | rw [h] | trace "rw [h] fails"; exact h
```

```text
not defeq at instance transparency
rw [h] fails
```


## Back-translation protocol

1. Write the informal statement with every implicit hypothesis made explicit (domains, nonemptiness, `n ≥ 1`, differentiability, summability).
2. Write the Lean statement. Run `#check @thm` and read the printed type aloud as mathematics without looking at the original. Have a second agent or person do this blind when the result matters.
3. List each operation from the junk-value, coercion, range and cardinality sections above that occurs, and check its edge case.
4. Run the vacuity test (`False` from hypotheses) and a satisfiability witness.
5. Instantiate at 2-3 small values and evaluate with `decide`/`norm_num`/`simp`; run `plausible` on the universal form.
6. Prefer existing mathlib definitions to new ones; run the definition red team above on each new one.
7. If mathlib or Formal Conjectures already states the result, compare with that statement and note any difference in hypotheses (`formalization-landscape.md`).
