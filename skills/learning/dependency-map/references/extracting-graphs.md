# Extracting a dependency graph from a paper, a blueprint or a Lean project

The output of every route below is a statement-level graph you then audit by reading. Convert it to the checker's JSON ([graph-format.md](graph-format.md)) and run `python script/check_map.py map.json` for the order, the gaps in the target's slice and cycle detection.

## From a paper's LaTeX source

1. Fetch the source: `curl -sL -o src.bin https://arxiv.org/e-print/2501.01234` (append `v2` for a version). A single-file submission arrives as a gzipped `.tex` (`gunzip -c src.bin > paper.tex`), a multi-file one as a gzipped tar (`tar xzf src.bin`); check with `file src.bin`. Observed 2026-12-09 on 1905.02167: `gzip compressed data, was "counterexample.tex"`, 5778 bytes.
2. Read the preamble for `\newtheorem` names: that paper uses `obs` and `claim`, not `lemma`, and has a `\ref` only inside a comment. An extractor that assumes standard names or keeps comments returns a wrong graph.
3. Extract: labels inside theorem-like environments are nodes; `\ref`, `\cref` (comma lists), `\eqref`, `\autoref` inside the proof are edges; `\cite[locator]{key}` becomes external support; words like "computer" or "numerical" flag a computational dependency. A proof headed `[Proof of Theorem~\ref{T}]` belongs to T, not to the preceding statement.
4. Read for implicit edges: "by the previous lemma", "as above", "standard", unnamed equations, and definitions whose choices (normalization, a constant) are fixed earlier. Add them by hand with the reason.
5. For each `\cite`, record the cited theorem number and check the hypotheses against the current use (`math-research-conduct`).

```python
# Extract a statement-level graph from LaTeX and rank candidate weak links.
import re
from graphlib import TopologicalSorter

TEX = r"""
\newtheorem{thm}{Theorem}\newtheorem{lem}[thm]{Lemma}\newtheorem{claim}{Claim}
\begin{thm}\label{T:main} The weight is at most $mB$. \end{thm}
\begin{lem}\label{L:bound} Every block has weight at most $B$. \end{lem}
\begin{proof} Standard; see \cite[Thm.~2]{Old}. \end{proof}
\begin{claim}\label{C:cover} A cover with $m$ blocks exists. \end{claim}
\begin{proof} By a computer search. % an earlier draft used \ref{L:junk}
\end{proof}
\begin{lem}\label{L:sum} Weights add over a cover. \end{lem}
\begin{proof} Immediate. \end{proof}
\begin{proof}[Proof of Theorem~\ref{T:main}] Combine \cref{L:bound,C:cover} and Lemma~\ref{L:sum}. \end{proof}
"""

def extract(tex):
    tex = re.sub(r"(?<!\\)%.*", "", tex)                                   # comments first
    envs = set(re.findall(r"\\newtheorem\*?\{(\w+)\}", tex)) | {"theorem", "lemma", "proposition", "corollary"}
    pat = re.compile(r"\\begin\{(%s|proof)\}(.*?)\\end\{\1\}" % "|".join(map(re.escape, envs)), re.S)
    refs = lambda s: {r.strip() for x in re.findall(r"\\(?:c|C|eq|auto)?ref\{([^}]*)\}", s) for r in x.split(",")}
    deps, support, last = {}, {}, None
    for env, body in pat.findall(tex):
        if env != "proof":
            m = re.search(r"\\label\{([^}]*)\}", body)
            last = m.group(1) if m else None
            if last:
                deps.setdefault(last, set())
            continue
        owner = last
        opt = re.match(r"\s*\[([^\]]*)\]", body)                           # [Proof of Theorem~\ref{T}]
        if opt and refs(opt.group(1)):
            owner, body = refs(opt.group(1)).pop(), body[opt.end():]
        if owner:
            deps.setdefault(owner, set()).update(refs(body))
            s = support.setdefault(owner, [])
            s += re.findall(r"\\cite[pt]?\*?(?:\[[^]]*\])?\{([^}]*)\}", body)
            if re.search(r"computer|numerical|we verified", body, re.I):
                s.append("COMPUTATION")
    return deps, support

deps, support = extract(TEX)
assert deps["T:main"] == {"L:bound", "C:cover", "L:sum"}                  # proof placed after the lemmas
assert deps["L:sum"] == set() and "L:junk" not in set().union(*deps.values())
assert list(TopologicalSorter(deps).static_order())[-1] == "T:main"

def downstream(node):
    users = {n for n, d in deps.items() if node in d}
    return users.union(*(downstream(u) for u in users))

# Every ancestor of the target is used jointly: rank by trust class, then by load.
trust = lambda n: 2 if "COMPUTATION" in support.get(n, []) else (1 if support.get(n) else 0)
ranked = sorted((n for n in deps if trust(n)), key=lambda n: (trust(n), len(downstream(n))), reverse=True)
assert ranked == ["C:cover", "L:bound"]
```

