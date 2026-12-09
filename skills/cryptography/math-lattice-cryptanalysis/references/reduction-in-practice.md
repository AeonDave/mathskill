# What a reduction run can establish

## Choose the guarantee

Use independent **rows**. For a rank-d basis B, use volume V=√det(BBᵀ); for square B this is |det B|. Keep the integer input: Gram–Schmidt precision affects decisions even when the stored basis is exact.

| Method | What to record / what not to infer |
|---|---|
| LLL | For classical (δ,η)=(3/4,1/2), the first length is at most 2^((d−1)/2) times λ₁. This is not exact SVP. Check size reduction and the Lovász inequalities with rational Gram–Schmidt data when the reduction *condition* matters. [NTL, exact LLL](https://libntl.org/doc/LLL.cpp.html) |
| Deep-LLL | Allows a vector to move past more than its neighbor. Do not transfer the classical polynomial-time guarantee to arbitrary deep insertion. NTL deprecates its `deep` option in favor of BKZ. [NTL, floating-point variants](https://libntl.org/doc/LLL.cpp.html) |
| BKZ-β | Full block reduction constrains shortest vectors in **projected blocks**; for β<d that is not global SVP. A tour limit, pruning or early termination need not certify even the full block condition. Sage distinguishes `proof=True` from faster partial fpLLL reduction. [Sage, BKZ](https://doc.sagemath.org/html/en/reference/matrices/sage/matrix/matrix_integer_dense.html) |
| Progressive BKZ | Increasing block sizes spend work on intermediate profiles. Two schedules with the same final β need not have the same success probability or cost. Record block sizes, tours per size and stopping condition. [Postlethwaite–Virdia, Alg. 2 and §4.1](https://eprint.iacr.org/2020/1308.pdf) |
| Sieving | Use it to obtain a list of short candidates or as a local SVP routine. A saturated finite list is not an exhaustive ball. Even G6K's exact-SVP *benchmark* asks for a previously determined target norm. Report peak list memory as well as time. [G6K experiments, §§5–6](https://github.com/fplll/g6k) |

**A reduced first row need not be shortest.** Rows (100,0), (49,87) satisfy size reduction (μ=0.49) and the δ=0.99 Lovász test (9970 ≥ 9900), yet the second has squared length 9970 < 10000. No software failure is needed.

## Estimate before comparing runtimes

Separate three lengths: the planted vector, a typical unrelated short vector and a projected basis vector. The Gaussian heuristic uses the radius of a d-ball of volume V. The GSA instead assumes a geometric progression for the Gram–Schmidt lengths. Neither detects a planted vector by itself. Use the same norm and volume **after** weighting throughout.

- Write the predicted first length as δ₀^d V^(1/d). δ₀ (root-Hermite factor) is not LLL's Lovász δ. The [estimator's `ReductionCost._delta`](https://raw.githubusercontent.com/malb/lattice-estimator/main/estimator/reduction.py) uses empirical values at small block sizes and, above 40, `(β (πβ)^(1/β)/(2πe))^(1/(2(β−1)))`. Examples (β → δ₀): 20 → 1.01420, 40 → 1.01295, 60 → 1.01145, 80 → 1.01026, 100 → 1.00926. These are model inputs, not worst-case factors.
- The [**2016 estimate**, §6.3](https://eprint.iacr.org/2015/1092.pdf) looks for a *projection* of the planted vector v in the last full block. Its criterion is ‖π(v)‖ ≲ ‖b*_(d−β+1)‖; under a random-direction and GSA model this becomes √(β/d)‖v‖ ≲ δ₀^(2β−d) V^(1/d). The cited §6.3 prints the exponent 2b−d−1, which Albrecht et al. (footnote 7) treat as an error; say which form a quoted β used. Comparing the full ‖v‖ to a predicted first-row length tests something else. Recovery of the lift is a further assumption. [Albrecht et al. (2017), eq. 2 and §4.3](https://eprint.iacr.org/2017/815.pdf)
- Near the crossover, do not round the predicted β into a pass/fail test. Earlier blocks can reveal a projection; the profile can have a non-GSA tail. Use a tour-dependent profile and a distribution for projected lengths. [Postlethwaite–Virdia (2020), §§3–5](https://eprint.iacr.org/2020/1308.pdf) compare simulated success curves with experiments. A small reduction in terminal β does not pay for an arbitrary number of extra tours.

**Core-SVP** charges one β-dimensional SVP call, suppressing the number of calls and lower-order costs ([Kyber analysis (2017), “Core-SVP hardness”](https://eprint.iacr.org/2017/634.pdf)). It is a comparison unit, not CPU seconds, gates or a proven lower bound. [Xia et al. (2024), §2 and two-step estimates](https://eprint.iacr.org/2024/067.pdf) distinguish progressive preprocessing and a final sieve; a dimension-based comparison can miss work *and* opportunities for early success. State cost convention, memory and success probability before comparing two quoted bit counts.

## Check the representation before increasing precision

For coordinate bounds Xᵢ of different sizes, equalizing their contribution by scaling each column in proportion to 1/Xᵢ changes the metric. Clear denominators exactly, retain the inverse map and check each original bound: a ball is not a box. Left unimodular operations preserve a row lattice; right column scaling generally does not.

For target t and row basis B, Kannan's embedding appends a zero column to B and the row (t,M), M>0. A vector (t−zB,M) has squared length ‖t−zB‖²+M². A returned vector with last coordinate 0 says nothing about distance to t. Normalize the sign, require last coordinate M and check the residual. Neither that check nor Babai nearest-plane proves *closest*. In fpylll `GSO.Mat.babai(t)` returns basis **coefficients**; `CVP.babai(B,t)` returns an ambient lattice **point**. [fpylll, GSO and CVP](https://fpylll.readthedocs.io/en/latest/modules.html)

| Need | Invocation and contract |
|---|---|
| Exact change of basis in Python | [python-flint `fmpz_mat.lll`](https://python-flint.readthedocs.io/en/latest/fmpz_mat.html), below. Default `gram='approx'`; exact integer output alone does not certify reducedness. |
| In-place reduction | [fpylll](https://fpylll.readthedocs.io/en/latest/modules.html): on an `IntegerMatrix` B, `LLL.reduction(B, method='proved')`. Save the input before the call. `LLL.is_reduced(B)` may return false at insufficient GSO precision. Recheck exact inequalities before labeling a counterexample. |
| Change reducer within Sage | On an integer matrix A, `R, U = A.LLL(transformation=True)`; check `U*A == R` and unimodularity. `A.BKZ(block_size=20, proof=True)` requires at least 20 rows. [Dense integer matrices](https://doc.sagemath.org/html/en/reference/matrices/sage/matrix/matrix_integer_dense.html) |
| Large coefficient bit lengths | `flatter -rhf 1.0219 basis.txt reduced.txt`, with bracketed whitespace-separated fplll rows, not comma-separated lists. The requested quality is *analogous* to LLL, not an LLL certificate. [flatter CLI](https://github.com/keeganryan/flatter) |
| Sieve benchmark | In the configured [G6K checkout](https://raw.githubusercontent.com/fplll/g6k/master/README.rst), `python full_sieve.py 50 --sieve hk3 --seed 23 --trials 2 --threads 1`. Report seed, trials and database settings; a timing on generated bases is not a challenge record. |
| C++ basis with transformation | For NTL `mat_ZZ B,U`, `NTL::LLL_FP(B,U,0.99)` overwrites B and returns rank, not the new basis. Check `U*old_B == B`; use NTL's exact LLL for an exact reduction contract. [NTL LLL signatures](https://libntl.org/doc/LLL.cpp.html) |

```python
from fractions import Fraction
from flint import fmpz_mat
B = fmpz_mat([[83, 1, 0], [82, 1, 0], [0, 0, 3]])
R, U = B.lll(transform=True)
assert R == U * B and abs(U.det()) == 1
assert R.hnf() == B.hnf()
dot = lambda a, b: sum(x * y for x, y in zip(a, b))
gs, mu = [], {}
for i, r in enumerate([[Fraction(int(v)) for v in r] for r in R.tolist()]):
    for j, g in enumerate(gs):
        mu[i, j] = dot(r, g) / dot(g, g)
    gs.append([a - sum(mu[i, j] * g[k] for j, g in enumerate(gs)) for k, a in enumerate(r)])
assert all(abs(v) <= Fraction(51, 100) for v in mu.values())      # size reduction, eta = 0.51
assert all(dot(gs[i], gs[i]) >= (Fraction(99, 100) - mu[i, i - 1]**2) * dot(gs[i - 1], gs[i - 1])
           for i in range(1, len(gs)))                            # Lovasz, delta = 0.99
print("same row lattice; volume", abs(B.det()))  # 3
```

The rational Gram–Schmidt loop tests the python-flint defaults (δ,η)=(0.99,0.51) exactly; it rejects the unreduced B. Without a reducer, `U*B == R` and det(U)=±1 are still an exact certificate check using ordinary integer arithmetic. Equal volumes alone would also accept two different index-2 sublattices of ℤ².

## Read challenge tables as witnesses

As of 2026-12-09 the [Darmstadt SVP leaderboard](https://www.latticechallenge.org/svp-challenge/) listed dimension 210, seed 0, displayed norm 3808 (Ding and Zhao). It ranks qualifying *short* vectors, not certified exact minima; recheck dimension, seed and the linked vector before comparing. The [LWE table](https://www.latticechallenge.org/lwe_challenge/challenge.php) shows as its latest submission a 2026-08-10 solution by Ding at n=100, α=0.005, error norm 5009.20; latest is not hardest. The table indexes **pairs** (n,α=σ/q); sorting only by dimension erases a difficulty parameter. Neither result times an attack on a standard.
