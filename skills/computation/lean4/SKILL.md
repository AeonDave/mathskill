---
name: lean4
description: "Drive Lean 4 and mathlib as a tool: set up and pin a project, run the build loop, find lemma names, pick tactics, use the lean-lsp-mcp server, diagnose errors and timeouts, and gate a result on its axioms locally and in CI."
license: MIT
metadata:
  author: AeonDave
compatibility: "Lean 4, mathlib, elan, lake. Run on Lean 4.37.0-rc2, Lake 5.0.0, elan 4.5.0, mathlib v4.37.0-rc2 (2026-12); tactic names and Lake flags change between releases."
---

# Lean 4 as a tool

A green `lake build` means the files elaborated; it exits 0 with `sorry` in them. A result is proved only when the exact target builds in a pinned project and `#print axioms` on it lists a subset of `[propext, Classical.choice, Quot.sound]`. Whether the statement says what was meant is the business of `math-lean-formalization`.

## Triage by problem shape

| Shape | Call | What it yields, or where it stops | Load |
|---|---|---|---|
| New project, broken cache, mathlib bump, renamed lemma, slow import | `lake +leanprover-community/mathlib4:lean-toolchain new X math`, `lake exe cache get`, `lake build --no-build Mathlib`, deprecation hint | Mathlib oleans from the cache; a cache that silently fails shows up as `lake build` compiling `Mathlib.*` | project |
| Find the mathlib name for a fact | `exact?`, `rw?`, `simp?`, Loogle, LeanSearch, `#check @Name` | Real only after `#check` in the pinned project; a failed search proves no absence | workflow |
| Close a goal; `motive is not type correct`; instance or universe errors | Automation map (`omega`, `linarith`, `positivity`, `norm_num`, `grind`, `decide +kernel`), `subst`, `simpa only` | Kernel-checked term; `polyrith` is gone | workflow |
| Structure a long proof; see the real goal without an editor | `sorry` skeleton, `·` plus `show`, `trace_state` or a deliberate `done` under `lake env lean` | The goal Lean prints, never a reconstructed one | workflow |
| Refute a Lean statement | Prove `¬ P` in Lean (`push Not`, explicit witness, `decide`) | Refuted only when the negation typechecks; otherwise the witness is uncertified | workflow |
| New definition or structure; code headed for mathlib | Total function with junk values, `SetLike`/`FunLike` bundling, `@[ext]`/`@[simp]` API next to the definition | Proofs that use the API instead of unfolding | design |
| Agent working through MCP | lean-lsp-mcp: `lean_goal`, `lean_multi_attempt`, `lean_code_actions`, `lean_verify` | Screening and quick gates; the exit gates still need `lake build` and `#print axioms` | mcp |
| Deterministic timeout, slow `simp` or instance search | `#count_heartbeats in`, `set_option profiler true in`, `set_option trace.Meta.synthInstance true in` | Where the time goes, before raising `maxHeartbeats` | project |
| "Is it proved?"; a CI gate | `#print axioms`, `Lean.collectAxioms` gate, `lake check`, `lake comparator --paranoid` | Proof of the elaborated statement under the listed axioms and its own hypotheses | trust, project |

Siblings, optional: `math-lean-formalization` (statement fidelity, papers, what is formalized), `math-proof-solo` (informal proof when formal checking stalls), `math-dependency-map` (lemma graphs, blueprints), `sagemath` (witnesses, Gröbner coefficients, counterexamples before the formal proof).

## Trust flags

- `lake build`, `lake env lean`: exit 0 with `declaration uses sorry` warnings (lab). Gate on axioms, never on exit status or a grep for `sorry` (`project-and-toolchain.md`).
- `#print axioms thm` ⊆ `[propext, Classical.choice, Quot.sound]`: proved for the elaborated statement; `sorryAx` anywhere in the transitive closure: not proved; any other name: conditional on it. Hypotheses never appear there: read every binder of `#check @thm`.
- `native_decide` / `decide +native`: conditional on the compiler and every `@[implemented_by]`/`@[extern]` reached; shows `thm._native.native_decide.ax_1_1`; rejected by `lake check`, comparator and mathlib's linter. Upgrade: `decide +kernel`, `norm_num`, a structured proof.
- `decide`, `decide +kernel`, `omega`, `norm_num`, `ring`, `simp`, `grind` and the rest of the automation map: kernel-checked.
- `exact?`/`apply?`/`simp?`: the `Try this` line is a proof only once accepted in place. Loogle, LeanSearch, Lean Finder, premise search: heuristic retrieval over their own mathlib snapshot; upgrade with `#check`.
- `lean_verify` (lean-lsp-mcp): `#print axioms` on a scratch copy plus a regex scan of that one file, not its imports; a quick gate. `lean_minimal_hypotheses` skips instance binders; "load-bearing" may only mean the proof names the binder.
- Oracle tactics such as LeanSage `by sage` close goals with `sorry` in oracle mode (`trust-and-verification.md`).
- Local `notation`, `macro_rules`, instances and `set_option` change meaning without any axiom. Upgrade: `lake comparator` against a challenge written in a trusted environment.
- A counterexample found numerically or by `plausible` refutes nothing in Lean until `¬ P` compiles.
- Market skills drift: `lean_state_search` was removed from lean-lsp-mcp on 2026-09-22 (service discontinued, commit b962a8a); `push_neg` is deprecated for `push Not` and `count_heartbeats in` no longer parses (`#count_heartbeats in`) in mathlib v4.37.0-rc2 (lab).

## Load on demand

- Load [project-and-toolchain.md](references/project-and-toolchain.md) when creating, repairing, pinning or bumping a project, when imports or the cache are slow, on heartbeat timeouts, or when writing a CI gate.
- Load [proving-workflow.md](references/proving-workflow.md) when building a proof: the step loop, skeletons and real goal capture, lemma search, which tactic closes which goal, error remedies, refuting a statement.
- Load [library-design.md](references/library-design.md) when introducing definitions, structures or API lemmas, or preparing code to mathlib style.
- Load [lean-lsp-mcp.md](references/lean-lsp-mcp.md) when an agent works through the lean-lsp-mcp server: tool arguments, search and scratch-work ladders, what each result certifies, rate limits.
- Load [trust-and-verification.md](references/trust-and-verification.md) when deciding whether Lean code proves a claim, auditing axioms and hypotheses, or re-checking it with `leanchecker`, `lake check` or comparator.
