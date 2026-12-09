# Interchanging limits, sums, integrals, derivatives and suprema

Write the swap as an equation, name the measure space, then find the row below. The "most often missing" column is the hypothesis a draft proof usually forgets; the witness is the function that makes the swap fail without it.

## Decision table

| Swap | Theorem and exact hypotheses | Most often missing | Witness when it is missing |
|---|---|---|---|
| lim ∫ = ∫ lim, f_n ≥ 0 increasing | Monotone convergence: measurable, 0 ≤ f_n ↑ f a.e. No integrability needed (values in [0, ∞]) | Lower bound: for decreasing sequences MCT needs ∫ f_1 < ∞ | f_n = 1_{[n,∞)} ↓ 0 on ℝ, ∫ f_n = ∞ for all n |
| lim ∫ = ∫ lim, general | Dominated convergence: f_n → f a.e., \|f_n\| ≤ g a.e. for every n, g ∈ L¹ | A single g for all n (a bound depending on n is useless) | f_n = n·1_{(0,1/n)}: f_n → 0 everywhere, ∫ f_n = 1 |
| liminf ∫ vs ∫ liminf | Fatou: f_n ≥ 0 (or ≥ −h with h ∈ L¹) gives ∫ liminf f_n ≤ liminf ∫ f_n | The sign condition; Fatou gives only an inequality | −n·1_{(0,1/n)}: ∫ liminf = 0 > liminf ∫ = −1 |
| lim ∫ on a finite measure space without a majorant | Vitali: μ finite, f_n → f in measure (or a.e.), {f_n} uniformly integrable ⇔ f_n → f in L¹ | Uniform integrability; on infinite μ also tightness (∀ε ∃A, μ(A) < ∞, sup_n ∫_{Aᶜ}\|f_n\| < ε) | n·1_{(0,1/n)} on [0,1] is L¹-bounded, not UI; 1_{[0,n]}/n on ℝ is UI, not tight |
| ∫∫ dx dy = ∫∫ dy dx | Tonelli: f ≥ 0 measurable on a product of σ-finite spaces. Fubini: additionally ∫\|f\| d(μ×ν) < ∞, checked by Tonelli on \|f\| first | σ-finiteness (Tonelli) or absolute integrability (Fubini) | Counting measure on [0,1] × Lebesgue, f = 1_diagonal: iterated integrals 1 and 0. (x²−y²)/(x²+y²)² on (0,1)²: ±π/4 (run below) |
| Σ_m Σ_n = Σ_n Σ_m | Tonelli for counting measure: a_{mn} ≥ 0, or Σ\|a_{mn}\| < ∞ | Absolute summability | a_{m,m} = 1, a_{m,m+1} = −1: iterated sums 0 and 1 |
| d/dt ∫ F(t,x) dμ = ∫ ∂_t F dμ | F(t,·) ∈ L¹ near t₀, ∂_t F exists for t in a neighbourhood U for a.e. x, \|∂_t F(t,x)\| ≤ g(x) for all t ∈ U, g ∈ L¹ (mean value theorem) | Domination uniform in t on a neighbourhood, not at t₀ alone | ∫_0^∞ sin(tx)/x dx = (π/2)·sgn t: jump at 0, while ∫ cos(tx) dx diverges |
| lim_m lim_n = lim_n lim_m | Moore–Osgood: one limit is uniform in the other index and the other iterated limit exists pointwise; then both iterated and the double limit agree | Uniformity in one variable | a_{mn} = m/(m+n): iterated limits 0 and 1 |
| lim f_n' = (lim f_n)' | f_n' → g uniformly on an interval and f_n(x₀) converges; then f_n → f uniformly on bounded subintervals and f' = g | Uniform convergence of derivatives, not of f_n | f_n(x) = sin(n²x)/n → 0 uniformly, f_n'(0) = n |
| lim ∫ (Riemann) | Uniform convergence on a bounded interval | Bounded interval; on [0,∞) uniform is not enough | 1_{[0,n]}/n → 0 uniformly, integrals 1 |
| Uniform from pointwise | Dini: compact space, continuous f_n monotone in n, continuous limit | Compactness, continuity of the limit | x^n on [0,1): monotone, continuous limit 0, sup = 1 |
| Extract a convergent subsequence | Arzelà–Ascoli: compact domain, equicontinuous, pointwise bounded ⇒ relatively compact in C(K) | Equicontinuity; on noncompact domains only locally uniform convergence | sin(nx) on [0,π]: bounded, no uniformly convergent subsequence |
| sup_t ∫ vs ∫ sup_t; measurability of sup_t f_t | ∫ sup ≥ sup ∫ always (when measurable). For an uncountable family, sup_t f_t need not be measurable | Reduce to a countable dense set of t using continuity (or right-continuity) in t | f_t = 1_{\{t\}}, t ∈ N for a non-measurable N: sup over N is 1_N |

