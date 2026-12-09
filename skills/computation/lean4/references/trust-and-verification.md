# Trust and verification: what a Lean check establishes

Runs: Lean 4.37.0-rc2, mathlib tag v4.37.0-rc2, lab, 2026-12-09. Primary source for the escalation ladder: [Validating a Lean proof](https://lean-lang.org/doc/reference/latest/ValidatingProofs/) in the Lean reference (sections "Blue double check marks", "Printing axioms", "Re-checking with lean4checker", "Gold standard: comparator"). Community checklist: [Did you prove it?](https://leanprover-community.github.io/did_you_prove_it.html).

## What the kernel checks and what it does not

The kernel type-checks every declaration's proof term against its statement, given the definitions, axioms and imports in scope. It does not check:
- that the statement means what its name or docstring says (`TheRiemannHypothesis` can be any `Prop`);
- that notation, macros, instances and coercions in scope elaborate to the expected terms;
- that axioms are consistent, or that `@[implemented_by]`/`@[extern]` code agrees with its specification when native evaluation is used;
- that the file you looked at is the one the build compiled, with the toolchain and mathlib revision you think.

## Axiom audit

```lean
theorem t_sorry : 2 + 2 = 5 := by sorry
#print axioms t_sorry
theorem t_native : 2 ^ 64 % 7 = 2 := by native_decide
#print axioms t_native
theorem t_decide : 2 ^ 10 % 7 = 2 := by decide
#print axioms t_decide
theorem t_classical (p : Prop) : p ∨ ¬ p := Classical.em p
#print axioms t_classical
theorem t_rfl : (2 : ℕ) + 2 = 4 := rfl
#print axioms t_rfl
axiom myAx : (2 : ℕ) + 2 = 5
theorem t_ax : (2 : ℕ) + 2 = 5 := myAx
#print axioms t_ax
```

Real output (lab):

```text
Trust.lean:3:8: warning: declaration uses `sorry`
't_sorry' depends on axioms: [sorryAx]
't_native' depends on axioms: [propext, t_native._native.native_decide.ax_1_1]
't_decide' depends on axioms: [propext]
't_classical' depends on axioms: [propext, Classical.choice, Quot.sound]
't_rfl' does not depend on any axioms
't_ax' depends on axioms: [myAx]
```

| Listed axiom | Meaning | Verdict |
|---|---|---|
| subset of `propext`, `Classical.choice`, `Quot.sound` | Lean's standard logic; essentially all of mathlib uses all three | Proved |
| `sorryAx` | A `sorry`, an elaboration error turned into `sorry`, or an incomplete dependency, anywhere in the transitive closure | Not proved |
| `X._native.native_decide.ax_N_M` (Lean ≥ 4.29; earlier `Lean.ofReduceBool` with `Lean.trustCompiler`) | A computation trusted from compiled code: compiler plus every `implemented_by`/`extern` reached | Conditional; external checkers cannot replay it |
| any other name | A declared `axiom` | Conditional on that axiom; it may be false |

`#print axioms` is transitive: it reports axioms used by every lemma the proof depends on, which is why it catches a `sorry` in a helper that the blue tick misses. Run it on the main theorem, not on lemmas. A file containing only `theorem only_sorry : 1 = 2 := by sorry` made `lake env lean` print one warning and exit 0 (lab): exit status and a green CI badge are not an audit.

## Hypotheses escape the axiom audit

`#print axioms` lists axioms, never hypotheses. A cited result carried as a theorem binder, as a `Prop` field of a structure argument, or as a `Prop`-valued class assumption leaves the axiom line standard, even when the hypothesis is false. Lab run (each statement concludes `0 = 1` from an unsatisfiable assumption):

```lean
theorem main_of_key (key : ∀ n : ℕ, n + 1 ≤ n) : (0 : ℕ) = 1 := by
  have := key 0; omega
#print axioms main_of_key

structure Setup where
  N : ℕ
  key : N + 1 ≤ N
theorem main (S : Setup) : (0 : ℕ) = 1 := by
  have := S.key; omega
#print axioms main

class KeyLemma : Prop where
  key : ∀ n : ℕ, n + 1 ≤ n
theorem main' [KeyLemma] : (0 : ℕ) = 1 := by
  have := KeyLemma.key 0; omega
#print axioms main'

example : IsEmpty Setup := ⟨fun S => by have := S.key; omega⟩
example : ¬ KeyLemma := fun h => by have := h.key 0; omega
```

Real output (namespace `Demo`, linter hint text trimmed):

```text
'Demo.main_of_key' depends on axioms: [propext, Classical.choice, Quot.sound]
'Demo.main' depends on axioms: [propext, Classical.choice, Quot.sound]
Gaps.lean:20:8: warning: The instance assumption `[KeyLemma]` does not contain free variables.
'Demo.main'' depends on axioms: [propext, Classical.choice, Quot.sound]
```

All three are axiom-clean and prove only "missing mathematics implies result". The last two examples are the test that exposes it: an `IsEmpty`/`¬` proof shows the assumption unsatisfiable; constructing an instance shows it satisfiable. The `linter.concreteInstances` warning flags only a class assumption without free variables; a binder or a structure field gets no warning. `lean_minimal_hypotheses` (lean-lsp-mcp) skips instance binders. Audit rule: list every explicit, instance and structure-field hypothesis of `#check @thm` that is not a standard mathematical hypothesis of the informal statement; each one is a named condition of the claim (how to carry cited results as hypotheses: `math-lean-formalization`, formalizing a paper).

## Oracle tactics

[LeanSage](https://github.com/oOo0oOo/LeanSage) (MIT, commit 0beba03, README tested with SageMath 10.7, Lean 4.34.1): `by sage` in its default oracle mode asks Sage and, on success, closes the goal with `sorry`; the README states that an oracle success is not a Lean proof, and `#print axioms` shows `sorryAx`. On an existential goal Sage can return witnesses that are inserted into a real proof (witness mode; its tests reject `sorryAx` there). `sage%` only suggests a computed term. Doc-verified; not run in the lab. Treat any external-oracle tactic the same way until `#print axioms` says otherwise.

## Ways to get a misleading green without a visible axiom

- **Wrong `implemented_by` plus native evaluation.** Lab run:

```lean
def badImpl (n : ℕ) : Bool := false
@[implemented_by badImpl] def isBig (n : ℕ) : Bool := decide (n > 10)
theorem bogus : isBig 100 = false := by native_decide
#print axioms bogus
example : isBig 100 = true := by decide
```

Output: `'bogus' depends on axioms: [bogus._native.native_decide.ax_1_1]`, and the `decide` example also compiles: two contradictory facts accepted. Only the axiom line reveals it. `@[extern]` works the same way.

- **Local notation and macros.** Lab run:

```lean
section
local macro_rules | `($a + $b) => `($a * $b)
theorem looks_like_add : (2 : ℕ) + 3 = 6 := by decide
end
#check looks_like_add
```

Output: `looks_like_add : 2 * 3 = 6`. Axioms are standard; the source text lies. Read the statement with `#check`/`#print` outside every section, or pretty-print with `set_option pp.notation false` / `pp.explicit true`. Instance overrides act without any visible change in the printed statement: with `local instance : Add ℕ := ⟨Nat.mul⟩`, `example : (2 : ℕ) + 3 = 6 := by decide` compiles (lab), and `pp.notation false` still prints `HAdd.hAdd 2 3`; only `pp.explicit true` exposes the instance term. Redefined names in a namespace (`def Nat.Prime ...` shadowing) and `open ... renaming` act the same way.
- **`set_option` and meta-level tricks.** `debug.skipKernelTC` disables kernel checking (named in the Lean reference as plainly dishonest). Custom elaborators, `run_cmd` and `addDecl` with low-level API can add declarations the kernel never saw; `leanchecker` replays the `.olean` and catches that.
- **Wrong target.** The theorem lives in a file the build never imports, or a same-named declaration in another namespace is the one checked. Build the exact module (`lake build +Module.Path`) and `#print axioms Fully.Qualified.name`.

## Independent re-checking (state in Lean 4.37.0-rc2, 2026-12-09)

| Tool | Status | Call | What it adds |
|---|---|---|---|
| `leanchecker` | In the toolchain since v4.28.0; standalone `lean4checker` deprecated ([README](https://github.com/leanprover/lean4checker)) | `lake env leanchecker Module` or `--fresh Module` after `lake build` | Replays `.olean` declarations through the kernel: catches bugs in environment handling and declarations added without kernel check. Trusts the `.olean` format. Binary present in the lab; not exercised (it reported no oleans for the queried module) |
| `lake check` | In core since v4.35.0 | `lake check [--paranoid] [--json]` | Builds default targets in a `bwrap` sandbox, exports, replays through the kernel, errors on non-standard axioms. `--paranoid` adds `leanchecker-paranoid`, `lean4lean`, `nanoda`, `con-leche`, `con-ron` (help text, lab) |
| `lake comparator` | In core since v4.35.0; standalone repository deprecated ([README](https://github.com/leanprover/comparator)) | `lake comparator --config comparator.json --paranoid` | Judges a solution file against a trusted challenge file: identical statements including transitively used definitions, only permitted axioms, accepted by all configured kernels. Requires a clean build, `bubblewrap` (Linux only), a non-privileged user |

`comparator.json` names `challenge_module`, `solution_module`, `theorem_names` and `permitted_axioms` (e.g. `["propext", "Quot.sound", "Classical.choice"]`). The help text states the limit: comparator "has no way to figure out whether the statements in the challenge file properly correspond to the meaning intended by their author". The challenge file and everything it imports must be written or reviewed in a trusted environment before the solution is ever built. Native-evaluation proofs fail all three tools by design. Use comparator for AI-generated or competition proofs; the Lean reference classifies un-reviewed AI-generated proofs as possibly malicious, not merely buggy. Large projects now ship a challenge/solution pair for this (PFR's `PFRPalomar/Challenge.lean`, Carleson's README recommends comparator).

`lake check`/`lake comparator` help pages were read in the lab; neither was run end to end there (no `bubblewrap` setup tested).

## Did the patch keep the statement?

When an agent edits a file, a green build says nothing about whether the theorem still says what it said. Keep a frozen copy of each target statement in a file the agent does not edit, closed by the theorem itself: `example : ∀ n : ℕ, MyPrime n → 2 ≤ n := fun n h => two_le n h`. If a patch adds a hypothesis to `two_le`, this file stops compiling (lab: `Type mismatch ... has type n = 2 → 2 ≤ n but is expected to have type 2 ≤ n`). A text diff of the declaration is weaker: it misses changes made through notation, `variable` blocks and instances. Neither check sees a change inside a definition the statement uses, which only `lake comparator` (above, Linux) or a frozen copy of the definitions catches:

```lean
import Mathlib

-- The patch weakened the definition; the theorem text and the frozen statement are unchanged.
def MyPrime (n : ℕ) : Prop := 2 ≤ n

theorem two_le (n : ℕ) (h : MyPrime n) : 2 ≤ n := h

example : ∀ n : ℕ, MyPrime n → 2 ≤ n := fun n h => two_le n h   -- still compiles
```

## Pinning and reproducibility

Toolchain and manifest pinning, the cache, `lake update` and the CI gate live in `project-and-toolchain.md`.

## Exit gates before writing "formally verified"

1. **Statement fidelity.** The `#check @thm` type, read blind, says the intended theorem; vacuity and junk-value checks passed (`math-lean-formalization`, statement fidelity). For a known result, compare with mathlib's or Formal Conjectures' statement; mathlib maintainers vet the statements it states for famous results (Did you prove it?).
2. **Target compilation.** `lake build` succeeds in the pinned repository and the module containing the theorem is in the build graph.
3. **Transitive axiom audit.** `#print axioms Full.name` ⊆ `[propext, Classical.choice, Quot.sound]`, or the extra axioms are listed in the claim. Every hypothesis of `#check @Full.name` that the informal statement does not have is listed as a condition. For untrusted code add `lake check` or `lake comparator --paranoid`.

Report: declaration name, repository and commit, `lean-toolchain`, mathlib rev, the commands run and the axiom line verbatim. What remains trusted after the gold standard, per the Lean reference: soundness of Lean's logic, the comparator plumbing and sandbox, no bug shared by all kernels used, and a faithful challenge statement.
