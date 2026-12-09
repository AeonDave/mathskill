# Proving workflow: loop, search, automation, failure remedies

Runs: Lean 4.37.0-rc2, mathlib tag v4.37.0-rc2, lab, 2026-12-09, `lake env lean File.lean` (about 20-45 s per file, mostly `import Mathlib`). Tactic sets change between mathlib releases: before relying on a tactic in another project, run it once there. The step discipline below follows the official Lean `lean-proof` skill ([leanprover/skills, lean-proof](https://github.com/leanprover/skills/blob/main/skills/lean-proof/SKILL.md), Apache-2.0); skeletons, focused goals and headless goal capture follow Trail of Bits' [writing-lean-proofs](https://trailofbits.com/skills/writing-lean-proofs/); the refutation verdicts follow [cameronfreer/lean4-skills](https://github.com/cameronfreer/lean4-skills) (MIT). Wording, lab runs and the additions are ours.

## The loop

- One tactic, then read the goal state Lean prints, never one reconstructed from the source. Headless, put `trace_state` where you need the goal or a deliberate `done` where the branch should close, and run `lake env lean File.lean`. Lab: `trace_state` printed `case left`, `n : ℕ`, `h : 0 < n`, `⊢ n ≠ 0`; a `done` after a `have` gave `error: unsolved goals` at the `done`, with the full context. Strip the probes once the proof works.
- Errors in order: parse, then elaboration/type, then tactic failures and unsolved goals, then linter warnings. Without a `done`, "unsolved goals" is reported at the `by` (or `=>`) that opened the block, not where the next tactic belongs; fix a later real error first. Stop adding tactics after the first error, since everything after it is checked against a guessed state.
- Attack the hardest case first. `sorry` the easy branches and the helper lemmas: dependent theorems still typecheck, and effort on easy cases is wasted if the hard one fails. Before finishing, `#print axioms` must show no `sorryAx` (`trust-and-verification.md`).
- Skeleton first, at both scales. Project: state the main theorem and every lemma it needs with `:= sorry` and make the file compile; each `sorry` is then an independent work unit. Proof: lay out the `have`/`suffices`/`calc` steps with `sorry` justifications, get the structure accepted, then fill one step at a time. Move the gap earlier: split `A = C` into `sorry`ed lemmas `A = B`, `B = C`, and test each statement on instances before proving it.
- Statements are the file's contract. Do not edit a given statement or signature to make a proof go through, and do not add an `axiom`: either changes what is proved. Stop and report the needed change instead.
- Once it works, shorten (merge `rw` steps, try `simp`/`omega`/`grind` on larger chunks): short proofs survive mathlib bumps better.

## Search: find the name, then confirm it

| Call | Input | Output | Real lab output |
|---|---|---|---|
| `exact?` | current goal | `Try this: exact ...` closing it from the library and context | `n + 0 = n` → `exact Nat.add_eq_left.mpr rfl` |
| `apply?` | goal | lemmas whose conclusion unifies, with new subgoals | `a + b = b + a` → `exact Nat.add_comm a b` |
| `rw?` | goal | a rewrite and the resulting goal | `a * (b + c) = ...` → `rw [Nat.left_distrib]` |
| `simp?` | goal | the `simp only [...]` call that worked | `(l ++ []).length = l.length` → `simp only [List.append_nil]` |
| `aesop?`, `grind?` variants | goal | the script found | not run here |

- A failed `exact?` means no single lemma closes the goal with the current hypotheses; it is no evidence the fact is missing from mathlib. Restate the goal in mathlib's normal form (`simp` first, then `exact?`) and retry.
- Loogle (`https://loogle.lean-lang.org/json?q=Real.sqrt, Real.log` answered `Found 23 declarations mentioning Real.log and Real.sqrt`, first hit `Real.log_sqrt`, 2026-12-09) searches by constants, name fragments in quotes, subterm patterns and `|- conclusion` patterns. LeanSearch (`POST https://leansearch.net/search`) takes natural language and answered with `NNReal.sqrt_sq`, `Real.sqrt_sq`. Query formats are in `math-research-conduct`. Moogle (`moogle.ai`) did not respond on 2026-12-09: do not plan around it.
- Every external hit comes from the index's mathlib revision. Names are renamed and deprecated often (`Nat.add_eq_left` above is a current name; older material uses others). Confirm with `#check @Name` in the pinned project before writing the proof around it; a deprecated alias compiles with a warning and disappears later (`project-and-toolchain.md`).
- Through an MCP server, `lean_multi_attempt` screens several tactics per position and `lean_local_search` confirms names without a rate limit (`lean-lsp-mcp.md`).
- Naming convention predicts names: `Real.sqrt_le_sqrt`, `Finset.card_le_univ`, `mul_le_mul_of_nonneg_left`; conclusion first, hypotheses as `_of_`. Guessing a name and checking it with `#check` is often faster than search.

## Automation map

All closed the lab test goal shown; each produces a kernel-checked proof term.

| Tactic | Closes | Typical failure cause | Lab test goal |
|---|---|---|---|
| `omega` | Linear arithmetic over ℕ, ℤ with `+`, `*` by constants, `/` and `%` by numerals, truncated `-` | Nonlinear terms, real numbers, opaque functions (treated as atoms only after generalizing) | `n < m → n + 1 ≤ m`; `n % 4 = 3 → n % 2 = 1` |
| `linarith` | Linear (in)equalities over ordered fields from hypotheses | Needs products of hypotheses; does not use `x^2 ≥ 0` unless given | `x < y, 0 < x ⊢ x / 2 < y` |
| `nlinarith` | Adds pairwise products of hypotheses, then `linarith`; pass hint terms | Degree > 2 without hints; silent failure as "linarith failed" | `x^2 = 4, 0 < x ⊢ x = 2` (`linarith` fails there) |
| `positivity` | `0 < e`, `0 ≤ e`, `e ≠ 0` by syntactic structure | Subtraction, or a factor whose sign needs a hypothesis it cannot see | `0 < x ⊢ 0 < x^3 + Real.exp x` |
| `norm_num` | Numeral arithmetic, `Nat.Prime n` for numerals, simp-normal goals | Variables in the goal beyond simp's reach | `Nat.Prime 1000003`; `(2:ℤ)^10 = 1024` |
| `ring` | Commutative (semi)ring identities | Division (use `field_simp` first), hypotheses (use `linear_combination`) | `(a+b)^2 = a^2 + 2ab + b^2` over ℚ |
| `field_simp` | Clears denominators given `≠ 0` facts | Missing nonzero hypothesis; leaves a `ring` goal | `x ≠ 0 ⊢ x / x + 1 = 2` with `; ring` |
| `linear_combination e` | Goal = linear combination of hypothesis equations, checked by `ring` | Wrong coefficients | `x - y = 0 ⊢ x^2 = y^2` with `(x + y) * h` |
| `polyrith` | — | Removed: "no longer available, as the external service it relied on has been shut down" (lab) | Find coefficients by Gröbner basis yourself (Sage/Singular), then `linear_combination` |
| `gcongr` | Monotonicity goals `f a ≤ f b` from `a ≤ b` | Side goals of positivity it cannot discharge | `a ≤ b ⊢ a*a ≤ b*b` over ℕ |
| `bound` | Inequalities by recursive monotonicity plus `positivity` | Needs the exact hypothesis shape | `0 ≤ x, x ≤ y ⊢ x^2 ≤ y^2` |
| `fun_prop` | `Continuous`, `Differentiable`, `Measurable` and similar of compositions | Function not tagged, or a side condition (division needs `≠ 0`) | `Continuous fun x => sin x * x^2 + 3` |
| `simp` | Rewriting with the simp set; simprocs evaluate literals (`simp only [Nat.reduceMul, Nat.reduceAdd]` closed `3 * 4 + 1 = 13`) | Loops, wrong normal form; prefer `simp only [...]` from `simp?` in final proofs | — |
| `aesop` | Propositional and structural goals by best-first search | Search explosion; needs rule annotations for domain lemmas | `p, q ⊢ p ∧ (q ∨ False)` |
| `grind` | Congruence closure, E-matching, linear arithmetic, case splits | Needs `@[grind]` lemmas for domain facts | `a = b, f b = 3 ⊢ f a = 3` |
| `decide` | Closed decidable goals by elaborator reduction | `maximum recursion depth` on moderate sizes (lab: `∀ n : Fin 2000, ...`) | `∀ n : ℕ, n < 3 → n*n < 9` |
| `decide +kernel` | Same, reduced once by the kernel | Well-founded recursion, `Eq.rec` in instances | `∀ n : Fin 2000, n*n % 4 ≠ 2` and `∑ range 200 = 19900` succeed where `decide` and `rfl` hit max recursion |

## Structuring

- Each new subgoal gets a focusing dot `·` and an indented block; never leave several goals active in sequence (mathlib's `multiGoal` linter). Open the block with `show <goal>`; if `show` would change the goal, the plan is wrong (use `change` only for a definitional restatement).
- `have h : P := by ...` for a named intermediate; `suffices h : P by ...` to reduce the goal; `calc` chains for (in)equality steps with a justification each; `obtain ⟨x, hx⟩ := h` to destructure.
- Extract any `have` used twice, or with a self-contained statement, into a top-level lemma. Lemmas are tested in isolation, searched by `exact?` and reused; long monolithic proofs are slow to elaborate and fragile.
- `set x := e with hx` names a subterm; `generalize hx : e = x` replaces it with a variable.

## Error remedies

- **`motive is not type correct`.** Real lab output for `rw [h]` with `h : n = m`, `v : Fin n`, goal `↑v < n`: `motive is not type correct: fun _a => ↑v < _a ... v has type Fin n but is expected to have type Fin _a`. Remedies in order: `subst h` or `cases h` when one side is a variable (closed the goal with `subst h; exact v.isLt`); `simp only [h]` or `conv` to rewrite only some occurrences (lab: `simp only [h]` rewrote without the error but left `↑v < m`, and `exact v.isLt` then fails on `n` versus `m`; `simpa only [h] using v.isLt` closed it); `rw (occs := .pos [k])`; generalize then instantiate: prove `∀ s, P s` for a fresh variable and finish with `convert this _ using 2`.
- **Typeclass failure.** `failed to synthesize instance HMul ℕ Prop ?m` means a parse or precedence error put a `Prop` where a number belongs; read the elaborated term. `set_option trace.Meta.synthInstance true in` shows the search. Diamonds (two instance paths giving defeq-but-not-syntactically-equal structures) show up as `rw` failing on a visibly identical term: try `convert` or `simp only` and `inferInstanceAs`.
- **Max recursion / deterministic timeout.** `decide` on large finite statements: switch to `decide +kernel`, or prove a lemma reducing to a computable `Bool` function and evaluate that. `set_option maxHeartbeats 400000 in theorem ...` raises the limit for one declaration (default 200000); a proof that needs a large increase usually wants restructuring or `simp only`; measure with `#count_heartbeats in` and the profiler first (`project-and-toolchain.md`). `set_option maxRecDepth N in` lifts the recursion limit.
- **`native_decide`.** Fast, but the proof then depends on a per-proof axiom and the compiler's correctness (`trust-and-verification.md`). Use it to locate the answer, then replace by `decide +kernel` or a structured proof before claiming a result. Mathlib's `DeprecatedSyntaxLinter` rejects `native_decide` and `decide +native` (`Mathlib/Tactic/Linter/DeprecatedSyntaxLinter.lean`, v4.37.0-rc2).

## Refuting a statement

Report a Lean statement refuted only when Lean typechecks its negation, kept next to the original declaration, which stays untouched. A witness that fails numerically or under `plausible` but has no Lean proof is uncertified; a search that found nothing is inconclusive. The verdict names follow cameronfreer/lean4-skills: `REFUTED`, `WITNESS_UNCERTIFIED`, `INCONCLUSIVE`. Lab, mathlib v4.37.0-rc2:

```lean
theorem not_two_pow_ge_sq : ¬ ∀ n : ℕ, 2 ^ n ≥ n ^ 2 := by
  push Not
  exact ⟨3, by norm_num⟩
#print axioms not_two_pow_ge_sq
```

Output: `'not_two_pow_ge_sq' depends on axioms: [propext, Classical.choice, Quot.sound]`. Under `push_neg` the same proof compiles with a deprecation warning. Compute the witness outside Lean when it is not small (`sagemath`), then close the instance by `decide +kernel` or `norm_num`.

## When the formal proof stalls

Hand over a stalled goal in a form the next session can replay: the smallest fragment that reproduces it with the pinned imports, the exact goal state and error copied from Lean, and the tactics and lemmas already tried with the reason each failed.

A missing piece of library (no notion of the object in mathlib) is a formalization project, not a tactic problem: check `math-lean-formalization` (formalization landscape) for an existing project, and estimate the dependency graph with a blueprint before writing code. When formal checking is unavailable, deliver the informal proof with its unresolved obligations listed instead (`math-proof-solo`).
