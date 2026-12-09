# Formalizing a paper: faithful statements and faithful proofs

A formalization of a paper makes two claims: each Lean statement says what the paper's result says (`statement-fidelity.md`), and each Lean proof follows the paper's proof. The axiom audit checks neither. The protocol below adapts the rules of [vltanh/formalize-math-paper](https://github.com/vltanh/formalize-math-paper) (Apache-2.0, `SKILL.md` sections "Principles" and "Rules", commit 768ec76, 2026-11-26); wording, the Lean examples and the route command are ours. Runs: Lean 4.37.0-rc2, mathlib v4.37.0-rc2, lab, 2026-12-09.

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

## Route check: does the Lean proof cite what the paper cites?

The results a paper's proof cites form its route. Extract it per numbered result from the TeX (`\ref`, `\cite` inside the proof environment), then compare with the paper-namespace constants the Lean proof reaches. `#print axioms` cannot see the difference:

```lean
namespace Paper
theorem lemA : 2 ≤ 3 := by decide
theorem lemB : 3 ≤ 4 := by decide
theorem thm1 : 2 ≤ 4 := le_trans lemA lemB   -- the paper's route: Lemma A, Lemma B
theorem thm1' : 2 ≤ 4 := by decide           -- same statement, another proof
end Paper

open Lean Elab Command in
elab "#route " id:ident : command => do
  let env ← getEnv
  let root ← liftCoreM <| realizeGlobalConstNoOverloadWithInfo id
  let pre := root.getPrefix
  let mut seen : NameSet := {}
  let mut todo : List Name := [root]
  for _ in [0:100000] do
    match todo with
    | [] => break
    | c :: rest =>
      todo := rest
      if let some ci := env.find? c then
        for d in ((ci.value? (allowOpaque := true)).map (·.getUsedConstants)).getD #[] do
          if pre.isPrefixOf d && d != root && !seen.contains d then
            seen := seen.insert d
            todo := d :: todo
  logInfo m!"{root} reaches: {seen.toList}"

#route Paper.thm1
#route Paper.thm1'
#print axioms Paper.thm1
#print axioms Paper.thm1'
```

Real output:

```text
Paper.thm1 reaches: [Paper.lemA, Paper.lemB]
Paper.thm1' reaches: []
'Paper.thm1' does not depend on any axioms
'Paper.thm1'' does not depend on any axioms
```

- `ConstantInfo.value?` returns `none` for a theorem unless `allowOpaque := true` (lab, 4.37.0-rc2: the first run printed empty routes for both).
- The walk follows only constants under the root's namespace prefix; map each cited external result to its Lean name (a mathlib lemma or a named-hypothesis `def`) and add it to the filter. Tactic-generated auxiliaries (`thm.proof_1`) share the prefix and are traversed.
- Report each difference as `-X` (the paper cites X, Lean never reaches it) or `+X` (Lean uses X, the paper's proof does not), and accept a difference only with a stated reason: a gap repaired, or a step meaningless in the chosen representation. Lean or mathlib lacking the needed theory is not such a reason in a faithful formalization: build it or keep the cited result as a hypothesis.
- Rerun after every cleanup round: golfing and `grind` replace routes silently.

## Packaging the claim

- Put the paper's statements, with their definitions, in a Challenge module reviewed line by line against the TeX by someone other than the writer, and check the proofs with `lake comparator` against it (`lean4`, trust and verification). Comparator certifies statement identity and allowed axioms, not the route.
- Label each Lean result with the paper's number in its docstring (`/-- Theorem 1.2 (thm:main). -/`) so route and status tables can be generated.
- Status vocabulary per numbered result: proved by the paper's route; proved by another route (state which); conditional on named hypotheses (list them); statement false (counterexample, checked in Lean); corrected misprint; not formalized. A README that says "formalized" for a result in the third class overclaims.
- Finish with the exit gates: `#print axioms` on every main theorem ⊆ the standard three, `#check @thm` read for binders, route differences each with a reason.