To feed the checker, replace characters outside `[A-Za-z0-9_-]` in labels (`T:main` becomes `T_main`), mark computational nodes `gap` until a certificate is attached, mark nodes with no internal edges `premise`, and give each edge the reason "cited in the proof" until you have read it. On this example the checker returned `"order": ["L_bound", "C_cover", "L_sum", "T_main"], "gaps": ["C_cover"]` with exit 0 (run 2026-12-09).

## From a Lean blueprint

[leanblueprint](https://github.com/PatrickMassot/leanblueprint) (README read 2026-12-09) keeps the graph in `blueprint/src/content.tex`:

- `\uses{l1, l2}` inside a statement means the labels are needed to *state* it; inside its proof, needed to *prove* it. For a logical audit take proof-level `\uses`; for a reading order take both.
- `\proves{label}` attaches a proof that does not immediately follow its statement; without it the proof's `\uses` go to the preceding node.
- `\lean{Decl.name}` links a node to declarations, `\leanok` claims the statement or proof is formalized, `\mathlibok` marks nodes already in mathlib, `\notready` marks nodes needing more blueprint work.
- The graph by default collects `definition`, `lemma`, `proposition`, `theorem`, `corollary`; the `thms=` option of the `blueprint` package changes the list, so read the preamble.
- `leanblueprint web` renders the graph; `leanblueprint checkdecls` (after `lake build`) checks that the `\lean` names exist. Neither checks proofs.

Extract with the LaTeX extractor above, adding `\\uses\{([^}]*)\}` as an edge pattern. Then verify each `\leanok` node: build, and run `#print axioms` on its `\lean` names; any `sorryAx` or extra axiom demotes the node to gap.

## From a Lean project

Smoke-tested 2026-12-09 in a Lean 4.37.0-rc2 + mathlib project (`lake env lean File.lean`, about 30 s with the mathlib cache):

```lean
import Mathlib
open Lean Elab Command in
elab "#direct_deps " id:ident : command => do
  let env ← getEnv
  let n ← liftCoreM <| realizeGlobalConstNoOverloadWithInfo id
  let some ci := env.find? n | throwError "unknown"
  let thms := ci.getUsedConstantsAsSet.toList.filter fun c =>
    match env.find? c with | some (.thmInfo _) => true | _ => false
  logInfo m!"{thms.length} theorem deps of {n}: {thms.take 8}"

theorem t (a b : ℕ) (h : a ∣ b) (hb : 0 < b) : a ≤ b := Nat.le_of_dvd hb h
#direct_deps t
#print axioms t
```

Output:

```text
1 theorem deps of t: [Nat.le_of_dvd]
't' depends on axioms: [propext]
```

- `getUsedConstantsAsSet` collects constants in the type and the proof term of one declaration: direct dependencies. Recurse over it for the closure (large for mathlib lemmas; restrict to your project's namespace). Filtering to `thmInfo` drops definitions, instances and recursors; keep them when auditing definitions.
- `#print axioms` is transitive and reports only axioms: it detects a `sorry` (`sorryAx`) or a custom `axiom` anywhere below, but does not name the lemma. Bisect with `#direct_deps` to find it. Trust semantics and the `native_decide` caveat are owned by `lean-formalization`.
- Module level: `lake exe graph` (from the `importGraph` package that mathlib requires) writes `import_graph.dot` by default; the format follows the extension (`.dot`, `.gexf`, `.html`, or any Graphviz format if Graphviz is installed). Useful flags (`lake exe graph --help`): `--to M` (upstream of M), `--from M` (downstream of M), `--exclude-meta`, `--mark-sorry`, `--show-transitive`, `--include-deps`. Observed: `lake exe graph --to Mathlib.Data.Nat.Prime.Basic --from Mathlib.Data.Nat.Prime.Defs out.dot` wrote a 4-line DOT file with the single edge `"Mathlib.Data.Nat.Prime.Defs" -> "Mathlib.Data.Nat.Prime.Basic"` in under 2 s (first run also builds the executable).

## Ranking weak links in a large graph

Compute the ancestor set of the target, attach a trust class to every node (entry point list), and sort by (trust class, number of target-ancestors that depend on the node, cost to check). Report the first three with the check that would upgrade each: a certificate for a computation, the matched hypothesis list for a citation, a proof or a reference for a "standard" step. A node outside the ancestor set cannot weaken the target, however dubious; say so rather than auditing it.
