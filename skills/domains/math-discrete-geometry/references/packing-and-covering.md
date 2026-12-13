# Packing and covering: density and kissing bounds, certificates, tilings

Tables quoted below are snapshots taken 2026-12-09; re-read the live tables before claiming a record.

## Where the answer is known

| Problem | Status | Proof type | Source |
|---|---|---|---|
| Densest packing, n = 3 (Kepler) | Face-centred cubic optimal | Computer-assisted (LP + interval arithmetic), then formal | Hales, [math/9811078](https://arxiv.org/abs/math/9811078); Flyspeck formal proof in HOL Light and Isabelle, [arXiv:1501.02155](https://arxiv.org/abs/1501.02155) |
| n = 8 | E8 optimal among all packings | Cohn–Elkies LP with a modular-form magic function | Viazovska, [arXiv:1603.04246](https://arxiv.org/abs/1603.04246), Annals 185 (2017) |
| n = 24 | Leech optimal; unique optimal periodic packing | Same method | Cohn–Kumar–Miller–Radchenko–Viazovska, [arXiv:1603.06518](https://arxiv.org/abs/1603.06518), Annals 185 (2017) |
| Lattice packings | Optimal lattices known for n ≤ 12 and n = 24 in the 2026 table: n = 9 by Dutour Sikirić–van Woerden (2025 preprint, [arXiv:2508.20719](https://arxiv.org/abs/2508.20719): 2,237,251,040 perfect lattices enumerated, Λ₉ optimal, γ₉ = 2), n = 10–12 by Géraud-Stewart–Naccache, *The Hermite constants in dimensions 10, 11 and 12* (IACR ePrint 2026/2825, seven papers, proved "under the attributed classification of perfect forms ... and the explicitly stated computational inputs"); neither is refereed | Lattice table, upper bound ratio 1 | [Cohn's packing table](https://cohn.mit.edu/sphere-packing), lattice section |
| Kissing number | Known only for n = 1, 2, 3, 4, 8, 24 | n = 3 Schütte–van der Waerden; n = 4 Musin (Annals 2008, [math/0309430](https://arxiv.org/abs/math/0309430)); 8, 24 LP bound (Levenshtein; Odlyzko–Sloane) | [Cohn's kissing table](https://cohn.mit.edu/kissing-numbers) |

Every other dimension is open. Cite the tables by their archived handles (packing: `https://dspace.mit.edu/handle/1721.1/153311`, kissing: `https://dspace.mit.edu/handle/1721.1/153312`), which also hold explicit coordinates.

## Upper bounds: LP and SDP

- Cohn–Elkies ([math/0110009](https://arxiv.org/abs/math/0110009), Annals 157 (2003)): an integrable continuous f on R^n with f̂ ≥ 0, f(0) = f̂(0) > 0 and f(x) ≤ 0 for |x| ≥ r bounds every packing's density by vol(B(r/2)) · f(0)/f̂(0). In 2003 these were the best bounds for n = 4 to 36. Search f as a radial polynomial times a Gaussian (Laguerre basis), impose the sign conditions at sample points, then prove them everywhere: the sampled LP solution is not a bound.
- Cohn–Elkies conjectured sharpness in dimensions 8 and 24 (proved 2016); elsewhere the gap to the best packing is the table's "Ratio" column (1.018 for n = 4 in 2026), and the routes past it add variables. Three-point bounds and beyond: Bachoc–Vallentin SDP for kissing numbers ([math/0608426](https://arxiv.org/abs/math/0608426), JAMS 2008); Leijenhorst–de Laat clustered low-rank SDP solver for three-point bounds in high precision ([arXiv:2202.12077](https://arxiv.org/abs/2202.12077), MPC 2024).
- Rigor: an SDP solver returns floating matrices. A bound is proved only after rounding to an exactly feasible rational (or interval-verified) certificate and checking the polynomial nonnegativity conditions exactly; `math-optimization` and `math-rigorous-numerics` own that step. Most upper bounds for n = 5–7 and 10–23 in the 2026 kissing table cite 2026 Zenodo preprints or GitHub repositories, one of them explicitly about denominator-bounded rational SDP certificates; read each repository's certificate before relying on a digit.

## Lower bounds: configurations

- Kissing numbers, 2026-12-09 snapshot (lower – upper): n = 5: 40–43; 6: 72–76; 7: 126–132; 9: 306–363; 10: 510–552; 11: 604–867; 12: 841–1354; 13: 1154–2063; 14: 1932–3172; 16: 4320–7314; 17: 5730; 18: 8358; 19: 12460; 20: 19448; 21: 31560.
- Recent lower-bound history, each a checkable configuration: Ganzhinov 510, 592, 1932 for n = 10, 11, 14 ([arXiv:2207.08266](https://arxiv.org/abs/2207.08266), LAA 2025); Cohn–Li 5730, 7654, 11692, 19448, 29768 for n = 17–21, the first beats of Leech's 1967 values ([arXiv:2411.04916](https://arxiv.org/abs/2411.04916)); AlphaEvolve 593 for n = 11 (2025, [arXiv:2506.13131](https://arxiv.org/abs/2506.13131), §B.11); the table now lists 604 for n = 11 (Bianchi–Kwon–Pappu–Zou 2026, [arXiv:2606.10402](https://arxiv.org/abs/2606.10402)), 841 for n = 12 (Takhanov–Assylbekov–Yun, [arXiv:2606.18984](https://arxiv.org/abs/2606.18984)), a numerical Riesz-energy construction whose coordinates sit in the repository `k-nic/841_in_12D` with no exact certificate in the paper, so a lower bound only once the coordinates are checked exactly, like the other entries; then 2026 repository or preprint entries for n = 18, 19, 21. AI search is now an active source of records: assume a value is stale.
- Certificate format (AlphaEvolve Lemma 1): integer points C ⊂ Z^n \ {0} with min_{x≠y} |x − y| ≥ max |x| give a kissing configuration {2x/|x|} of size |C|. Checking is exact integer arithmetic, O(|C|²n). The E8 roots, doubled:

```python
from itertools import combinations, product
pts = set()
for i, j in combinations(range(8), 2):
    for si, sj in product((2, -2), repeat=2):
        v = [0] * 8; v[i], v[j] = si, sj; pts.add(tuple(v))
for s in product((1, -1), repeat=8):
    if s.count(-1) % 2 == 0:
        pts.add(s)
pts = list(pts)
n2 = lambda v: sum(a * a for a in v)
d2 = min(n2([a - b for a, b in zip(u, v)]) for u, v in combinations(pts, 2))
assert len(pts) == 240 and d2 >= max(map(n2, pts)) == 8   # kissing number of E8 is at least 240
```

- Lattice versus periodic: the "#" column of Cohn's packing table (spheres per unit cell, omitted if 1) is above 1 for n = 10, 11, 13, 14, 18–23, 27–30 and 43–47 in the 2026 snapshot, so the best known packings there are not lattices. A lattice-only search (Voronoi's algorithm, perfect forms) competes there against a non-lattice record.
- High dimensions: Klartag (2025, [arXiv:2504.05042](https://arxiv.org/abs/2504.05042)) proves lattice packings of density ≥ c n² 2^{-n}, beating the previous C n log n 2^{-n} constructions; it is existential (a stochastically evolving ellipsoid), not an explicit lattice.

## Coverings

- Lattice covering: Schürmann–Vallentin ([math/0403272](https://arxiv.org/abs/math/0403272)) solve the lattice covering and packing-covering problems for d ≤ 5 algorithmically (Voronoi reduction theory + SDP), and found new best lattice coverings in d = 6, 7, 8; those are numerical with rigorous local-optimality proofs for some, not global optima.

## Translating a finite tile in the integer lattice

For a single nonempty F⊂Zᵈ, dovetail two exact-cover searches. For each n try both tests.

- **No tiling.** Impose `Σ_{f∈F} a_{x−f}=1` for x in the box [−n,n]ᵈ, with Boolean variables at **all** translates needed, including those outside the box. Infeasibility excludes a tiling. If every box is feasible, successive infinite subsequences stabilizing one translate at a time give a global solution.
- **Periodic tiling.** Impose the same equations on (Z/nZ)ᵈ. Check `|F|` divides nᵈ first. A solution lifts periodically. Any finite-index period subgroup contains nZᵈ for some n, so the search covers skew period lattices too. Preserve **multiplicities** when reducing F modulo n. An offset collision makes a periodic solution impossible since a used translate would cover some point twice. For F={0,2} modulo 2, deduplication creates a false tiling. Modulo 4 the complement {0,1} works.

The [September 2026 least-dimension declaration](https://github.com/openai/math/blob/0a7d702ba75d/lean/OAI/Geometry/PeriodicTiling/Counterexample.lean#L8-L33) gives termination in d=1,2. In d=3 it supplies an F for which both searches run forever. The failure concerns this pair of searches. Undecidability would require an additional argument. For a finite computation keep the full periodic bit vector or the local infeasibility certificate with its boundary variables.

## Other tilings

- Aperiodic monotiles: the "hat" polykite, a topological disk tiling only non-periodically, mixing reflected and unreflected copies (Smith–Myers–Kaplan–Goodman-Strauss, [arXiv:2303.10798](https://arxiv.org/abs/2303.10798), 2023); "Spectres", strictly chiral aperiodic monotiles that tile without reflections ([arXiv:2305.17743](https://arxiv.org/abs/2305.17743), Combinatorial Theory 4(2), 2024). The aperiodicity proofs are combinatorial (metatiles, substitution); a finite patch is not evidence of aperiodicity.
- Keller's conjecture (every tiling of R^n by unit cubes has two cubes sharing a full face) is now settled in every dimension: true for n = 7 by SAT (Brakensiek–Heule–Mackey–Narváez, [arXiv:1910.03740](https://arxiv.org/abs/1910.03740), 2020), while a faceshare-free tiling of R^8 exists. Trust chain from the paper (experiments and conclusion): clique of size 128 in Keller graphs G_{7,3}, G_{7,4}, G_{7,6}; CaDiCaL with DRAT logging; proofs trimmed by DRAT-trim and certified by the formally verified ACL2check; 224 GB of binary DRAT for s = 6 alone. The initial symmetry breaking (fixing the first vertices) is the one step not mechanically checked; Clune (CPP 2023) formalized the reduction from tilings to cliques. Reuse the pattern: encode, break symmetry with clauses a checker can verify, emit DRAT/LRAT, check with a verified checker (`math-computational-complexity` and `math-combinatorics` own SAT tooling).
