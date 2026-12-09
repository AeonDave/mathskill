# Library design and mathlib style

Design rules adapted from Trail of Bits' [writing-lean-proofs](https://trailofbits.com/skills/writing-lean-proofs/) skill (library design section); style quick checks from [cameronfreer/lean4-skills](https://github.com/cameronfreer/lean4-skills) (MIT) and the [mathlib style guide](https://mathlib.org/contribute/style.html). Wording and the lab run are ours (Lean 4.37.0-rc2, mathlib v4.37.0-rc2, 2026-12).

Design top-down, prove bottom-up: proofs are irrelevant to later declarations, only statements and definitions are. Spend the effort on definitions and their API; proofs against an accepted skeleton are replaceable.

## Definitions

- Prefer a total function with a junk value to a subtype or `Option` argument (mathlib's `(0 : ℝ)⁻¹ = 0`, `Nat.sub`): side conditions then sit on the lemmas that need them, not on every use. The price is paid in statements, where a missing hypothesis makes a claim vacuous or wrong at the junk point (`math-lean-formalization`, statement fidelity).
- Bundle. A new kind of morphism is a structure with a `FunLike` (dependent: `DFunLike`) instance; a new kind of subobject a structure with a `SetLike` instance; properties are structure fields, not separate `IsHom`-style predicates. The instance supplies coercion, `∈`, `⊆` and the generic lemmas (`SetLike.ext`, `DFunLike.ext`).
- Choose one canonical spelling for each concept that has several (the simp-normal form) and state every API lemma for that spelling only; otherwise `simp` and `rw` stall on a form nobody wrote lemmas for.
- Write the API in the same file as the definition, before any use: `@[ext]`, `@[simp]` membership or coercion lemmas, injectivity. Downstream proofs use the API, never `unfold` or `show ... from rfl`.

```lean
/-- Subsets of `ℕ` closed under addition, bundled so that `SetLike` supplies `∈`. -/
structure AddClosed where
  carrier : Set ℕ
  add_mem' : ∀ {a b}, a ∈ carrier → b ∈ carrier → a + b ∈ carrier

namespace AddClosed

instance : SetLike AddClosed ℕ := ⟨carrier, fun S T h ↦ by cases S; cases T; congr⟩

@[ext] theorem ext {S T : AddClosed} (h : ∀ n, n ∈ S ↔ n ∈ T) : S = T := SetLike.ext h

theorem add_mem {S : AddClosed} {a b : ℕ} (ha : a ∈ S) (hb : b ∈ S) : a + b ∈ S :=
  S.add_mem' ha hb

/-- The even numbers. -/
def evens : AddClosed := ⟨{n | Even n}, fun ha hb ↦ ha.add hb⟩

@[simp] theorem mem_evens {n : ℕ} : n ∈ evens ↔ Even n := Iff.rfl

example : 10 ∈ evens := by simp [Nat.even_iff]
example (S : AddClosed) (h : 1 ∈ S) : 3 ∈ S := add_mem (add_mem h h) h

end AddClosed
```

The two examples use only the API: `simp` through `mem_evens`, membership through `add_mem`; neither unfolds `AddClosed`.

## Style quick checks

- Lines at most 100 characters (mathlib style guide; linted). Do not wrap at 80.
- `fun x ↦ e` for mathematical lambdas; `=>` stays for `match` and `do` branches.
- A statement continued over several lines is indented 4 spaces, the proof 2 (style guide).
- `·` for every subgoal, `show` at the head of a block (`proving-workflow.md`).
- In a project from the `math` template the mathlib linter set is on (`weak.linter.mathlibStandardSet = true`), so these show up as `lake build` warnings; read them before submitting rather than eyeballing.
