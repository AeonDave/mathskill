# Databases: what a hit certifies, conventions, citing and submitting

Probed 2026-12-09. Query syntax and JSON endpoints for OEIS, LMFDB, arXiv, zbMATH and Semantic Scholar are in `math-research-conduct`, `source-check.md`; this file says what each database certifies and how its conventions bend a lookup. Service status changes: re-probe with `curl -sL -m 20 -o f -w '%{http_code}' URL` and check the payload, not only the status.

## What a hit means

| Database | Contents | What a match certifies | Convention pitfalls |
|---|---|---|---|
| [OEIS](https://oeis.org) | Over 400,000 integer sequences (Submit page, 2026), decimal expansions (`cons`), continued fractions (`cofr`), triangles (`tabl`, `tabf`) | Agreement with the displayed terms; formulas in an entry range from proved theorems to empirical observations by contributors | Offsets, signs, leading terms, row reading order; terms beyond DATA are in b-files |
| [LMFDB](https://www.lmfdb.org) | Elliptic curves, modular forms, L-functions, number fields, Galois groups, … | Completeness only within each collection's stated range; each field has its own reliability statement | Labels are LMFDB's (Cremona labels differ); isogeny-class vs curve labels |
| [DLMF](https://dlmf.nist.gov) | Special-function identities | Peer-edited formulas with references; version 1.2.8 dated 2026-09-15 on its front page | Cite equation permalinks; normalisations (e.g. of Legendre functions) differ from Mathematica/mpmath |
| [FindStat](https://www.findstat.org) | Combinatorial statistics `St…` and maps `Mp…` on collections (permutations, partitions, Dyck paths, graphs, …) | That your values agree with a recorded statistic, possibly after composing maps | Supply values on all objects of several sizes; FindStat also proposes compositions with maps, which are matches on the data given |
| [KnotInfo](https://knotinfo.org) / LinkInfo | Knot invariants up to 13 crossings (selector on its front page) | Tabulated invariants, each with its own source | Mirror and orientation conventions; names (Rolfsen vs DT) |
| [House of Graphs](https://houseofgraphs.org) | Interesting graphs (extremal, counterexamples) with invariants | That a graph with the given invariants is recorded; not completeness of a class | JavaScript front end; use the web search or downloads |
| [ATLAS of Finite Group Representations v3](https://brauer.maths.qmul.ac.uk/Atlas/v3/) | Generators, presentations, maximal subgroups, class representatives for about 716 groups with 5215 representations (front page) | Explicit matrices/permutations you can check in GAP (`AtlasRep`) | Standard generators are defined per group; check the word program conventions |
| [Calabi–Yau operator database v3](https://cydb.mathematik.uni-mainz.de/) | Fourth-order Calabi–Yau differential operators (AESZ list and successors) | That an operator with those invariants is listed | Search by AESZ number, local exponents (Riemann symbol), a pair of instanton numbers, degree or hash |
| [MZV data mine](https://arxiv.org/abs/0907.2557) | Proven reductions of MZVs (weight ≤ 22) and Euler sums (weight ≤ 12) | Proven reductions to explicit bases; data to weight 30 is evidence from modular arithmetic | Basis choices and sign conventions are on its conventions page |

## OEIS in depth

- **Keywords** ([definitions](https://oeis.org/eishelp2.html)): `nice` exceptionally nice; `core` important; `easy` terms easy to compute; `hard` next term not known and may be hard to find; `more` more terms needed; `fini` finite and `full` all terms given (DATA or b-file); `unkn` little known, an unsolved problem; `obsc` obscure; `uned` not edited; `probation` provisional, may be deleted; `dead` erroneous or duplicated; `nonn` all displayed terms are nonnegative, "it is not excluded that later terms become negative"; `base` base-dependent; `changed`/`new` set automatically.
  So `hard`/`more` tell you that extending the sequence is a contribution, `unkn` that a formula would be new to the OEIS (not necessarily to the literature), and `uned`/`probation` that the definition itself may be unreliable.
- **b-files**: `https://oeis.org/A000108/b000108.txt` returned 300 KB of `n a(n)` lines after `#` comments. Use them for held-out terms; their provenance (computed by whom, with what) is in the entry's LINKS line, and long b-files are not always independently verified.
- **Offsets**: JSON `offset` is a string: the first number is the index of the first term, the second the position of the first term with |a(n)| > 1 (Catalan 1, 1, 2, …: `"0,3"`). Shifted indexing is the most common false mismatch.
- **Signs and transforms**: search the absolute values, the sequence with leading terms dropped, first differences, and the sequence divided by an obvious factor (n!, 2ⁿ).
- **Superseeker** ([email servers page](https://oeis.org/ol.html)): an email server that, beyond lookup, "will also apply a large number of algorithms" to explain a sequence; send a message without subject containing a line `lookup 1 3 5 7 …`; one request per user per hour. Reply time and current operation are not stated: treat it as optional, and run your own guessers (`guessing-sequences.md`) first.
- **Formulas in entries** come with an author and date. A formula signed by a contributor without a reference or proof is an observation. Example: the Apéry numbers entry [A005259](https://oeis.org/A005259) carries a 2026 comment claiming a congruence conjectured by Z.-W. Sun "holds for all n"; read such comments as claims to verify.
- **API pacing and paging** (confirmed 2026-12-09). JSON: `https://oeis.org/search?q=1,1,2,3,5&fmt=json&start=0`; also `fmt=text`. The payload is a top-level JSON array. Default page size 10; `n=` raises it up to 100 (`n=200` returned 100). `robots.txt` sets `Crawl-Delay: 10` seconds (all user agents). Anonymous paging cap: `start` above 100 returns HTTP 403 ("Sign in to see search results past the first 100"); `start=100&n=100` still answers, so at most 200 results are reachable without an account. A query matching too many entries (e.g. `q=prime`) returns JSON `null` (HTTP 200, body `null`, 4 bytes). Term search matches the DATA line only; `#42` searches 42 as a word across all fields. No official rate-limit header is returned; respect the 10-second crawl delay.

## LMFDB coverage and reliability

Each collection has `…/Completeness` and `…/Reliability` pages; read both before using a negative search ("no curve with property X").
- Elliptic curves over Q ([completeness](https://www.lmfdb.org/EllipticCurve/Q/Completeness), 2026-12-09): all curves of conductor < 500,000, all with 7-smooth conductor, all of prime conductor ≤ 3·10⁸; in total 3,824,372 curves in 2,917,287 isogeny classes, conductor ≤ 299,996,953. "Not found with conductor 10⁶" is therefore no evidence of non-existence outside those families.
- Reliability ([page](https://www.lmfdb.org/EllipticCurve/Q/Reliability)): analytic rank rigorous for r_an ≤ 3 and N ≤ 500,000; a listed r_an = 4 only means r_an ∈ {2, 4}; heights, regulator, real period and special value are approximate with unguaranteed precision; analytic Sha is exact for rank 0 and rounded from approximations for positive rank (and equals the true order only under BSD).
- Searching by data (a_p values, L-function zeros, Hecke eigenvalues) is the LMFDB analogue of an OEIS lookup; match the normalisation (analytic vs arithmetic, s ↔ 1−s or k−s).

## LMFDB SQL access (MCP endpoint and Postgres mirror)

The paginated LMFDB REST API cannot join tables or compute aggregate statistics. Two read-only SQL interfaces give full SELECT access to the same underlying data.

**Remote MCP endpoint** ([github.com/AndrewVSutherland/lmfdb-mcp](https://github.com/AndrewVSutherland/lmfdb-mcp)): `https://mcp.lmfdb.org/mcp`, no authentication. Tools: `overview`, `list_tables`, `describe_table`, `search_knowls`, `sample_rows`, `run_sql` (argument key `sql`; `query` is rejected), `count_rows`, `table_stats`, `export_query` (returns a short-lived download URL). Row cap: 100,000 per query (the `limit` argument, default 100), and it truncates silently when the SQL has no LIMIT: the curves of conductor < 100 came back as 100 rows with `row_count` 100. Protocol: JSON-RPC `tools/call` over HTTP POST; require `Accept: application/json, text/event-stream`. Verified 2026-12-09:

```bash
curl -sL -X POST \
  -H 'Content-Type: application/json' \
  -H 'Accept: application/json, text/event-stream' \
  -d '{"jsonrpc":"2.0","id":1,"method":"tools/call","params":{"name":"run_sql","arguments":{"sql":"SELECT lmfdb_label, rank, torsion_structure FROM ec_curvedata WHERE conductor = 11 ORDER BY lmfdb_label LIMIT 5"}}}' \
  https://mcp.lmfdb.org/mcp
```

Returned 3 rows: `11.a1` (rank 0, torsion []), `11.a2` (rank 0, torsion [5]), `11.a3` (rank 0, torsion [5]). Server reported LMFDB 1.28.1.

**Public Postgres mirror** (credentials from the [lmfdb-mcp README](https://github.com/AndrewVSutherland/lmfdb-mcp#architecture)): host `devmirror.lmfdb.xyz`, port 5432, database `lmfdb`, user `lmfdb`, password `lmfdb`. Connect with `psql -h devmirror.lmfdb.xyz -U lmfdb lmfdb` or any Postgres client. The same 100,000-row cap applies when queried through the MCP server; direct psql has no stated cap.

**Trust note.** The mirror can lag the production LMFDB; record the query, table name and date with every result. Each collection's `Completeness` and `Reliability` pages govern what absence or a displayed value certifies (see the section above). No licence file exists in the MCP repository (checked 2026-12-09): use the endpoint, copy no code.

## Other resources by task

- **D-finite functions**: the Dynamic Dictionary of Mathematical Functions (DDMF, `ddmf.msr-inria.inria.fr`) gave no HTTP response on 2026-12-09. Generate the same information (ODE, series, asymptotics) with ore_algebra or gfun from the defining equation.
- **Constants**: OEIS `cons` entries are the most reliable digit lookup; the Plouffe/CECM ISC endpoints were unreachable on 2026-12-09 (details in `integer-relations-and-recognition.md`).
- **Literature search on a found object**: zbMATH Open (MSC-filtered, reviews) and arXiv full-text search via the endpoints in `source-check.md`; search the A-number, the LMFDB label and the operator's AESZ number as strings, since papers cite them.
- **Knot invariants in code**: Sage `from sage.knots.knotinfo import KnotInfo; KnotInfo.K4_1.determinant()` returned 5 (Sage 10.10); the standalone PyPI package `database_knotinfo` (version 2026.12.7) ships the tables.
- **FindStat API**: `https://www.findstat.org/api/StatisticsDatabase/St000001` returns JSON.

## Submitting or citing a new sequence or constant

1. Search first in all forms above (offsets, transforms, digits with and without the integer part, continued fraction); a miss in the OEIS is not a novelty claim for the mathematics, only for the database. Search the literature for the object's name found by the closest hit.
2. OEIS: you must sign in with a registered account to contribute ([Submit page](https://oeis.org/Submit.html)); a new entry receives an A-number and is edited before approval. Supply a precise definition with offset, enough terms (the `more` keyword asks for about three screen lines), a program, and references; mark conjectured formulas as conjectures.
3. Cite an entry as the OEIS Foundation's On-Line Encyclopedia of Integer Sequences with the A-number and access date; cite an LMFDB object by its label and the LMFDB release or access date; cite DLMF by equation permalink and version.
4. For a constant computed to many digits, publish the digits with the method, the precision, the independent cross-check (two methods or an Arb enclosure) and the count of digits verified; an OEIS `cons` entry is the natural home.
