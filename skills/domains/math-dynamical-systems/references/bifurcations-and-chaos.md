# Bifurcations, continuation and chaos

## Local bifurcations: what must be checked

A bifurcation claim is a list of conditions at a parameter value. Eigenvalue crossing alone is not enough; name each condition and show it holds (symbolically, or with interval arithmetic at an enclosed equilibrium).

| Type (flow unless stated) | Linear condition | Nondegeneracy | Transversality | Fails how |
|---|---|---|---|---|
| Saddle-node (fold) | Simple eigenvalue 0, right/left eigenvectors v, w | w·f_xx(v,v) ≠ 0 | w·f_μ ≠ 0 | Degenerate quadratic term: cusp (codim 2) |
| Andronov–Hopf | Simple pair ±iω₀, ω₀ > 0, no other eigenvalue on iℝ | First Lyapunov coefficient l₁(0) ≠ 0 | d Re λ/dμ ≠ 0 | l₁ = 0: Bautin (generalized Hopf), codim 2 |
| Pitchfork | Simple 0 | Cubic coefficient ≠ 0 | Mixed derivative ≠ 0 | Not generic without a Z₂ symmetry: a generic perturbation breaks it into a fold plus a disconnected branch |
| Period doubling (map) | Simple multiplier −1 | For x ↦ −x + a x² + b x³ (after centre reduction): a² + b ≠ 0 | d(multiplier)/dμ ≠ 0 | a² + b = 0: degenerate flip |
| Neimark–Sacker (map) | Simple pair e^{±iθ} | Cubic coefficient ≠ 0 | Modulus crosses 1 | Strong resonances e^{ikθ} = 1, k ≤ 4, excluded |

