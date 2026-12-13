# Formalizing a paper: faithful statements and faithful proofs

Check statement fidelity separately from a claim to follow the paper’s proof. A successful alternative proof can bypass the disputed step. The protocol below adapts the rules of [vltanh/formalize-math-paper](https://github.com/vltanh/formalize-math-paper) (Apache-2.0, `SKILL.md` sections "Principles" and "Rules", commit 768ec76, 2026-11-26); wording, the Lean examples and the route command are ours. Runs: Lean 4.37.0-rc2, mathlib v4.37.0-rc2, lab, 2026-12-09.

## Rules that change what you write

| Situation | Do | Why a plausible shortcut fails |
|---|---|---|
| The paper's proof cites a result (another paper, a "well-known" lemma) you have not proved | Make it a named hypothesis of every theorem that uses it: `(hCite : Smith2019_Thm4)` where `def Smith2019_Thm4 : Prop := ...` states it in full, with the citation in the docstring. Report the theorem as conditional on it until it is proved | An `axiom` leaves no visible trace at the statement; a `Prop` field inside a structure that also carries data, or a `[Class]` assumption, hides the dependency from a reader, from `#print axioms` and from `lean_minimal_hypotheses` (`lean4`, trust and verification) |
| A statement takes an object of the paper as a parameter instead of constructing it | Add the property that defines the object, or construct it (`n.minFac`, not "some prime `p ∣ n`") | Without it the theorem is about every object satisfying the other hypotheses: a different, usually false, statement (example below) |
| Lean's representation differs from the paper's (indices from 0, `List` for a family, a bundled mathlib structure, a concrete model of an object defined up to isomorphism) | Prove a bridge lemma connecting the two and record the choice | Assumed equivalence is an unproved step; off-by-one and up-to-isomorphism gaps live exactly there |
| A proof step fails | Find a correct argument for the printed statement; record the gap in the paper's proof | Adding the hypothesis the step "needs" weakens the paper's result silently. A gap in a proof is not a false statement |
| The printed statement seems false | Find a counterexample and check it in Lean (`decide`, `norm_num`, `#eval`); only then change the statement, and report the change. An obvious misprint with a single possible reading is the one exception | A hypothesis added without a counterexample is a weakening with no evidence |
| mathlib or a slicker argument already proves the result | Keep that proof as a separate theorem, outside the paper's chain; prove the paper's result by the paper's argument, or report it as checked by another route | A different proof of a faithful statement verifies the theorem, not the paper's proof: the paper's argument may still be wrong |

## Data without its defining property

Paper: "let `p` be the least prime factor of a composite `n > 1`; then `p² ≤ n`". Dropping "least":

```lean
example : ¬ ∀ n p : ℕ, p.Prime → p ∣ n → ¬ n.Prime → 1 < n → p ^ 2 ≤ n := by
  intro h
  have := h 6 3 (by norm_num) (by norm_num) (by norm_num) (by norm_num)
  omega
#check @Nat.minFac_sq_le_self
```

Real output: the refutation compiles (`n = 6`, `p = 3`), and `@Nat.minFac_sq_le_self : ∀ {n : ℕ}, 0 < n → ¬Nat.Prime n → n.minFac ^ 2 ≤ n` is the faithful version, with the parameter replaced by its construction.

## Find the exact target in a multi-paper release

Index by **configuration path and fully qualified theorem name**. A paper, a solution module, a theorem and a checker run are different units. [Comparator config, v4.34](https://github.com/leanprover/comparator/blob/v4.34.0/Main.lean#L317-L363) separates the target list, definitions with holes, allowed axioms and external kernels.

Use `script/lean_targets.py` from the installed skill directory (repository root in a checkout). For an OpenAI-style Lean tree at `LEANDIR` run the following from the helper’s parent tree.

```sh
python script/lean_targets.py LEANDIR/ComparatorChallenges --manifest LEANDIR/formalization.yaml --find Schanuel
python script/lean_targets.py LEANDIR/ComparatorChallenges/Schanuel.json --probe OAI.NumberTheory.Transcendence.schanuel
```

- Give one JSON file or a directory containing only Comparator configs. Directory scans include nested configs. Counts cover the scan. `--find` selects target rows by substring in a theorem, module, config path or definition hole. `definition_holes` and `empty_theorem_lists` cover all configs even when there is no theorem to match. The optional PyYAML `--manifest` join expects `comparator_config`, `declaration` and `file` strings on each `status.main_results` row. Paths are relative to that YAML. A manifest can list selected results. A different file can be a re-export, as [Borsuk.Main](https://github.com/openai/math/blob/0a7d702ba75d/lean/OAI/Geometry/Borsuk/Main.lean#L1-L5) illustrates.
- `--probe` requires an exact unique target with plain dotted identifiers. Redirect its Lean text to a UTF-8 file and run `lake env lean Probe.lean` in the pinned project with the solution built. The probe imports the **solution** and prints the type and axiom dependencies, plus the bodies of all declared holes in that config (proofs suppressed). A listed hole need not be used by every target. The challenge may deliberately contain `sorry`. The script reads metadata only. An allowed axiom may be unused and a listed checker may never have run.
- For a repeated name inspect both challenges. [BalancedThreeStack](https://github.com/openai/math/blob/0a7d702ba75d/lean/ComparatorChallenges/BalancedThreeStack.json) and [ForcedNavierStokesComputation](https://github.com/openai/math/blob/0a7d702ba75d/lean/ComparatorChallenges/ForcedNavierStokesComputation.json) target the same solution declaration. Conversely [family 382](https://github.com/openai/math/blob/0a7d702ba75d/lean/docs/382.md#scope) lists a monodromy paper but explicitly excludes its general theorem from these challenges.
- Keep checker disagreements per target. In [Sutherland's December 2026 abc audit, “What fails, and why”](https://math.mit.edu/~drew/abc/), the mismatch for `MinimalFourTermException` was in auxiliary proof terms. Check both terms prove the **same proposition** before invoking proof irrelevance. It cannot identify two data-valued instances merely because they have the same type. Record the failed comparison even if other kernels accept the solution.

### Test how much a solution may choose

For a [Comparator definition hole](https://github.com/leanprover/comparator#definition-holes), the checked interface leaves the body to the solver. Take the conjunction of targets and existentially quantify **one shared term per hole** of the full declared type, preserving dependencies between holes. Does the resulting proposition still imply the intended claim?

- A free `answer : Prop` and `answer ↔ P` give nothing about P. Set `answer := P` and prove the equivalence by reflexivity. Even existence of a Boolean with that specification follows classically. To infer a verdict demand a proof that the supplied Boolean equals a particular constructor and compose it with the equivalence.
- A theorem that just projects a field can carry real content. In [ElementaryPositivity, lines 48–69](https://github.com/openai/math/blob/0a7d702ba75d/lean/ComparatorChallenges/ElementaryPositivity.lean#L48-L69), a witness for each graph must assign partitions to admissible permutations and prove the expansion for **all** alphabet sizes r with the same assignment. The [solution, lines 23–43](https://github.com/openai/math/blob/0a7d702ba75d/lean/OAI/Combinatorics/Chromatic/Main.lean#L23-L43) selects a table before r enters. To audit a finite test follow [`uniform_expansion_of_test`](https://github.com/openai/math/blob/0a7d702ba75d/lean/OAI/Combinatorics/Chromatic/Witness/ElementaryAlphabetRigidity.lean#L121-L134). It transfers the identity from n colours to all r by comparing to **another witness already uniform in r**. Using this lemma to establish the first such witness would be circular.

## Trace a cited result through other namespaces

A prefix filter during traversal misses a proof that leaves the paper namespace and re-enters it. Ask for a **specific path** from the theorem to a cited declaration. Check the paper's actual proof references and bridge lemmas alongside this witness.

```lean
import Lean

theorem Paper.ingredient : 2 ≤ 3 := by decide
theorem Bridge.step : 2 ≤ 4 := Nat.le_trans Paper.ingredient (by decide)
theorem Paper.viaBridge : 2 ≤ 4 := Bridge.step
theorem Paper.direct : 2 ≤ 4 := by decide

open Lean Elab Command in
elab "#route " origin:ident " => " target:ident : command => do
  let env ← getEnv
  let root ← liftCoreM <| realizeGlobalConstNoOverloadWithInfo origin
  let goal ← liftCoreM <| realizeGlobalConstNoOverloadWithInfo target
  let mut seen : NameSet := ({} : NameSet).insert root
  let mut todo : List (Name × List Name) := [(root, [root])]
  for _ in [0:50000] do
    match todo with
    | [] =>
      logInfo m!"No path through available bodies from {root} to {goal}"
      return
    | (c, path) :: rest =>
      todo := rest
      let some ci := env.find? c | throwError "missing declaration {c}"
      if let some v := ci.value? (allowOpaque := true) then
        for d in v.getUsedConstants do
          if d == goal then
            logInfo m!"{(d :: path).reverse}"
            return
          if !seen.contains d then
            seen := seen.insert d
            todo := (d, d :: path) :: todo
  throwError "route search unfinished"

#route Paper.viaBridge => Paper.ingredient
#route Paper.direct => Paper.ingredient
#print axioms Paper.viaBridge
#print axioms Paper.direct
```

Output on Lean 4.37.0-rc2

```text
[Paper.viaBridge, Bridge.step, Paper.ingredient]
No path through available bodies from Paper.direct to Paper.ingredient
'Paper.viaBridge' does not depend on any axioms
'Paper.direct' does not depend on any axioms
```

The walk reads constants in available bodies, including opaque proofs via `allowOpaque`. A hit can be incidental, e.g. a type annotation or an unused argument. A miss is relative to bodies available in that environment. It omits separate declaration types and cannot see through hidden bodies. The explicit work limit raises an error on exhaustion. For route fidelity inspect the uses along the path and explain any replacement of the paper's key step.

## Packaging the claim

- Pair the challenge definitions with their TeX counterparts, including normalization and exceptional inputs, before comparing the solution (`lean4`). An independent reader should check this translation.
- Label each Lean result with the paper's number in its docstring (`/-- Theorem 1.2 (thm:main). -/`) so route and status tables can be generated.
- Status vocabulary per numbered result: proved by the paper's route; proved by another route (state which); conditional on named hypotheses (list them); statement false (counterexample, checked in Lean); corrected misprint; not formalized. A README that says "formalized" for a result in the third class overclaims.
- Finish with the exit gates: `#print axioms` on every main theorem ⊆ the standard three, `#check @thm` read for binders, route differences each with a reason.
