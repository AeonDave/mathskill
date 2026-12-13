# Ergodic theory and homogeneous dynamics

## Ergodic theorems: exact hypotheses

| Theorem | Hypotheses | Conclusion | Common misuse |
|---|---|---|---|
| von Neumann mean ergodic | Unitary (or contraction) U on a Hilbert space | (1/N)Σ Uⁿf → projection onto invariant vectors in L² norm | Read as pointwise |
| Birkhoff pointwise | T preserves a probability μ, f ∈ L¹(μ) | Averages converge μ-a.e. and in L¹ to E(f \| invariant σ-algebra); a constant for every f iff μ is ergodic | Applied to a specific point (π, √2, a chosen initial condition) or to a measure that is not invariant |
| Infinite invariant measure | Ergodic and σ-finite | [Averages of L¹ functions tend to zero a.e., Lenci–Munday p. 2](https://doi.org/10.1063/1.5036652) | Drop ergodicity and the identity on ℤ with counting measure preserves 1_{0} |
| Unique ergodicity | Continuous map on a compact metric space, unique invariant probability, continuous f | [Uniform convergence, Oxtoby theorem](https://www.mat.univie.ac.at/~bruin/SymDyn_ClassNotes2019.pdf#page=81) | Assumed without proof; irrational rotations and minimal translations on compact abelian groups qualify, typical hyperbolic systems do not |
| Kac lemma | Ergodic probability, μ(A) > 0 | Mean first return under μ conditioned on A equals 1/μ(A) | Applied to a non-ergodic measure |
| [Oseledets, Bochi Thm 1](https://www.mat.uc.cl/~jairo.bochi/docs/oseledets.pdf#page=1) | Invertible bimeasurable ergodic probability-preserving base, measurable GL(d,ℝ) cocycle, log⁺ norms of matrix and inverse integrable | Two-sided Lyapunov splitting a.e. | Does not imply positive exponents |

Physical statistics need an SRB or physical measure; a Birkhoff theorem for an arbitrary invariant measure (e.g. a Dirac mass on a periodic orbit) says nothing about Lebesgue-typical initial conditions.

## Mixing hierarchy and entropy

- For probability automorphisms, Bernoulli ⇒ K ⇒ mixing of all orders ⇒ mixing ⇒ weak mixing ⇒ ergodic. For the reverse from mixing to higher orders see the single-transformation condition below.
- Weak mixing ⇔ no nonconstant eigenfunctions ⇔ product with every ergodic system ergodic. For exponential decay check a spectral gap on a space containing the observables, or a quantitative coupling.
- Entropy: Kolmogorov–Sinai h_μ(T) is a measure-isomorphism invariant; topological entropy h_top is a conjugacy invariant; the variational principle gives h_top = sup over invariant probabilities of h_μ (compact metric space, continuous T). Measures attaining the sup (measures of maximal entropy) need not exist without expansiveness or similar.
- Ornstein: two Bernoulli shifts with equal entropy are isomorphic ([Adv. Math. 4 (1970) 337–352](https://doi.org/10.1016/0001-8708(70)90029-0)). Entropy is therefore a complete invariant within Bernoulli systems only; K-systems with equal entropy need not be isomorphic.
- Computing entropy rigorously: for a subshift of finite type, h_top = log of the Perron eigenvalue of the transition matrix (exact). For a smooth system, a proved lower bound comes from a horseshoe or covering-relation subshift (see [bifurcations-and-chaos.md](bifurcations-and-chaos.md)); upper bounds need a rigorous partition argument. Numerical Lyapunov exponents with Pesin's formula are heuristic on both counts.

## Repeated times in a mixing argument

The [2026 Rokhlin target](https://github.com/openai/math/blob/0a7d702ba75d/lean/ComparatorChallenges/Rokhlin.lean#L10-L34) starts with **one** invertible, bimeasurable, probability-preserving T mixing as |n| → ∞. For each fixed k ≥ 3 and fixed measurable sets it gives product limits as **every** successive gap tends to infinity. The product filter allows unequal growth and gives no rate. For bounded functions approximate by simple functions. For unordered integer times, pass through the finitely many orderings and shift the earliest time to zero.

- Keep bounded offsets together. Along 0,n,n+1,3n the limiting integral of the shifted product is μ(f₀) μ(f₁·(f₂∘T)) μ(f₃). Alternating bounded offsets can give different subsequential limits. For a fair binary Bernoulli shift and f₁ = f₂ the indicator of two successive heads, offsets 1 and 2 give 1/8 and 1/16.
- Test any proposed extension to several commuting transformations against [Ledrappier's three-dot system, de la Rue §1.2](https://arxiv.org/pdf/math/0603154#page=2). Under Haar measure on binary arrays satisfying (1+X+Y)x = 0 for the two shifts, the action is mixing. Raising the operator to 2ʲ in characteristic two keeps only the three corners. Their parity vanishes at arbitrarily large separation, even though each coordinate is fair.

### From correlations to averages

For bounded fixed fᵢ and integer polynomials pᵢ, suppose each pᵢ and each difference pᵢ−pⱼ (i ≠ j) is nonconstant. To get L² convergence of the averages of Πᵢ fᵢ(T^{pᵢ(n)}x) to Πᵢ μ(fᵢ), expand the squared norm over 1 ≤ n,m ≤ N. For any fixed gap D, only O_{p,D}(N) pairs have two times on the doubled list within D. Inside a row use the nonconstant differences. Across rows fix n and solve pⱼ(m) = pᵢ(n)+r for each |r| ≤ D. Bound these pairs trivially and apply the product limit uniformly on the rest after choosing D large. The first moment uses one row. No decay exponent is required.

For a concrete stress test, the cross collision n² = m(m+1) has no positive solution since consecutive squares straddle m(m+1), but n² and n²+1 always require grouping. In contrast the [pointwise manuscript, main theorem](https://github.com/openai/math/blob/0a7d702ba75d/preprints/Pointwise-Multiple-Ergodic-Averages-for-Mixing-Transformations-October-4-2026/build/sections/introduction.tex#L4-L34) claims a.e. convergence under mixing for the times n,2n,…,kn, with an exceptional set depending on the tuple. The second-moment argument alone gives no such conclusion.

### Standard map parameter traps

For Fₖ(x,y) = (x+y+k sin(2πx), y+k sin(2πx)) mod 1, the [area entropy and Lyapunov target](https://github.com/openai/math/blob/0a7d702ba75d/lean/ComparatorChallenges/StandardMapLyapunov.lean#L84-L105) gives positive area with positive largest exponent for all k ≥ k₀ for some k₀. The [Bernoulli target](https://github.com/openai/math/blob/0a7d702ba75d/lean/ComparatorChallenges/StandardMapComponents.lean#L85-L106) uses an iterate on pieces of a positive-area component. Neither quantifies over all of phase space. A simulation at a named k needs its own parameter check. In angle coordinates modulo 2π the kick parameter is 2πk. Translation by (1/2,0) conjugates k to −k.

Uniform hyperbolicity would be much stronger. For every integer l ≥ 1 take k = √(l²+1/4), y = 0 and choose x with sin(2πx) = l/k and cos(2πx) < 0. This is a fixed point on the torus. The derivative has determinant 1 and trace 2−π, strictly between −2 and 2. Thus linearly elliptic points persist along an unbounded parameter sequence. Linear ellipticity here certifies neither an island of positive area nor ergodicity.

## Homogeneous dynamics and number theory

| Statement | Input from dynamics | Strength | Source |
|---|---|---|---|
| Measure classification for unipotent flows: on G/Γ (G Lie, Γ lattice), every ergodic measure invariant under a unipotent subgroup (more generally a subgroup generated by unipotents) is algebraic (homogeneous); orbit closures are homogeneous | Ratner's theorems (1991) | Unconditional, ineffective in general; effective versions exist in restricted settings | [Ratner, Ann. of Math. 134 (1991) 545](https://doi.org/10.2307/2944357) |
| Oppenheim: an indefinite nondegenerate real quadratic form in n ≥ 3 variables, not proportional to a rational form, takes values on ℤⁿ \ {0} dense in ℝ | Orbit closures of SO(2,1) on SL₃(ℝ)/SL₃(ℤ) (Margulis 1987) | Density only | Margulis; quantitative counts: Dani–Margulis 1993, Eskin–Margulis–Mozes 1998 for rank ≥ 5 (as summarized in [Han, arXiv:1904.02377](https://arxiv.org/abs/1904.02377)); effective equidistribution with polynomial rate in rank-2 homogeneous spaces (rank of the group, not of the form; it gives the ternary case) in [Lindenstrauss–Mohammadi–Wang–Yang, arXiv:2503.21064](https://arxiv.org/abs/2503.21064) (2025) |
| Littlewood: liminf n‖nα‖‖nβ‖ = 0 for all real α, β | Measure rigidity for the diagonal group on SL₃(ℝ)/SL₃(ℤ) with positive entropy | Exceptional set has Hausdorff dimension 0; the conjecture itself is open | [Einsiedler–Katok–Lindenstrauss, Ann. of Math. 164 (2006) 513–560](https://doi.org/10.4007/annals.2006.164.513) |

- Diagonal (higher-rank) actions are rigid only under a positive-entropy hypothesis; the zero-entropy case is the obstruction to Littlewood and to Furstenberg's ×2 ×3 conjecture. A proof route that needs measure classification without entropy input is a known dead end.
- Ratner gives no rate; any count with an error term needs effective equidistribution (spectral gap, Margulis functions) and the exact rank/variable hypotheses of the cited result. Rank 3 and 4 quadratic forms behave differently from rank ≥ 5 in counting results.

## Multiple recurrence and the correspondence principle

- Furstenberg correspondence: a set E ⊆ ℤ with positive upper Banach density yields a measure-preserving system (X, μ, T) and A with μ(A) equal to the density and d*(E ∩ (E−n₁) ∩ … ∩ (E−n_k)) ≥ μ(A ∩ T^{−n₁}A ∩ … ∩ T^{−n_k}A). Multiple recurrence then gives Szemerédi's theorem; an inverse correspondence principle realizes every system and set by some E ⊆ ℕ ([arXiv:2407.19444](https://arxiv.org/abs/2407.19444), 2024), so dynamical counterexamples transfer back to sets of integers.
- What it yields: qualitative statements only (positive density ⇒ patterns). No bound on N(k, δ) comes out of compactness; quantitative bounds, polynomial patterns with explicit dependence, and primes (Green–Tao) belong to `math-additive-combinatorics`.
- Recurrence for zero-density sets (primes, polynomial images) needs transference or a specific structure theorem; the correspondence principle does not apply to density-zero sets.

## Möbius disjointness (Sarnak's conjecture)

- Statement: for every topological system (X, T) of zero topological entropy, every x ∈ X and f ∈ C(X), (1/N) Σ_{n≤N} μ(n) f(Tⁿx) → 0.
- Status (re-check): open in general. Proved for many classes (rotations, nilsystems, horocycle flows, many substitutions and interval exchanges); survey up to 2017: [Ferenczi–Kułaga-Przymus–Lemańczyk, arXiv:1710.04039](https://arxiv.org/abs/1710.04039). The logarithmically averaged version (Tao 2017) holds for a wide class of zero-entropy systems including all uniquely ergodic ones: Frantzikinakis–Host proved it first for Möbius and Liouville and then for strongly aperiodic multiplicative functions ([arXiv:1804.08556](https://arxiv.org/abs/1804.08556), using Tao–Teräväinen on odd-order Chowla); systems with almost countable spectrum in [arXiv:2511.04419](https://arxiv.org/abs/2511.04419) (2025).
- The logarithmic version does not imply the Cesàro version; cite which average a result uses. Sarnak's conjecture follows from Chowla's conjecture, which is also open in Cesàro form; route the multiplicative-function side to `math-analytic-number-theory`.