Two higher-level routes when no majorant is visible: split the domain where the mass can concentrate (near a singularity, near infinity) and apply DCT on each piece; or prove L^p-boundedness for some p > 1 on a finite measure space, which implies uniform integrability (de la Vallée-Poussin). If ∫\|f_n\| → ∫\|f\| < ∞ and f_n → f a.e., then f_n → f in L¹ (Scheffé; Brezis–Lieb gives the defect for 0 < p < ∞).

## Modes of convergence

On a finite measure space:

| From \ to | a.e. | in measure | L^p (1 ≤ p < ∞) | uniform |
|---|---|---|---|---|
| a.e. | | yes (Egorov: almost uniform) | iff UI of \|f_n\|^p (Vitali) | no |
| in measure | a subsequence (Riesz) | | iff UI of \|f_n\|^p | no |
| L^p | a subsequence only | yes (Chebyshev) | L^q for q ≤ p | no |
| uniform | yes | yes | yes | |

On an infinite measure space (ℝ with Lebesgue measure) the a.e. ⇒ in measure arrow fails (1_{[n,n+1]} → 0 everywhere, μ(\{f_n > 1/2\}) = 1), uniform ⇏ L^p (1_{[0,n]}/n in L¹), and L^p spaces are not nested (x^{−1} on [1,∞) is in L² not L¹; x^{−3/4} on (0,1) is in L¹ not L²). Egorov fails too. In measure ⇒ a.e. subsequence and L^p ⇒ in measure survive. The typewriter sequence (indicators of [k/2^j, (k+1)/2^j] enumerated) converges in L^p and in measure on [0,1] and at no point.

For random variables, the same table reads with "almost surely" and "in probability"; convergence in distribution sits below in probability and is owned by `math-probability-theory`.

## Formal versions (mathlib)

Lean 4 mathlib names checked by `#check` in the lab on 2026-12-09 (Lean 4.37.0-rc2). Their hypotheses are the precise version of the table:

| Name | What the signature demands |
|---|---|
| `MeasureTheory.tendsto_integral_of_dominated_convergence` | `bound`, `Integrable bound μ`, `∀ n, ∀ᵐ a ∂μ, ‖F n a‖ ≤ bound a`, a.e. pointwise limit, each `F n` `AEStronglyMeasurable` |
| `MeasureTheory.lintegral_iSup` | `∀ n, Measurable (f n)`, `Monotone f`, values in `ℝ≥0∞` |
| `MeasureTheory.lintegral_liminf_le` | Fatou for `ℝ≥0∞`-valued measurable functions |
| `MeasureTheory.tendsto_Lp_finite_of_tendstoInMeasure` | Vitali: `[IsFiniteMeasure μ]`, `1 ≤ p`, `p ≠ ⊤`, `UnifIntegrable f p μ`, `TendstoInMeasure`, `MemLp g p μ` |
| `MeasureTheory.integral_prod`, `MeasureTheory.lintegral_prod` | `[SFinite μ] [SFinite ν]` (s-finite, which includes σ-finite); `Integrable f (μ.prod ν)` for the signed version |
| `hasDerivAt_integral_of_dominated_loc_of_deriv_le` | a neighbourhood `s` of `x₀`, `∀ᵐ a, ∀ x ∈ s, ‖F' x a‖ ≤ bound a`, `Integrable bound μ`, `Integrable (F x₀) μ` |
| `BoundedContinuousFunction.arzela_ascoli` | `[CompactSpace α]`, values in a compact `s`, `Equicontinuous` |
| `Monotone.tendstoLocallyUniformly_of_forall_tendsto` | Dini: continuous `F i`, `Monotone F`, continuous limit; yields locally uniform convergence |

## Exact check of a Fubini failure

```python
from sympy import symbols, integrate, pi, simplify
x, y, r = symbols('x y r', positive=True)
f = (x**2 - y**2) / (x**2 + y**2)**2
dy_first = integrate(integrate(f, (y, 0, 1)), (x, 0, 1))
dx_first = integrate(integrate(f, (x, 0, 1)), (y, 0, 1))
assert simplify(dy_first - pi/4) == 0 and simplify(dx_first + pi/4) == 0
# Tonelli on |f| fails: |f| ~ |cos 2θ|/r² near 0, and the radial factor r·r^{-2} is not integrable
assert integrate(r * r**-2, (r, 0, 1)).is_infinite
```

A symbolic integrator returning two different iterated values is the signature of a missing absolute-integrability check, not a bug; the run takes about a second.
