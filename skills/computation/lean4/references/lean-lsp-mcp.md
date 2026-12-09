# Agent tooling: lean-lsp-mcp

[lean-lsp-mcp](https://github.com/oOo0oOo/lean-lsp-mcp) (MIT; v0.33.0, commit 7932203, 2026-11-03) is an MCP server over `lake serve`. Names and arguments below come from its [tool docs](https://github.com/oOo0oOo/lean-lsp-mcp/blob/7932203d79db213852db215835bd79c943bb99b0/docs/tools.md) and `src/lean_lsp_mcp/tools/*.py` at that commit; doc- and source-verified, not run here. Run `lake build` before starting it.

| Tool (arguments) | Use it for | What it does not give |
|---|---|---|
| `lean_goal`, `lean_diagnostic_messages` | The step loop without re-running `lake env lean` per edit | — |
| `lean_multi_attempt(file_path, line, snippets, column?)` | Screen 3+ candidate tactics at one position: goal and diagnostics for each, file untouched. With `LEAN_REPL=true` (the `repl` package in the lakefile, `lake build repl`) and no `column`: REPL mode, documented as up to 5x faster | A tactic that "works" here counts only once written into the file and rebuilt |
| `lean_verify(file_path, theorem_name, scan_source=True)` | Quick gate: appends `#print axioms _root_.<name>` to a scratch copy; verdict `standard`, `incomplete` (`sorryAx`), `native` or `custom`; regex scan (needs `rg`) for `set_option debug.`, `unsafe`, `@[implemented_by`, `@[extern`, `opaque`, `local instance`/`notation`/`macro_rules`, `scoped` notation/instance, `@[csimp`, `import Lean.Elab`/`Lean.Meta` | Scans that file only, not imports; a plain (non-`local`) `macro_rules` or `notation` matches no pattern; hypotheses are not inspected. Not an exit gate: still `lake build` of the target module and `#print axioms` (`trust-and-verification.md`) |
| `lean_minimal_hypotheses(file_path, theorem_name, inactivity_timeout=60)` | Drop each explicit `(h : T)` binder in turn and re-elaborate: `removable`, or `load-bearing` with the errors it causes | Skips implicit and instance binders, so `[Fact p.Prime]` or a `[KeyLemma]` class is never tested; a proof that names `h` reports `load-bearing` even when the fact is mathematically redundant. One full elaboration per binder |
| `lean_local_search` | Confirm a declaration exists in the project and its dependencies (`rg` plus the server's symbol index) | An empty result means absence only when its `index` field says `consulted` |
| `lean_leansearch`, `lean_loogle`, `lean_leanfinder(query, num_results=5, version)`, `lean_hammer_premise(file_path, line, column)` | Retrieval by natural language, pattern, meaning (Lean Finder snapshots `v4.19.0`, `v4.24.0`, `v4.28.0`) or goal state (premise server) | Heuristic, over the service's mathlib snapshot: `#check` every hit |
| `lean_build(clean?, fetch_cache?)` | `lake build`, then restart the server | — |
| `lean_code_actions(file_path, line)` | Turn the `Try this` of `simp?`, `exact?`, `apply?` on that line into concrete edits (text plus range) | The agent still applies and rebuilds |
| `lean_run_code(code)` | Elaborate an independent snippet; with `LEAN_REPL=true` repeated calls with the same imports reuse the cached import environment | Says nothing about the live file's context |
| `lean_hover_info`, `lean_term_goal`, `lean_file_outline` | Type and docstring of a symbol, expected type of a term, declarations of a file | — |

Read `removable` as a finding: either the statement carries a hypothesis it does not need (state the stronger result) or the proof never touched what the informal argument needs (suspect a misformalized or vacuous statement; `math-lean-formalization`, statement fidelity).

Rate limits are client-side in `config.py` at that commit: Loogle 3 requests per 30 s, Lean Finder 10, premise search 6, LeanSearch 90 (docs/tools.md still says most tools 3 per 30 s). Avoid the Loogle limit with `--loogle-local` or `LEAN_LOOGLE_LOCAL=true`: Linux or macOS (WSL on Windows), a built mathlib project, and memory (the README measured about 13 GiB peak RSS for the first index, 7 GiB warm). `LEAN_LOOGLE_LOCAL_ONLY=true` refuses the remote fallback; `LOOGLE_URL` or `LEAN_HAMMER_URL` pointing at a self-hosted instance skips the limit.

`lean_state_search` is gone: removed on 2026-09-22 (commit b962a8a) because the LeanStateSearch service was discontinued. Skills written earlier still list it, among them [cameronfreer/lean4-skills](https://github.com/cameronfreer/lean4-skills) (MIT); `lean_hammer_premise` remains as the goal-state search.

## Ladders

Ordering adapted from cameronfreer/lean4-skills (MIT), checked against the tool docs above.

- Search: `lean_local_search` (exact or partial name, no limit) → `lean_leanfinder` (goal text or meaning) → `lean_leansearch` (natural language) → `lean_loogle` (type pattern `?a * ?b = ?b * ?a`, constants) → `lean_hammer_premise` at the goal position (premises to feed `simp only [...]`, `grind [...]` or `aesop`). Stop at the first hit that `#check` confirms in the project.
- Scratch work: the live file with `lean_goal`, `lean_multi_attempt`, `lean_diagnostic_messages` when the question depends on its context → `lean_run_code` for an isolated experiment → a temporary file outside the repository, checked with `lake env lean` from the project root. Never a scratch file in the repository root.
- Apply suggestions through `lean_code_actions` rather than retyping a `Try this` line by hand.

## How it changes the loop

- Screen, then commit: send the 3 to 6 tactics you would otherwise try one rebuild at a time (`simp`, `omega`, `nlinarith [sq_nonneg (a - b)]`, `exact?`, `grind`) to `lean_multi_attempt` at the failing line; write the winner into the file; read the next goal with `lean_goal`.
- Check names before using them: `lean_local_search` first (no rate limit, the project's own revision), remote search only when the name is unknown; `#check` whatever a remote index returns, since its snapshot is not your mathlib.
- Gate each finished lemma with `lean_verify` while working: `incomplete` or `native` sends it back at once. Before reporting, run the exit gates of `trust-and-verification.md` outside the server: `lake build` of the module, `#print axioms` on the final name, and a reading of every binder, since neither tool sees a hypothesis that carries the hard part.
- Run `lean_minimal_hypotheses` on every main theorem after it compiles: a `removable` hypothesis is either a generality gain or a fidelity alarm; then test the instance and implicit binders it skipped by hand (construct an instance, or derive `False` from them).
- Profile slow proofs with `lean_profile_proof` (per-line timings from `lean --profile` on an isolated copy) before raising `maxHeartbeats`.
- Treat the server as code execution: `lean_run_code`, `lean_build` and the attempts elaborate supplied Lean, which can run `#eval` and I/O; the README says so and the Docker image disables `lean_run_code` by default.
