# Limit theorems with rates, deviations, concentration, extremes

## Normal approximation at a fixed n

- The iid CLT needs only finite nonzero variance and gives no number at any n. For triangular arrays use Lindeberg; given Feller's negligibility condition (max_k σ²_{n,k}/s²_n → 0), Lindeberg is also necessary. Infinite variance with regularly varying tails gives stable limits, not normal ones.
- Berry–Esseen, iid, E|X|³ < ∞: sup_x |F_n(x) − Φ(x)| ≤ C₀ ρ/(σ³√n), ρ = E|X − EX|³. Best published upper value **C₀ < 0.4748**, together with the structural bound 0.33554(β₃ + 0.415)/√n for standardized summands ([Shevtsova 2011, arXiv:1111.6554](https://arxiv.org/abs/1111.6554), abstract). Esseen's lower bound C₀ ≥ (√10 + 3)/(6√(2π)) ≈ 0.4097 shows the constant cannot go below 0.40. Re-check for a newer constant before quoting one as best.
- The 1/√n rate is sharp for lattice laws: Bernoulli sums have Kolmogorov distance of order 1/√n whatever the smoothing. The first Edgeworth term needs a non-lattice law; further terms need Cramér's condition limsup_{|t|→∞} |φ(t)| < 1. An Edgeworth expansion is asymptotic: it can produce negative densities and is never a finite-n bound; use it to estimate, and Berry–Esseen or Stein to certify.
- Stein's method gives explicit bounds under dependence. Local dependence ([Ross 2011, arXiv:1109.1880](https://arxiv.org/abs/1109.1880), Thm 3.5): mean-zero X_i with E X_i⁴ < ∞, σ² = Var(ΣX_i), W = ΣX_i/σ, dependency neighbourhoods of size ≤ D give
  d_W(W, Z) ≤ (D²/σ³) Σ E|X_i|³ + (√26 · D^{3/2}/(√π σ²)) (Σ E X_i⁴)^{1/2}.
  Convert with d_K(W, Z) ≤ (2/π)^{1/4} d_W(W, Z)^{1/2} (Ross Prop 1.2), which loses a square root: a Wasserstein rate n^{−1/2} becomes n^{−1/4} in Kolmogorov. For Kolmogorov at the right rate use exchangeable pairs (Ross Thm 3.28, needs |W − W'| bounded) or zero-bias couplings. Worked graph application: number of isolated vertices of G(n, p) (Ross Thm 3.17).
- Poisson approximation, Chen–Stein (Ross Thm 4.6, 4.7): independent indicators, λ = Σp_i: d_TV(W, Po(λ)) ≤ min{1, λ⁻¹} Σ p_i². With dependency neighbourhoods N_i (X_i independent of the X_j outside N_i): d_TV ≤ min{1, λ⁻¹}(Σ_i Σ_{j∈N_i} p_i p_j + Σ_i Σ_{j∈N_i∖{i}} E[X_i X_j]). The factor min{1, λ⁻¹} is what makes the bound useful for large λ; a naive coupling bound lacks it.

## Large and moderate deviations

| Setting | Theorem | Exact hypotheses | Output and pitfall |
|---|---|---|---|
| iid real sum, a > EX | Chernoff | none beyond E e^{θX} < ∞ for some θ > 0 | P(S_n/n ≥ a) ≤ exp(−nΛ*(a)) for **every** n |
| iid real, LDP | Cramér (Dembo–Zeitouni Thm 2.2.3) | none: holds even if Λ is infinite off 0 | Rate Λ* = Legendre transform of log-MGF; log-asymptotic only |
| iid in R^d | Cramér in R^d (DZ §2.2) | Λ finite near 0 for the full LDP | Weak LDP needs no assumption |
| Dependent, limit log-MGF Λ exists | Gärtner–Ellis (DZ Thm 2.3.6) | 0 interior to dom Λ; Λ lsc and essentially smooth | Without essential smoothness the lower bound holds only at exposed points; Λ* can be wrong otherwise |
| Empirical measure, iid on Polish space | Sanov (DZ Thm 6.2.10) | none | Rate H(ν‖μ) in the weak topology; push forward with the contraction principle |
| Exact prefactor | Bahadur–Rao (DZ Thm 3.7.4) | non-lattice; a in interior | P(S_n/n ≥ a) ~ e^{−nΛ*(a)}/(θ_a σ_a √(2πn)); lattice laws need a modified constant |
| √n ≪ x_n ≪ n | Moderate deviations | Λ finite near 0 | P(S_n − nμ ≥ x_n) = exp(−x_n²(1 + o(1))/(2nσ²)); Cramér-type relative error 1 + o(1) versus the normal tail only for x = o(n^{1/6}) in σ√n units |

Dembo–Zeitouni, *Large Deviations Techniques and Applications*, 2nd ed., Springer 1998: theorem numbers are from that edition. Heavy tails break the table: with a regularly varying or subexponential tail the MGF is infinite, Λ* ≡ 0 to the right of the mean, and P(S_n − nμ > x) ~ n P(X > x) in the large-deviation range (one big jump, Nagaev). A rate e^{−nI} quoted for Pareto increments is wrong.

## Concentration: pick by the information you have

| Information | Inequality and constant (tail P(f − Ef ≥ t)) | When it is the right one |
|---|---|---|
| Independent X_i ∈ [a_i, b_i], S = ΣX_i | Hoeffding: exp(−2t²/Σ(b_i − a_i)²) | Variance unknown or comparable to range² |
| Independent, X_i − EX_i ≤ M, v = ΣVar X_i | Bernstein: exp(−t²/(2(v + Mt/3))) | Variance ≪ range²: Gaussian regime for t ≲ v/M |
| Same | Bennett: exp(−(v/M²) h(Mt/v)), h(u) = (1+u)log(1+u) − u | Large t: Poisson-type decay t log t, beats Bernstein |
| Bernoulli/binomial tail | Chernoff–KL: exp(−n·KL(a‖p)) | Always at least as tight as the three above for binomials |
| f with bounded differences c_i, independent inputs | McDiarmid: exp(−2t²/Σc_i²) | Combinatorial functionals (chromatic number, longest increasing subsequence) |
| Martingale differences |D_k| ≤ c_k | Azuma–Hoeffding: exp(−t²/(2Σc_k²)) | Adapted exposure; Freedman's inequality when conditional variances are small |
| Product measure, convex 1-Lipschitz f on [0,1]^n | Talagrand convex distance: P(A)·P(d_T(X,A) ≥ t) ≤ e^{−t²/4}, hence P(\|f − Med f\| ≥ t) ≤ 4e^{−t²/4} | Dimension-free; **needs convexity** (or a certifiability structure); McDiarmid gives only √n scale for norms of random vectors |
| Standard Gaussian, f L-Lipschitz | Tsirelson–Ibragimov–Sudakov: exp(−t²/(2L²)) | Suprema of Gaussian processes: L = sup σ_t, independent of the index set size |
| μ satisfies LSI: Ent(f²) ≤ 2C E\|∇f\|² | Herbst: exp(−t²/(2CL²)) | Bakry–Émery: μ ∝ e^{−V} with ∇²V ⪰ κI gives C = 1/κ; Holley–Stroock: a bounded perturbation e^{−U} multiplies C by at most e^{osc U} |
| Only a Poincaré inequality | Exponential concentration exp(−ct/(L√C)) | Exponential and Laplace laws: Gaussian concentration is false |
| Transport T₂: W₂(ν,μ)² ≤ 2C H(ν‖μ) | Gaussian concentration that tensorizes dimension-free | LSI ⇒ T₂ ⇒ Poincaré (Otto–Villani 2000); T₁ ⇔ Gaussian concentration for all Lipschitz f (Bobkov–Götze 1999); dimension-free Gaussian concentration ⇔ T₂ (Gozlan 2009) |

Source for the inequalities and their proofs: Boucheron–Lugosi–Massart, *Concentration Inequalities*, OUP 2013 (Ch. 2 sums, Ch. 5–6 entropy method and LSI, Ch. 7 Talagrand, Ch. 8 transport). Matrix Bernstein and random matrices as tools: `math-linear-algebra`. Probabilistic-method uses (Janson, Kim–Vu, Local Lemma): `math-extremal-and-probabilistic-combinatorics`.

- Hoeffding applied to a rare Bernoulli event wastes the variance: for Bin(100, 0.1) at 20 it gives 0.135 against an exact 0.00198 (example below).
- Concentration around the mean versus the median differs by O(L): convert, do not mix.
- Lower tails of sums of nonnegative variables (Janson-type, P(S ≤ ES − t) ≤ exp(−t²/(2ΣE X_i²))) need no upper bound on X_i; upper tails of polynomials of independent variables can be far heavier (the infamous upper tail of subgraph counts).

## Extreme values

- Fisher–Tippett–Gnedenko: if (M_n − b_n)/a_n converges to a nondegenerate G, then G is a generalized extreme value law GEV_ξ (Gumbel ξ = 0, Fréchet ξ > 0, reversed Weibull ξ < 0). Existence of any limit is the hypothesis, not a conclusion. Fréchet domain iff the tail is regularly varying with index −1/ξ; Weibull domain iff the endpoint is finite with regular variation at it; Gumbel via von Mises functions.
- Discriminating example: Poisson and geometric maxima have **no** nondegenerate limit: for integer-valued X a limit needs P(X = n)/P(X ≥ n) → 0, which fails for both.
- Gaussian maxima converge to Gumbel at rate O(1/log n) with a_n = (2 log n)^{−1/2}, b_n = √(2 log n) − (log log n + log 4π)/(2√(2 log n)): the limit law is a poor finite-n approximation; compute Φ(x)^n exactly instead.
- Stationary dependent sequences: limits are GEV raised to the extremal index θ ∈ [0, 1] under Leadbetter's D(u_n) mixing condition; clusters of exceedances change return levels by the factor θ.
- `scipy.stats.genextreme` uses shape c = −ξ: `genextreme(0.5).support()` returns (−inf, 2.0), a finite upper endpoint (scipy 1.18.1, run 2026-12-09). Report ξ, not c.

## Exact tail versus the bound it is checked against

```python
from fractions import Fraction
from math import comb, exp, log, sqrt
from scipy.stats import norm, binom, poisson

n, p, k = 100, Fraction(1, 10), 20                  # P(Bin(100, 0.1) >= 20), mean 10, sd 3
exact = float(sum(comb(n, j) * p**j * (1 - p)**(n - j) for j in range(k, n + 1)))
q, a = 0.1, k / n
chernoff = exp(-n * (a * log(a / q) + (1 - a) * log((1 - a) / (1 - q))))   # KL bound, every n
t = k - n * q
hoeffding = exp(-2 * t**2 / n)
bernstein = exp(-t**2 / (2 * (n * q * (1 - q) + t / 3)))
clt = norm.sf((k - 0.5 - n * q) / sqrt(n * q * (1 - q)))                 # continuity-corrected
assert exact < chernoff < bernstein < hoeffding                          # proved bounds, tightest first
assert clt < exact / 2                  # the CLT approximation is not a bound: it undershoots 2.5x here

# Berry-Esseen with C0 < 0.4748: exact Kolmogorov distance for Bernoulli(0.1) sums
sig = sqrt(q * (1 - q)); rho = q * (1 - q) * (q**2 + (1 - q)**2)       # E|X - EX|^3
cdf = binom.cdf(range(n + 1), n, q)
z = lambda j: (j - n * q) / (sig * sqrt(n))
dist = max(max(abs(cdf[j] - norm.cdf(z(j))), abs((cdf[j - 1] if j else 0) - norm.cdf(z(j))))
           for j in range(n + 1))
assert dist <= 0.4748 * rho / (sig**3 * sqrt(n))                         # 0.0832 <= 0.1298

# Chen-Stein: d_TV(Bin(n, p), Po(np)) <= min(1, 1/lam) * sum p_i^2
lam = n * q
tv = 0.5 * sum(abs(binom.pmf(j, n, q) - poisson.pmf(j, lam)) for j in range(400))
assert tv <= min(1, 1 / lam) * n * q**2                                  # 0.0258 <= 0.1
```

Output values (exact 0.00197856, KL 0.0118, Bernstein 0.0174, Hoeffding 0.135, CLT 0.000771) from a run on 2026-12-09. Scale: the exact rational sum is fine to n ≈ 10⁵; beyond, use `binom.logsf` and treat it as floating-point evidence, or a bound.
