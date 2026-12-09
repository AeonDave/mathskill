# Project and toolchain: setup, cache, bumps, imports, timeouts, CI gates

Runs: lab, Lean 4.37.0-rc2, Lake 5.0.0, elan 4.5.0, mathlib tag v4.37.0-rc2 (rev `0c200c9`), 2026-12. Project recipe: mathlib wiki [Using mathlib4 as a dependency](https://github.com/leanprover-community/mathlib4/wiki/Using-mathlib4-as-a-dependency). The CI-gate design follows Trail of Bits' [writing-lean-proofs](https://trailofbits.com/skills/writing-lean-proofs/) skill ("gate unproved obligations by asking the kernel, never by grepping"); wording and lab runs are ours.

## Toolchain and a new project

- elan picks the Lean version from `lean-toolchain` in the project root (`elan show`: `leanprover/lean4:v4.37.0-rc2 (overridden by '.../lean-toolchain')`). It must equal mathlib's: `diff lean-toolchain .lake/packages/mathlib/lean-toolchain` prints nothing in a healthy project.
- New project: `lake +leanprover-community/mathlib4:lean-toolchain new X math` (wiki) takes the toolchain mathlib master uses; plain `lake new X math` takes elan's default toolchain. Templates (`lake help new`): `math` is a library "with Mathlib standards for linting and workflows", `math-lax` a library with only the mathlib dependency.
- In Lake 5.0.0 `lake new X math` resolves the dependency at once: lab output `leanprover-community/mathlib: fetching revision 'v4.37.0-rc2'`, then a full clone that ran past 60 s. The requirement is pinned to the tag named after the toolchain (`rev = "v4.37.0-rc2"` in `lakefile.toml`). Follow with `lake exe cache get`.
- The `math` template's `[leanOptions]` (lab project): `relaxedAutoImplicit = false`, `weak.linter.mathlibStandardSet = true`, `pp.unicode.fun = true`, `maxSynthPendingDepth = 3`. Expect mathlib style-linter warnings and no auto-bound implicits; a snippet copied from elsewhere can fail for that reason alone.

## The cache, and when it silently does not apply

`lake exe cache get`, run from the project root, downloads prebuilt `.olean` files for mathlib and its upstream packages, never for your own modules (wiki). A rerun in the lab printed `No files to download` and `Already decompressed 9165 file(s)`, exit 0. It does not apply, without an error, when:

- `lean-toolchain` differs from mathlib's (the wiki requires the same toolchain);
- it is run from a subdirectory instead of the project root;
- the manifest moved (`lake update`, a changed `rev`) and the cache was not fetched again. `lake update` runs `cache get` through a hook (wiki); after any other change to the manifest run it yourself.

Symptom: `lake build` starts compiling `Mathlib.*` modules (hours on a laptop). Check before building: `lake build --no-build Mathlib` ("exit immediately if a build target is not up-to-date", `lake --help`) answered `All targets up-to-date (18353 jobs)`, exit 0, in the lab. A non-zero exit means fix the toolchain or cache first. `cache get --scope=REF` reads another commit's artifacts, which its help text says means trusting the artifacts produced at that commit.

## Updating mathlib, and renamed declarations

- Update recipe (wiki, run in sequence): copy mathlib's `lean-toolchain`, then `lake update`. Bare `lake update` moves every dependency to the newest commit its `inputRev` allows; without a `rev` that is mathlib master, with mass breakage. Prefer stepping through tags: set `rev = "v4.X.0"` and run `lake update mathlib`, fixing each step (wiki). `lake update` may rewrite `lean-toolchain`; `--keep-toolchain` prevents it.
- Commit `lean-toolchain` and `lake-manifest.json` (it fixes every dependency by git `rev`). Never bump in the same change as a proof check.
- A deprecated name still compiles and names its successor. Lab:

```text
warning: `Nat.not_bddAbove_setOf_prime` has been deprecated: Use `Nat.not_bddAbove_setOfPred_prime` instead
```

  Deprecated aliases are deleted later, after which only `unknown identifier` remains; stepping through tags keeps the hint visible. Once it is gone, search by statement shape (Loogle, `exact?`) or grep the source of the previous tag for the `@[deprecated] alias OldName := NewName` line.
- Tactics are renamed the same way: in v4.37.0-rc2 `push_neg` warns "deprecated. Prefer using `push Not`", and `count_heartbeats in` is a parse error (`unexpected identifier; expected command`), replaced by `#count_heartbeats in` (lab).
- `#find_home` (from the `importGraph` package) answers "which modules could this declaration live in" (lab: a list of 27 modules for `Nat.exists_infinite_primes`); it does not find renamed names. `#min_imports` suggests the minimal import set; in this version it emits modulized `public import` lines with a warning to add `module` (lab).

## The edit loop: `lake env lean` versus `lake build`

- `lake env lean F.lean` runs `lean` with `LEAN_PATH` set to the built packages (`lake help env`): it elaborates one file, writes no `.olean`, and exits 1 exactly when an error is reported. Imported project modules are read from their last build, so an edit in `A.lean` is invisible to `B.lean` until `lake build A`.
- `lake build` builds the default targets and their import graph; `lake build +Mod.Path` one module. The exit gate is `lake build` of the module containing the theorem, not a `lake env lean` of a scratch copy.
- A standalone `.lean` file is not a reproducible artifact: names and tactics change with every bump. Ship the repository with its two pin files and a root file that imports the module containing the main theorem, so `lake build` checks it.
- Import cost (lab, one-line `ring` example): `import Mathlib` 22.8 s wall, `import Mathlib.Tactic.Ring` 4.8 s. Targeted imports speed the loop about fivefold, but an "unknown identifier" under them is no evidence of absence: retry under `import Mathlib` before concluding (wiki).

## Heartbeats and profiling

- Default `maxHeartbeats` is 200000 (in thousands of internal heartbeats). Exceeding it gives `(deterministic) timeout at whnf, maximum number of heartbeats (N) has been reached` (lab).
- Measure first: `#count_heartbeats in theorem ...` printed `Used 128 heartbeats, which is less than the current maximum of 200000.` (lab, `Nat.Prime 1000003` by `norm_num`). `#count_heartbeats! n in` runs it n times (default 10) and reports min, max and spread; `guard_min_heartbeats n in` asserts a minimum.
- `set_option profiler true in` prints cumulative times per category (`norm_num`, `typeclass inference`, `type checking`, ...); per-declaration lines appear only above `profiler.threshold`, default 100 ms (lab). A large `typeclass inference` share means inspecting `set_option trace.Meta.synthInstance true in`, which prints the search tree (`[Meta.synthInstance.apply] ✅️ apply instInhabitedNat to Inhabited ℕ`).
- Then restructure (`simp only`, extracted lemmas, `decide +kernel`) before raising the limit with `set_option maxHeartbeats 400000 in` on one declaration (remedies in `proving-workflow.md`).

## CI gates

`sorry` is a warning: `lake build` and `lake env lean` exit 0 on a file whose only theorem is `by sorry` (lab). Grep for `sorry` is wrong both ways: it matches comments and docstrings, and it misses `theorem t : P := helper` when `helper` is a `sorry` in another file, a `native_decide`, a declared `axiom`, or an elaboration error turned into `sorryAx`. Ask the kernel instead. A gate file, kept out of the default target and importing the project:

```lean
open Lean Elab Command in
/-- Error unless each named declaration uses only the standard axioms. -/
elab "#assert_std_axioms " ids:ident+ : command => do
  let allowed := #[``propext, ``Classical.choice, ``Quot.sound]
  for id in ids do
    let n ← liftCoreM <| realizeGlobalConstNoOverloadWithInfo id
    let axs ← Lean.collectAxioms n
    let bad := axs.filter (fun a => !allowed.contains a)
    if bad.isEmpty then logInfo m!"{n}: ok {axs}"
    else logError m!"{n}: non-standard axioms {bad}"

theorem good (p : Prop) : p ∨ ¬p := Classical.em p
#assert_std_axioms good
```

Real run of the same command on four theorems (`holey := by sorry`, `nat` by `native_decide`, `uses_holey := holey`, whose text has no `sorry`):

```lean session
Demo.good: ok [propext, Classical.choice, Quot.sound]
Gate.lean:36:0: error: Demo.holey: non-standard axioms [sorryAx]
Gate.lean:36:0: error: Demo.nat: non-standard axioms [Demo.nat._native.native_decide.ax_1_1]
Gate.lean:36:0: error: Demo.uses_holey: non-standard axioms [sorryAx]
```

`lake env lean Gate.lean` then exits 1, so CI runs `lake build && lake env lean Gate.lean`. To cover a whole namespace, collect the names with `for (n, ci) in (← getEnv).constants.toList do if ns.isPrefixOf n && !n.isInternal then if let .thmInfo _ := ci then ...` and run the same check (lab: `checked 4 theorems under Demo`, same three errors). Widen `allowed` only deliberately and say so in the claim. For untrusted or AI-generated code add `lake check` or `lake comparator --paranoid` (`trust-and-verification.md`); during agent work `lean_verify` is the quick version (`lean-lsp-mcp.md`).