- Hopf: with l₁ < 0 the bifurcation is supercritical (stable cycle of radius ~√β); l₁ > 0 subcritical. The coordinate-free formula with eigenvector q, adjoint p (⟨p,q⟩ = 1), and B, C the second and third derivative forms is l₁ = (1/2ω₀) Re[⟨p,C(q,q,q̄)⟩ − 2⟨p,B(q,A⁻¹B(q,q̄))⟩ + ⟨p,B(q̄,(2iω₀I − A)⁻¹B(q,q))⟩]; for planar systems in standard form it reduces to (1/8ω₀)(P_uuu + P_uvv + Q_uuv + Q_vvv) plus quadratic cross terms ([Kuznetsov, Scholarpedia 1(10):1858](http://www.scholarpedia.org/article/Andronov-Hopf_bifurcation)). Only the sign of l₁ is scale-free; normalize q before comparing values.
- Period-doubling check: f∘f(x) = x − 2(a² + b)x³ + O(x⁴) for f(x) = −x + a x² + b x³ (SymPy run, 2026-12-09). Forgetting the a² term is the common error.
- Codimension-2 points (Bogdanov–Takens, cusp, Bautin, fold–Hopf, Hopf–Hopf) organize global phenomena (homoclinic orbits, tori). A two-parameter study that reports only folds and Hopfs missed them.

## Continuation software: calls and defaults

| Tool | Call | Detection | Trust |
|---|---|---|---|
| AUTO-07p (Fortran, Python CLUI; [GitHub](https://github.com/auto-07p/auto-07p), README still says "beta") | constants file: `IPS` problem type (`1` equilibria of ODEs with Hopf detection, `-1` fixed points of maps, `2` periodic orbits), `ICP` continuation parameters, `ILP=1` folds, `ISP` bifurcations; `run(e='ab', c='ab.1')` | `ISP=2` detects all special points; the manual warns that for periodic solutions `ISP=2` is to be used "with care" because Floquet multipliers can be inaccurate, and detection stops with a warning in `fort.9` when the trivial multiplier 1 is lost | Collocation (`NTST`, `NCOL`) without error bounds |
| BifurcationKit.jl ([docs](https://bifurcationkit.github.io/BifurcationKitDocs.jl/stable/)) | `prob = ODEBifProblem(F, u0, p0, 1)` (Getting Started page); `br = continuation(prob, PALC(), ContinuationPar(p_min=…, p_max=…, detect_bifurcation=3))`; points in `br.specialpoint`; `get_normal_form(br, ind_bif)` returns the Hopf object with l₁ | Eigenvalue λ counted unstable if `real(λ) > tol_stability`; `detect_bifurcation=2` gives only a crude location between steps, `=3` bisects (`n_inversion`, `max_bisection_steps`) | Floating point; rightmost eigenvalues only (`nev`), so large unstable spectra break detection |
| MatCont (MATLAB; Dhooge–Govaerts–Kuznetsov, [ACM SIGSAM Bull. 38 (2004)](https://doi.org/10.1145/980175.980184)) | GUI or command line | Computes normal-form coefficients, including l₁ at Hopf points (per the Scholarpedia article above) | Floating point |

None of these was run here (doc-verified, 2026-12-09). For a proof, replace continuation by validated continuation (radii-polynomial or Newton–Kantorovich along the branch) and check l₁ ≠ 0 by enclosing it: route to `math-rigorous-numerics`.

## Chaos: which criterion proves what

| Evidence | What it establishes |
|---|---|
| Positive largest Lyapunov exponent from a simulated orbit | Nothing rigorous: finite time, pseudo-orbit, possibly a long transient or a stable periodic window too thin to see |
| Period 3 for a continuous interval map (Li–Yorke; Sharkovskii order) | Periodic points of all periods and Li–Yorke scrambled sets; interval maps only |
| Covering relations between h-sets ([Zgliczyński–Gidea, JDE 202 (2004) 32–58](https://doi.org/10.1016/j.jde.2004.03.013)) | Symbolic dynamics: a semiconjugacy onto a subshift, hence topological entropy ≥ log of the spectral radius of the transition matrix; checkable with interval arithmetic in any dimension |
| Conley index computed from a rigorous outer enclosure ([Mischaikow–Mrozek, Lorenz equations, Math. Comp. 67 (1998)](https://doi.org/10.1090/S0025-5718-98-00945-4)) | Semiconjugacy to a shift on an isolating neighbourhood; robust to small enclosure errors |
| Shilnikov homoclinic orbit to a saddle-focus with unstable eigenvalue λ > 0 and stable pair −ρ ± iω, ρ < λ | Countably many horseshoes near the orbit; the inequality and the homoclinic orbit both need proof |
| Uniformly (or singular) hyperbolic attractor | Robust chaos, SRB measure; the strongest conclusion and the hardest to prove |

Templates for flows:

- Lorenz attractor at the classical parameters: Tucker proved that it exists and is a robust singular-hyperbolic attractor, answering Smale's 14th problem ([Tucker, Found. Comput. Math. 2 (2002) 53–117](https://doi.org/10.1007/s002080010018)). Method: rigorous integration of a Poincaré return map with cone-field estimates outside a neighbourhood of the origin, plus a normal-form analysis inside it where integration fails. Reuse this split when a flow passes near an equilibrium.
- Feigenbaum universality: Lanford proved existence of the period-doubling renormalization fixed point and its hyperbolicity with a computer-assisted proof ([Bull. AMS 6 (1982) 427–435](https://doi.org/10.1090/S0273-0979-1982-15008-X)). δ = 4.66920160910299067185… ([OEIS A006890](https://oeis.org/A006890)) is universal only within the class of unimodal maps with a quadratic critical point; a critical point of order d ≠ 2 gives a different constant.

## Runnable checks

Period-doubling cascade of the logistic map, with superstable parameters r_n solved by Newton. The ratios approach δ; this illustrates the constant, Lanford's theorem is what proves the limit.

```python
from mpmath import mp, mpf, findroot
mp.dps = 30
def g(r, n):                               # x = 1/2 on a cycle of period 2^n
    x = mpf(1)/2
    for _ in range(2**n):
        x = r*x*(1-x)
    return x - mpf(1)/2
R = [mpf(2), 1 + mp.sqrt(5)]               # r_0, r_1 exact
for n in range(2, 9):
    R.append(findroot(lambda r: g(r, n), R[-1] + (R[-1] - R[-2])/mpf("4.669")))
ratios = [(R[i] - R[i-1])/(R[i+1] - R[i]) for i in range(1, len(R)-1)]
print([mp.nstr(q, 8) for q in ratios])     # ... '4.6691572', '4.669191'
assert abs(ratios[-1] - mpf("4.66920160910299067185")) < 1e-3
```

Discriminating example against simulated chaos: the doubling map has Lyapunov exponent log 2 for Lebesgue-almost every x, yet every double-precision orbit lands on the fixed point 0.

```python
import random
from fractions import Fraction
random.seed(1)
for _ in range(1000):
    x = random.random()
    for _ in range(60):
        x = (2*x) % 1.0
    assert x == 0.0                       # binary floats lose one bit per step
x, orb = Fraction(1, 7), []
for _ in range(4):
    orb.append(x); x = (2*x) % 1
assert orb[3] == orb[0] and len(set(orb)) == 3   # exact arithmetic keeps the true period-3 orbit
```

How this scales: the cascade computation needs precision growing with 2^n iterations near the critical point; beyond n ≈ 12 use the renormalization operator instead of direct iteration. For maps where floats do not collapse so visibly (Hénon, Lorenz), the same defect is present but hidden: statistics need shadowing under proved hyperbolicity, or exact or interval arithmetic.
