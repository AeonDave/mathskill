# Special functions as working objects

Runs on 2026-12-09: mpmath 1.3.0, SciPy 1.18.1, SymPy 1.14.0, python-flint 0.9.0 (Arb inside FLINT). Mathematica and Maple behaviour below is from their documentation, not run.

## Authority and citation

- Cite the [DLMF](https://dlmf.nist.gov/) at equation level (`DLMF 15.8.1`, permalink `https://dlmf.nist.gov/15.8.E1`) and record the version (1.2.8, released 2026-09-15, at the time of writing): equations get errata and clarifications (the 19.2(ii) complementary integrals were redefined in 1.1.10). Each chapter's §x.1 lists its notation, and most sections give the corresponding Abramowitz–Stegun number ("A&S Ref").
- A formula found by a CAS or in a table needs its region of validity and branch from the DLMF entry; then check it numerically at a point in each region where it is claimed (Arb, below).
- Families with large structured tables: the Askey scheme of hypergeometric orthogonal polynomials and q-analogues (definitions, orthogonality, three-term recurrences, generating functions, limit relations): Koekoek–Swarttouw, [arXiv:math/9602214](https://arxiv.org/abs/math/9602214), later a Springer book with Lesky; DLMF ch. 18.

## Conventions that change the answer

| Object | DLMF | Libraries | Pitfall |
|---|---|---|---|
| Complete/incomplete elliptic integrals | Modulus k: K(k), F(φ,k) ([§19.1](https://dlmf.nist.gov/19.1), [19.2](https://dlmf.nist.gov/19.2)) | Parameter m = k²: mpmath `ellipk(m)` (docstring: "the parameter m = k², not the modulus k"), SciPy `ellipk(m)`, SymPy `elliptic_k(m)`, Arb `acb.elliptic_k(m)`, Mathematica `EllipticK[m]` | Feeding k where m is expected is silent; K(k = 0.5) = 1.68575, K(m = 0.5) = 1.85407 |
| Jacobi elliptic functions | sn(z,k) with modulus k ([§22.1](https://dlmf.nist.gov/22.1)) | mpmath `ellipfun('sn', u, m)`, SciPy `ellipj(u, m)` use m | Same as above; also the nome q versus τ for theta functions ([§20.1](https://dlmf.nist.gov/20.1)) |
| Legendre on (−1,1) vs off it | Ferrers 𝖯^μ_ν(x) on the cut, P^μ_ν(z) off it ([§14.1](https://dlmf.nist.gov/14.1)) | mpmath `legenp(n, m, z, type=2)` (Ferrers) vs `type=3`; matching Mathematica `LegendreP[n,m,2,z]` / `[...,3,z]`; SciPy `lpmv` includes the Condon–Shortley phase | type 2 and 3 differ by a phase factor on (−1,1): at n = 1/2, m = 1, x = 0.3, type 2 gives −0.4718 and type 3 gives 0.4718i |
| Spherical harmonics | | SciPy ≥ 1.17 has only `sph_harm_y(n, m, theta, phi)` with theta polar; `sph_harm` was deprecated in 1.15 and removed in 1.17 ([SciPy 1.16 doc](https://docs.scipy.org/doc/scipy-1.16.0/reference/generated/scipy.special.sph_harm.html)) | `sph_harm(m, n, theta, phi)` took (order, degree, azimuthal, polar): port it as `sph_harm_y(n, m, phi, theta)`, not by renaming |
| ₂F₁ at c ∈ {0, −1, −2, …} | Use Olver's 𝐅 = F/Γ(c) ([15.2.2](https://dlmf.nist.gov/15.2.E2)) | mpmath `hyp2f1` returns `+inf`; Arb `hypgeom_2f1(..., regularized=True)` returns the finite value | A limit c → −m of F is infinite; identities written with F fail there |
| ₂F₁ on the cut z > 1 | Principal branch: cut [1, ∞), \|ph(1−z)\| ≤ π ([§15.2(i)](https://dlmf.nist.gov/15.2.i)) | mpmath and Arb return the limit from Im z < 0 at real z > 1 | The other side differs in sign of the imaginary part; state which side a formula uses |

```python
import mpmath as mp, flint, scipy.special as sc
# 1. Parameter m = k^2 (mpmath, SciPy, SymPy, Arb, Mathematica) vs modulus k (DLMF 19.2, Gradshteyn-Ryzhik)
k = 0.5
K_dlmf = mp.quad(lambda t: 1/mp.sqrt(1 - k**2*mp.sin(t)**2), [0, mp.pi/2])   # DLMF K(k)
assert abs(mp.ellipk(k**2) - K_dlmf) < 1e-14 and abs(mp.ellipk(k) - K_dlmf) > 0.1
assert abs(sc.ellipk(k**2) - K_dlmf) < 1e-14
# 2. On the cut z > 1, mpmath and Arb return the limit from Im z < 0 for 2F1
z = 3
below = mp.hyp2f1(1, 1, 2, mp.mpc(z, -1e-30)); above = mp.hyp2f1(1, 1, 2, mp.mpc(z, 1e-30))
assert abs(mp.hyp2f1(1, 1, 2, z) - below) < 1e-14 and abs(mp.hyp2f1(1, 1, 2, z) - above) > 1
arb = flint.acb(z).hypgeom_2f1(1, 1, 2)
assert arb.imag.upper() < 0                     # imaginary part -pi/3, rigorously enclosed
# 3. c = -1: unregularized 2F1 does not exist; the regularized one is finite
assert mp.isinf(mp.hyp2f1(1, 1, -1, 0.2))
r = flint.acb(0.2).hypgeom_2f1(1, 1, -1, regularized=True)
assert abs(complex(r.mid()) - 2*0.2**2/(1 - 0.2)**3) < 1e-14   # (a)_2 (b)_2/2! z^2 F(3,3;3;z)
```

Output: K(k=0.5) = 1.6857503548126; Arb ₂F₁(1,1;2;3) = [−0.23104906018665 ± 3.5e−15] + [−1.04719755119660 ± 4.7e−15]i; regularized value [0.15625 ± 1.6e−16].

## Rigorous versus heuristic evaluation

| Library | Guarantee | Coverage |
|---|---|---|
| Arb (FLINT `acb_hypgeom`, python-flint `acb`/`arb` methods) | Every output ball contains the value for every point of the input ball; an indeterminate output means a pole, a straddled branch cut, or too little precision ([FLINT docs](https://flintlib.org/doc/acb_hypgeom/index.html)) | pFq, confluent, erf/Fresnel, incomplete Γ and B, Ei/Si/Ci, Bessel, Airy, Coulomb, ₂F₁, Legendre, orthogonal polynomials, spherical harmonics, dilogarithm; elliptic integrals and functions, Carlson forms (`acb.elliptic_rf`, `elliptic_rj`), theta and modular functions (`acb.modular_j`, `modular_eta`, `modular_theta`) |
| mpmath | Arbitrary precision, no enclosure; precision is raised internally but cancellation can still be underestimated | Broadest coverage, including Meijer G, Lerch Φ, q-functions; no Mathieu functions (none in mpmath 1.3.0) |
| SciPy | Double precision, no error bound | Fast vectorized; `ellipkm1` near m = 1 |
| SymPy | Symbolic; `.evalf()` uses mpmath | Use for exact transformations, not decisive numerics |

Upgrade path for a decisive inequality or sign: evaluate in Arb at increasing precision until the ball excludes the threshold; for a function that Arb lacks, enclose an integral representation with validated quadrature (`math-rigorous-numerics`). Painlevé transcendents have no library evaluator with error bounds: enclose the ODE solution with a validated integrator from data at a point where an asymptotic expansion with explicit error is known.

## Hypergeometric machinery

- **Linear transformations** (Pfaff, Euler, z → 1−z, 1/z): [§15.8(i)–(ii)](https://dlmf.nist.gov/15.8.i). The z → 1−z and z → 1/z formulas have degenerate forms when c−a−b or a−b is an integer (logarithms appear); a CAS applying the generic formula there divides by Γ(0).
- **Kummer's 24 solutions** of the hypergeometric equation and the connection formulas between the three singular points: [§15.10(ii)](https://dlmf.nist.gov/15.10.ii). Express an unknown solution in a basis at the relevant singular point before matching constants.
- **Quadratic transformations** exist iff one of the parameter relations of [Table 15.8.1](https://dlmf.nist.gov/15.8.iii) holds (c = a−b+1, c = 2b, a+b+1 = 2c, ...); cubic ones in §15.8(v). Testing those relations first saves a search.
- **Contiguous relations**: any three functions F(a+k, b+l; c+m; z) are linearly related over Q(a,b,c,z) ([DLMF §15.5(ii)](https://dlmf.nist.gov/15.5.ii)); for sums, Zeilberger's algorithm finds the relation automatically (`symbolic-summation-and-integration.md`).
- **Closed-form evaluation at z = 1, −1, 1/2**: Gauss, Kummer, Dixon, Watson, Whipple, Saalschütz. A ₃F₂(1) outside the classical families usually has no Γ-product evaluation; prove a candidate by WZ.

## q-series, modular functions, orthogonal polynomials

- q-hypergeometric identities (q-binomial, q-Gauss, Rogers–Ramanujan type) have q-analogues of Gosper/Zeilberger (RISC's qZeil for Mathematica, [page](https://risc.jku.at/sw/qzeil/), doc-verified); an identity between two q-series already known to be modular forms of the same weight, level and character is proved by checking coefficients up to the Sturm bound; the bound does not establish modularity: route to `math-arithmetic-geometry`.
- Orthogonal polynomials: identify a family by its three-term recurrence and weight, then read normalizations from Koekoek–Swarttouw or DLMF ch. 18. Normalizations of the same family differ between physics texts, older tables and DLMF; compare one value and the leading coefficient before reusing a formula.
- Elliptic integrals: prefer Carlson's symmetric forms (R_F, R_D, R_J; [DLMF §19.16](https://dlmf.nist.gov/19.16)) for computation and for reduction of arbitrary elliptic integrals; Arb implements them with enclosures (`acb.elliptic_rf`, `elliptic_rj`).
