# Spaces and their geometry

Use this to choose the space a problem lives in, to check an embedding before relying on it, and to catch the infinite-dimensional failure that a finite-dimensional argument silently assumes. Textbook definitions are omitted; every row states where the claim stops.

## Space map: embeddings and where they break

Ω ⊂ ℝ^n bounded with Lipschitz boundary unless stated; p* = np/(n−p).

| Embedding | Holds when | Fails or stops | Upgrade or replacement |
|---|---|---|---|
| W^{k,p} ⊂ L^q | kp < n, q ≤ np/(n−kp) | Not compact at the critical q (scaling concentrates mass); on ℝ^n never compact (translation) | Rellich–Kondrachov: compact for q < critical. On ℝ^n use radial symmetry (Strauss, n ≥ 2, 2 < q < 2*) or concentration–compactness (P.-L. Lions) |
| W^{1,n} ⊂ L^∞ | Never for n ≥ 2: u = log log(e/\|x\|) on the unit ball is in W^{1,n} and unbounded | — | W^{1,n} ⊂ BMO and exponential integrability exp(c\|u\|^{n/(n−1)}) (Trudinger–Moser) |
| W^{k,p} ⊂ C^{m,γ} | kp > n; m = k − ⌊n/p⌋ − 1, γ = ⌊n/p⌋ + 1 − n/p if n/p ∉ ℤ | If n/p ∈ ℤ, γ is any number < 1, not 1 | Besov B^{n/p}_{p,1} ⊂ C (the L^∞ endpoint lives in Besov with third index 1) |
| W^{1,p} ⊂ L^{p*} sharp form | 1 ≤ p < n | — | Into the Lorentz space L^{p*,p} ⊊ L^{p*} (O'Neil, Peetre) |
| H^s = W^{s,2} = B^s_{2,2}; W^{s,p} = B^s_{p,p} | s > 0 not an integer for p ≠ 2 | For integer s and p ≠ 2, W^{k,p} ≠ B^k_{p,p} | Use the Besov/Triebel–Lizorkin scale, where W^{k,p} = F^k_{p,2}, 1 < p < ∞ |
| Trace W^{1,p}(Ω) → L^p(∂Ω) | 1 ≤ p < ∞ | Onto W^{1−1/p,p}(∂Ω) only for 1 < p; p = 1 traces fill L^1(∂Ω) (Gagliardo) | Do not assume a W^{1,1} trace has fractional regularity |
| L^∞ ⊂ BMO ⊂ L^p_loc | all p < ∞ | BMO ⊄ L^∞ (log\|x\|) | BMO = (H^1)* (Fefferman); VMO* = H^1 |

Harmonic-analytic proofs of these embeddings (Littlewood–Paley, interpolation) belong to `math-harmonic-analysis`; regularity consequences to `math-partial-differential-equations`.

## Separability, reflexivity, convexity

| Space | Separable | Reflexive | Notes |
|---|---|---|---|
| L^p, ℓ^p, W^{k,p}, 1 < p < ∞ | yes | yes | Uniformly convex (Clarkson); type min(p,2), cotype max(p,2) |
| L^1, ℓ^1 | yes | no | L^1[0,1] is not a dual space: its unit ball has no extreme points, which Krein–Milman plus Banach–Alaoglu forbids for a dual ball |
| c₀ | yes | no | Not a dual space (ball has no extreme points); contains no ℓ^p |
| L^∞, ℓ^∞, BMO, C^{0,α} | no | no | Little Hölder (closure of smooth functions) is separable |
| C(K), K compact metric | yes | no (K infinite) | Universal for separable spaces: every separable Banach space embeds isometrically in C[0,1] (Banach–Mazur) |
| Orlicz L^Φ | iff Φ ∈ Δ₂ | iff Φ and its complementary function are both Δ₂ | L log L is separable, not reflexive; its dual is exp L |
| Lorentz L^{p,q}, 1 < p < ∞ | iff q < ∞ | iff 1 < q < ∞ | Weak L^p = L^{p,∞} is a quasi-Banach space with an equivalent norm only for p > 1 |
| BV | no | no | Use the weak* topology from BV = (dual of a separable space) for compactness |

- Uniformly convex implies reflexive (Milman–Pettis). A space has an equivalent uniformly convex norm iff it is superreflexive (Enflo 1972, James). Reflexive is weaker: (⊕ ℓ^1_n)_{ℓ²} is reflexive with no uniformly convex renorming.
- James space J is separable, isometric to J** by a map that is not the canonical one, and has codimension 1 in J**: "isomorphic to the bidual" does not give reflexivity.
- Type and cotype: X is isomorphic to a Hilbert space iff it has type 2 and cotype 2 (Kwapień 1972). X has no type > 1 iff it contains the ℓ^1_n uniformly; no finite cotype iff it contains the ℓ^∞_n uniformly (Maurey–Pisier 1976). Use these to transfer Hilbert-space arguments: a proof that needs only type 2 runs in L^p, p ≥ 2.
- Dvoretzky: every infinite-dimensional Banach space contains ℓ^2_k with distortion 1+ε for every k. A finite-dimensional "Hilbert-like" witness therefore never distinguishes spaces; use a sequence of sections whose distortion grows.

## Bases, approximation, complementation

- Approximation property (AP): Enflo constructed a separable reflexive space without AP, hence without a Schauder basis ([Enflo, Acta Math. 130 (1973) 309–317](https://doi.org/10.1007/BF02392011)). B(H), H infinite-dimensional, fails AP ([Szankowski, Acta Math. 1981](https://doi.org/10.1007/BF02392870)). A compact operator into a space without AP need not be a norm limit of finite-rank operators: never approximate compacts by finite rank without checking AP of the target (Hilbert spaces, L^p, C(K) have it).
- Bases that exist: Haar system in L^p, 1 ≤ p < ∞ (unconditional only for 1 < p < ∞); Faber–Schauder system in C[0,1]. L^1[0,1] and C[0,1] embed in no space with an unconditional basis (they have none). Fourier series are not a basis of L^1 or C(𝕋).
- Gowers–Maurey constructed a space with no unconditional basic sequence ([arXiv:math/9205204](https://arxiv.org/abs/math/9205204), JAMS 1993); it is hereditarily indecomposable (HI): no closed subspace splits as a direct sum of two infinite-dimensional closed subspaces, and every operator on the complex HI space is λI + strictly singular, so the space is isomorphic to no proper subspace. Argyros–Haydon built an HI L^∞-space with dual ℓ^1 on which every operator is λI + K, K compact ([arXiv:0903.3921](https://arxiv.org/abs/0903.3921), Acta Math. 2011); every operator there has an invariant subspace.
- Gowers' dichotomy: every infinite-dimensional Banach space contains an HI subspace or a subspace with an unconditional basis. Use it to split a structural question into two cases.
- Complementation: every closed subspace is complemented iff the space is isomorphic to a Hilbert space (Lindenstrauss–Tzafriri 1971). c₀ is not complemented in ℓ^∞ (Phillips 1940) but is complemented, with constant 2, in every separable superspace (Sobczyk). Every infinite-dimensional complemented subspace of ℓ^p (1 ≤ p < ∞) or c₀ is isomorphic to the whole space (Pełczyński). A bounded projection onto a closed subspace is the first thing to verify before writing "X = Y ⊕ Z".

## Infinite-dimensional failures to test against

| Plausible step | Witness that kills it |
|---|---|
| Closed and bounded, so compact | Unit ball of ℓ²: (e_n) has no convergent subsequence (Riesz: the ball is compact iff dim < ∞) |
| Weakly convergent, so norm convergent | e_n → 0 weakly in ℓ², ‖e_n‖ = 1. In ℓ^1 the converse holds for sequences (Schur) but the weak and norm topologies still differ |
| Weak limit of unit vectors is a unit vector | e_n ⇀ 0; the weak closure of the unit sphere is the closed ball |
| Weak topology is metrizable, so sequences suffice | Never on an infinite-dimensional space; on bounded sets of a separable dual the weak* topology is metrizable; Eberlein–Šmulian restores sequences for weak compactness |
| A weak limit is a norm limit of something | Mazur: convex combinations of the tail converge in norm; use this to pass from weak to strong in variational proofs |
| A dense subspace has the same dual behaviour | Unbounded linear functionals exist on every infinite-dimensional normed space (with choice); continuity must be proved |
| A bounded linear bijection between normed spaces has bounded inverse | Requires completeness of both (open mapping); the identity (C[0,1], ‖·‖_∞) → (C[0,1], ‖·‖_1) is a bounded bijection with unbounded inverse, the target being incomplete |

## Duality pitfalls

- (L^∞(μ))* is ba(μ), the bounded finitely additive measures absolutely continuous with respect to μ; L^1 is a proper subspace. (ℓ^∞)* contains Banach limits and ultrafilter limits that need choice: in ZF the Hahn–Banach theorem already yields a non-Lebesgue-measurable set (Foreman–Wehrung 1991, Fund. Math. 138), so no explicit element of (ℓ^∞)* \ ℓ^1 can be written down.
- C(K)* for K compact Hausdorff is the space of regular signed (or complex) Borel measures with total-variation norm (Riesz–Markov–Kakutani). For non-metrizable K regularity is part of the statement; for locally compact K the dual of C₀(K) is the same space of measures, while the dual of C_b(K) is larger (measures on the Stone–Čech compactification).
- (L^p)* = L^{p'} for 1 < p < ∞; for p = 1 it needs μ σ-finite (or localizable). L^p for 0 < p < 1 on a nonatomic measure has zero dual: Hahn–Banach needs local convexity.
- (c₀)* = ℓ^1, (ℓ^1)* = ℓ^∞; c₀ is not a dual space, and ℓ^1 has many preduals (c₀, c, C(K) for countable compact K are all distinct).
- (H^s₀(Ω))* = H^{−s}(Ω) is a statement about the pairing with L², not about the Riesz map of H^s₀, which identifies the space with itself; keep the two identifications separate when writing weak formulations.
