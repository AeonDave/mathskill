# Knots and links: invariants, tables, slice and unknotting questions

## Invariant strength map
Escalate along this table; stop at the first invariant that separates or decides.

| Invariant | Detects (proved) | Fails on | Compute |
|---|---|---|---|
| Alexander Δ, signature, determinant | Bounds: 2g ≥ span Δ; \|σ\| ≤ 2g₄; Fox–Milnor condition for slice | Δ = 1 for the Conway knot K11n34 and the Kinoshita–Terasaka knot K11n42 (lab run) | SnapPy `Link.alexander_polynomial()`, `signature()`, `determinant()` |
| Jones V, HOMFLY, Kauffman | Whether V detects the unknot is open (re-check) | 5_1 and 10_132 share Jones and HOMFLY (lab run below); mutants share all three | SnapPy `jones_polynomial()`, Regina `jones()`, `homfly()`, Sage `homfly_polynomial()` |
| Khovanov Kh | Unknot: reduced Kh has rank 1 iff unknot ([Kronheimer–Mrowka 2010](https://arxiv.org/abs/1005.4346)); trefoils ([Baldwin–Sivek 2018](https://arxiv.org/abs/1801.07634)); figure-eight, reduced over Q ([Baldwin–Dowlin–Levine–Lidman–Sazdanovic 2020](https://arxiv.org/abs/2007.01269)); Rasmussen s bounds g₄ | Cost grows exponentially with crossings; for mutants go to HFK genus | Sage `Link.khovanov_polynomial()` (lab); khoca; KnotTheory` `Kh[L][q,t]` |
| Knot Floer HFK | Genus: HFK determines g ([Ozsváth–Szabó 2004](https://arxiv.org/abs/math/0311496)); fibered iff HFK in top Alexander grading has rank 1, for null-homologous K with irreducible complement ([Ni 2007](https://arxiv.org/abs/math/0607156)); τ, ε, ν bound g₄ and concordance | Conway and Kinoshita–Terasaka: both total rank 33 and volume 11.2191177254, genus 3 vs 2 (lab run) | SnapPy `Link.knot_floer_homology()` |
| Hyperbolic volume, isometry signature | Verified `isometry_signature(of_link=True)` is a complete invariant of a hyperbolic link | Volume alone: 9_42 and 10_132 have equal volume 4.0568602242, different signatures | `three-manifolds.md` |

Complexity: unknottedness is in NP (Hass–Lagarias–Pippenger, as cited by [Kuperberg 2011](https://arxiv.org/abs/1112.0845), who put knottedness in NP under GRH, needed only to find the certificate); knottedness and knot genus are in NP unconditionally ([Lackenby 2016](https://arxiv.org/abs/1604.00290)), so unknot recognition is in NP ∩ coNP. No polynomial algorithm is known (re-check). In practice Regina `Link.complement().isSolidTorus()` and HFK rank decide the unknot for table-sized diagrams.

## Computing (tools verified 2026-12-09 in the lab: SnapPy 3.3.2, Regina 7.4, Sage 10.10)
- `knot_floer_homology()` returns a dict: `seifert_genus`, `fibered`, `L_space_knot`, `tau`, `epsilon`, `nu`, `total_rank`, `ranks` keyed by (Alexander, Maslov). Default coefficients F₂ (`prime=2`). Real output: `5_1` gives `total_rank` 5, `L_space_knot` True, `tau` −2; `10_132` gives 11, False, −1; `K11n34` gives genus 3, τ = 0, ε = 0, not fibered.
- SnapPy Jones: since 3.0 the default variable is q with q² = t (skein q²V(L₋) − q⁻²V(L₊) = (q − q⁻¹)V(L₀)); `jones_polynomial(new_convention=False)` restores t. Regina `jones()` prints in x = t^{1/2} as well.
- Regina `Link.fromPD` rejects SnapPy's 0-based PD (`InvalidArgument: strand out of range`); add 1 to every label: `regina.Link.fromPD([tuple(x+1 for x in c) for c in L.PD_code()])`.
- Khovanov: Sage `khovanov_polynomial()` (exact) worked in the lab. khoca computes sl(2) Khovanov homology of links from a braid or PD code over Z, Q or F_p, plus sl(N) for bipartite knots ([README](https://github.com/LLewark/khoca), `pip install khoca`; doc-verified). KnotTheory` `Kh[L][q,t]` works over characteristic 0 with JavaKh-v2 by default ([Knot Atlas](https://katlas.org/wiki/Khovanov_Homology); Mathematica, doc-verified).

## KnotInfo and LinkInfo
- Data: the `database_knotinfo` package mirrors KnotInfo as pipe-separated CSV (`knotinfo_data_complete.csv`, 94 MB; `linkinfo_data_complete.csv`, 16 MB; version 2026.12.7) at `https://raw.githubusercontent.com/soehms/database_knotinfo/main/database_knotinfo/csv_data/`. Row 1 holds column keys, row 2 human-readable titles, then `0_1`, `3_1`, …; coverage ends at `13n_5110` (prime knots through 13 crossings). A byte-range request (`curl -r 0-2499999`) returns the 10-crossing block; parse with `csv.reader(..., delimiter='|')` and `csv.field_size_limit` raised. Inside Sage: `KnotInfo.K3_1.jones_polynomial()`.
- Labels: KnotInfo `11n_34`, SnapPy `K11n34` (Hoste–Thistlethwaite), and SnapPy also returns the alias `11_51` for the same knot. KnotInfo lists 165 ten-crossing knots: Rolfsen's table had the Perko pair as two entries, so older numbering above 10_161 can be off by one. Match by invariants, never by the number.
- Chirality: KnotInfo `3_1` has Jones t + t³ − t⁴, signature −2, τ = 1, s = 2 (the positive trefoil); SnapPy `Link('3_1')` has writhe −3 and signature +2, so it is the mirror. For 10_132 the two agree. Check `symmetry_type` (reversible, fully amphicheiral, negative amphicheiral, …) before transferring a chiral invariant.
- Unknown values appear as intervals: `unknotting_number` `[2,3]`. Columns worth knowing: `smooth_four_genus`, `topological_four_genus`, `rasmussen_invariant`, `ozsvath_szabo_tau_invariant`, `volume`, `fibered`, `l_space`, `khovanov_*`, `hfk_polynomial`.

## Tables and coverage
- Prime knots through 19 crossings: 352,152,252, tabulated and certified distinct by [Burton 2020 (SoCG, LIPIcs 164, 25)](https://drops.dagstuhl.de/entities/document/10.4230/LIPIcs.SoCG.2020.25), extending the 16-crossing tables. A knot "not in the tables" is a claim about ≥ 20 crossings.
- SnapPy `HTLinkExteriors`: knots up to 14 crossings (59,937 one-cusped entries in the lab) and links up to 14; with the optional `snappy_15_knots` module, knots up to 15 (253,293 at 15) ([censuses doc](https://snappy.computop.org/censuses.html)). `RibbonLinks` stores ribbon certificates.

## Slice, concordance, unknotting
- Obstructions: σ, Levine–Tristram signatures, Fox–Milnor (`fox_milnor_test()`), Casson–Gordon type HKL (`slice_obstruction_HKL([(p_max, [q_min, q_max])])` returns the first obstructing (p, q) or None), τ, ε, s. Each is one-sided.
- The Conway knot 11n34 is not slice ([Piccirillo 2018, Annals 2020](https://arxiv.org/abs/1808.02923)); it is topologically slice and a positive mutant of the slice Kinoshita–Terasaka knot, which completed the slice classification below 13 crossings. Lesson: when all concordance invariants vanish, look for a knot with the same 0-trace and compute s there.
- Unknotting number is not additive: u(7_1 # mirror 7_1) ≤ 5 < 6 ([Brittenham–Hermiller 2025, Thm 1.2](https://arxiv.org/abs/2506.24088)), settling Kirby problem 1.69(B). They report nine prime 10-crossing knots with unknown u; the KnotInfo CSV 2026.12.7 lists ten with `[2,3]`: 10_6, 10_11, 10_47, 10_51, 10_54, 10_61, 10_76, 10_77, 10_79, 10_100. Check the site before claiming any.
- The cosmetic crossing conjecture holds for alternating (more generally HF-thin) knots of genus ≠ 2 ([Hanselman 2019](https://arxiv.org/abs/1906.06773)); the surgery version is in `three-manifolds.md`.

## Runnable check (lab, about 4 s; needs SnapPy inside Sage)

```python
import snappy
K = snappy.Link('K11n34')                      # Conway knot (KnotInfo 11n_34)
hfk = K.knot_floer_homology()
assert (hfk['seifert_genus'], hfk['tau'], hfk['fibered']) == (3, 0, False)
assert snappy.Manifold('K11n34').fox_milnor_test()   # passes, yet the knot is not slice
assert snappy.Manifold('K11n34').slice_obstruction_HKL([(10, [0, 20])]) is None
A, B = snappy.Link('5_1'), snappy.Link('10_132')
assert A.jones_polynomial() == B.jones_polynomial()
a, b = A.knot_floer_homology(), B.knot_floer_homology()
assert (a['total_rank'], a['L_space_knot']) == (5, True)
assert (b['total_rank'], b['L_space_knot']) == (11, False)
```

Chirality check with the strings actually returned (KnotInfo CSV and SnapPy 3.3.2), standard library and SymPy only:

```python
import sympy as sp
t, q = sp.symbols('t q', positive=True)
knotinfo_3_1 = t + t**3 - t**4                       # KnotInfo jones_polynomial for 3_1
snappy_3_1 = -q**-8 + q**-6 + q**-2                  # snappy.Link('3_1').jones_polynomial()
as_t = sp.expand(snappy_3_1.subs(q, sp.sqrt(t)))     # SnapPy convention q^2 = t
assert as_t != knotinfo_3_1
assert sp.expand(as_t.subs(t, 1/t)) == knotinfo_3_1  # SnapPy's 3_1 is KnotInfo's mirror
ki_10_132 = -t**-7 + t**-6 - t**-5 + t**-4 + t**-2
sn_10_132 = -q**-14 + q**-12 - q**-10 + q**-8 + q**-4
assert sp.expand(sn_10_132.subs(q, sp.sqrt(t))) == ki_10_132   # same chirality here
```
