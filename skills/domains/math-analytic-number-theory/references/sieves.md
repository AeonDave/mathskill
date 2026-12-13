# Sieves: choice, level of distribution, parity, records

## Set up the sieve problem before choosing a sieve

Write the sifted sum as S(A, z) = Σ_{n∈A, (n,P(z))=1} a_n with |A_d| = g(d)X + r_d. Check the following before optimizing the weights:

- **Dimension κ**: average of g(p)·p over p (twin primes and Goldbach κ = 2 in the naive setup, κ = 1 after fixing one prime; values of an irreducible polynomial of degree k with ρ(p) roots, κ = average of ρ(p)).
- **Level D**: how far Σ_{d≤D} |r_d| stays ≤ X/(log X)^A. For primes in progressions D comes from Bombieri–Vinogradov or beyond; for polynomial values from counting solutions mod d.
- **Sifting variable s = log D / log z**.

| Question | Sieve | What it gives | Where it stops |
|---|---|---|---|
| Upper bound via a quadratic weight | Selberg Λ² | Upper estimate for S on the scale X·V(z) (controlled remainders, suitable s) | Upper only, unless combined; loses ≥ 2 on primes |
| Two-sided, small s, fundamental lemma | Beta (Rosser–Iwaniec) | S = XV(z)(1 + O(e^{−s})) when s large | Lower bound vanishes for s ≤ β_κ (sieving limit; β₁ = 2) |
| Linear sieve κ = 1, sharp constants | Beta with F, f | F(s) = 2e^γ/s on 1 < s ≤ 3, f(s) = 2e^γ log(s−1)/s on 2 ≤ s ≤ 4 ([Tao, 254A Suppl. 5, (10)–(11)](https://terrytao.wordpress.com/2015/01/29/254a-supplement-5-the-linear-sieve-and-chens-theorem-optional/)) | f = 0 for s ≤ 2: no primes from D = X^{1/2} alone |
| Many residue classes removed per prime (squares, polynomial images) | Classical large sieve (Gallagher’s larger sieve is a different inequality) | Upper bound (N + Q²)/L | Upper only |
| Almost primes P_r in a sequence | Weighted sieve (Richert, Chen) | Infinitely many P_r with explicit r | r cannot reach 1: parity |
| At least m+1 primes in translates of an admissible k-tuple | Maynard–Tao multidimensional Selberg | m+1 primes if M_k > 2m/θ | Parity obstructs proving H₁ < 6 this way; not a lower bound on H₁ |

Brun's original combinatorial sieve (enough for the convergence of Σ 1/p over twin primes) is dominated by the beta sieve; reach for it only for a short self-contained upper bound.

## Level of distribution for primes

- **Bombieri–Vinogradov**: Σ_{q≤x^{1/2}(log x)^{−B}} max_{(a,q)=1} |ψ(x;q,a) − x/φ(q)| ≪ x(log x)^{−A}. The implied constant is ineffective (Siegel–Walfisz inside). Level θ = 1/2 is also what GRH gives term by term, so GRH does not beat BV on average.
- **Elliott–Halberstam (EH)**: the same for every θ < 1. Friedlander–Granville showed it cannot be extended to moduli up to x/(log x)^B uniformly in a; this is quoted in [Maynard, Annals 2015, §1](https://annals.math.princeton.edu/wp-content/uploads/annals-v181-n1-p07-p.pdf). **GEH** extends EH to divisor-bounded convolutions on dyadic scales NM ≍ x, both factors of power size and one satisfying a Siegel–Walfisz estimate ([Polymath8b, Claim 2.6](https://arxiv.org/abs/1407.4897)).
- **Beyond 1/2, proved, with restrictions** (as of 2026-12, check arXiv):
  - fixed nonzero a: BFI reached x^{4/7−ε} with well-factorable weights. [Maynard II, Thms 1.1–2](https://arxiv.org/abs/2006.07088) gives 3/5−ε for **triply** well-factorable weights, but 7/12−ε for upper-bound linear-sieve weights. [Pascadi (2025), Thm 1.3](https://arxiv.org/abs/2505.00653) raises these to 5/8−ε and 3/5−ε respectively. These bound a weighted sum of signed discrepancies, not a sum of absolute discrepancies;
  - fixed residue, moduli x^{1/2+δ} with a conveniently sized factor; all but O(δQ) moduli, up to x^{11/21} ([Maynard I, arXiv 2006.06572](https://arxiv.org/abs/2006.06572)); uniform in the residue class: [Maynard III, arXiv 2006.08250](https://arxiv.org/abs/2006.08250);
  - smooth squarefree moduli, classes obeying CRT constraints: Zhang 2014, and exponent 1/2 + 7/300 for densely divisible moduli ([Polymath8a, arXiv 1402.0811](https://arxiv.org/abs/1402.0811)).
  [Stadlmann, Thm 1](https://arxiv.org/abs/2309.00425) obtains 1/2 + 1/40 − ε for squarefree x^δ-smooth moduli (δ depends on ε), with a single common residue a coprime to the moduli. Match the classes, support and factorability produced by your sieve; the unrestricted BV route needs no smoothness hypothesis.

## Type I / Type II and the identities

Prime sums Σ Λ(n) f(n) reduce, by Vaughan's identity (two cutoffs U, V) or Heath-Brown's identity (k-fold, with Möbius factors restricted to ≤ x^{1/k}), to:

- **Type I**: Σ_{m≤M} a_m Σ_n f(mn) with a long inner sum in n, unweighted or smoothly weighted; needs only equidistribution of f along progressions;
- **Type II**: Σ_{m∼M} Σ_{n∼N} a_m b_n f(mn) with both M, N in a middle range, arbitrary coefficients; needs Cauchy–Schwarz and a bilinear bound;
- **Type III** (Heath-Brown identity, several smooth long factors): handled through Kloosterman/Deligne bounds in Zhang and Polymath8a ([§3, §7](https://arxiv.org/abs/1402.0811)).

Choose Heath-Brown's identity when you need to keep several smooth variables; Vaughan's is simpler when Type II covers the whole middle range. If your problem gives Type I information only, you are inside a sieve and parity applies.

## The parity barrier, precisely

Use weights 1±λ(n) on n ≤ x. On multiples of d their sums are ⌊x/d⌋ ± λ(d)Σ_{j≤x/d}λ(j). The PNT for λ gives the same main term x/d and negligible total remainder to x^{1−ε}; no conjecture on shifted correlations is needed ([Tao, Supplement 5, §1](https://terrytao.wordpress.com/2015/01/29/254a-supplement-5-the-linear-sieve-and-chens-theorem-optional/)). One weight vanishes on primes, the other counts them twice: these axioms alone cannot guarantee a positive lower bound or beat twice the unweighted prime count. Distinguish the **informal** shifted-parity argument in [Notes 4, Prop. 47, Exs. 49–50](https://terrytao.wordpress.com/2015/01/21/254a-notes-4-some-sieve-theory/): a predicted loss ≥4 for sieving twin shifts out of the integers, ≥2^{k−1} when equidistribution of primes is also input.

Getting past it requires input outside the axioms, almost always a Type II estimate:

- **x² + y⁴**: Friedlander–Iwaniec add a bilinear axiom to the sieve ([asymptotic sieve, arXiv math/9811186](https://arxiv.org/abs/math/9811186); verification for a² + b⁴ in the companion paper).
- **x³ + 2y³**: [Heath-Brown, Acta Math. 186 (2001), §§2–3](https://doi.org/10.1007/BF02392715), sieve on ideals in the cubic field.
- **p² + nq², p, q prime**: for fixed positive n ≡ 0, 4 mod 6, with an asymptotic for representations (prime pairs); Type II through Gowers-norm inverse theorems ([Green–Sawhney, arXiv 2410.04189](https://arxiv.org/abs/2410.04189)).
- **Bounded gaps under GEH**: H₁ ≤ 6 is the best "purely sieve-theoretic" bound ([Polymath8b, §8](https://arxiv.org/abs/1407.4897)).
- [Prime predecessors, September 2026, first theorem](https://github.com/openai/math/blob/0a7d702ba75d/preprints/Prime-Predecessors-with-an-Even-Number-of-Prime-Factors-September-17-2026/build/main.tex#L40-L63) claims infinitely many primes p with μ(p−1)=1. The squarefree condition makes both prime-factor counts agree. [Ordinary two-point cancellation](two-point-correlations.md) over all n does not itself isolate the sparse subsequence of primes.

Test a planned argument: if it would also prove the statement for 1−λ replaced by 1+λ, it cannot detect primes.

## Gap upper bounds and explicit Chen thresholds (checked 2026-12-09)

| Quantity | Unconditional | Conditional | Source |
|---|---|---|---|
| H₁ = liminf(p_{n+1} − p_n) | 246 (BV only); newer preprints below | 12 (EH), 6 (GEH) | [Polymath8b Thm 1.4](https://arxiv.org/abs/1407.4897), 2014 |
| H₂ | 398 130 → 396 504 | 270 (EH), 252 (GEH) | Polymath8b; [Stadlmann, Cor. 1](https://arxiv.org/abs/2309.00425) |
| H_m | ≪ m e^{(4−28/157)m} → ≪ e^{3.8075m} | ≪ m e^{2m} (EH) | Polymath8b; Stadlmann, Thm 2 |
| History | Zhang 7·10⁷ → Polymath8a 4680 → Maynard 600 | GPY 16 (EH) | [Maynard, arXiv 1311.4600](https://arxiv.org/abs/1311.4600) |
| Chen: even n = p + P₂ | all even n > exp(exp(32.7)) | > exp(exp(15.85)) under GRH | [Bordignon–Johnston–Starichkova 2207.09452](https://arxiv.org/abs/2207.09452); [B–S 2211.08844](https://arxiv.org/abs/2211.08844) |

Polymath8b also proves, under GEH, that either twin primes occur infinitely often or every large multiple of 6 lies within 2 of a sum of two primes (Thm 1.5). For H₁, [Stadlmann (Aug 2026), Thm 1](https://arxiv.org/abs/2608.31126) reports 240 combining BV and moduli with a large smooth factor; [OpenAI (2026), Thm 1.1 / Cor. 1.2](https://cdn.openai.com/pdf/51126fac-1b68-4128-9666-c908bcc16033/short_gaps.pdf) reports 186 via admissible 40-tuples. Neither assumes EH. The [186 formalization](https://github.com/openai/PrimeGaps186) imports two exponential-sum inputs and an external numerical certificate; kernel acceptance alone does not check those inputs.

## Before reusing a sieve bound

- Name the output type: upper bound with constant, existence of P_r, positive proportion of admissible tuples, or asymptotic. A sieve lower bound for P₂ is not evidence for primes.
- State the level used and its source. "Assuming level θ" on EH is not a theorem; a level from Maynard II applies only with the specified weight factorization and residue restriction.
- Check the dimension and sieving limit. Lower bounds need s > β_κ, and β_κ grows with κ.
- Keep explicit versus ineffective visible. The two cited Chen theorems alone leave a gap between the verified Goldbach range and their analytic thresholds; do not infer impossibility of sharper thresholds.
- A computation (prime tuples up to 10^N) does not extend a sieve result below its threshold unless it covers the whole interval up to that threshold.
