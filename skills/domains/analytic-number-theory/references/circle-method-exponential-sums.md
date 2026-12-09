# Circle method and exponential sums

## Decide whether the circle method can work

Write r(N) = ∫₀¹ S₁(α)⋯S_s(α) e(−Nα) dα. Major arcs (α near a/q, q ≤ Q) give singular series × singular integral; the minor arcs m must be o(main term). The count of variables against the degree decides feasibility:

| Problem | Sufficient variable counts (checked 2026-12-09; not necessary conditions) | Source |
|---|---|---|
| Waring, G(k) (all large N) | G(k) ≤ ⌈k(log k + 4.20032)⌉ | [Brüdern–Wooley, arXiv 2211.10380](https://arxiv.org/abs/2211.10380), 2022 |
| Waring, asymptotic formula G̃(k) | k² − k + O(√k) for large k (Bourgain, via VMVT) | [Bourgain, Thm 11, (6.16)](https://arxiv.org/abs/1601.08173) |
| Form of degree d, smooth Hasse principle | Birch: n − σ > (d−1)2^d, σ = affine singular-locus dimension (0 for a smooth projective hypersurface) | [Diao–Wurzinger, arXiv 2609.00757, §1](https://arxiv.org/abs/2609.00757) |
| — d ≥ 5, improved | n − σ ≥ 101 (d=5), 255 (6), 621 (7), 1468 (8); asymptotically (d − √d + O(1))2^d | same, Thm 1.1, table, Cor. 1.2 (Sept 2026 preprint; Browning–Prendiville gave 111, 277, 659, 1521) |
| Cubic forms | any cubic: a nontrivial rational zero in ≥14 variables (Heath-Brown 2007); nonsingular: Hasse principle in 9 (Hooley), 8 under Hasse–Weil RH (Hooley 2014) | same, §1 |
| Quartic forms, smooth Hasse principle | n − σ ≥ 30 (Marmon–Vishe) | same, §1 |
| Ternary Goldbach | every odd n > 5 | [Helfgott, arXiv 1312.7748](https://arxiv.org/abs/1312.7748) |
| Binary Goldbach | out of reach; verified for even 4 ≤ n ≤ 4·10^18 | [Oliveira e Silva–Herzog–Pardi, Math. Comp. 83 (2014), 2033–2060](https://doi.org/10.1090/S0025-5718-2013-02787-1) |

**Square-root barrier.** For binary Goldbach with Λ weights, Parseval gives ∫₀¹|S|² = Σ_{n≤X}Λ(n)² ∼ X log X, versus a main term of order X for a typical even target. This is the **full** integral, not an evaluation on the minor arcs. A uniform square-root bound |S| ≪ √X there still gives only O(X) by absolute values; exploit the Fourier phase or average over targets. What the circle method gives instead is an exceptional-set bound: E(X) < X^{0.72} for Goldbach ([Pintz, arXiv 1804.09084](https://arxiv.org/abs/1804.09084)); X^{7/10} with ineffective constant is claimed in [Zhao, arXiv 2511.05631](https://arxiv.org/abs/2511.05631). Under a quasi-RH with every Dirichlet L-function zero-free for Re s > Θ, Θ < 11/12, E(N) ≪ N^{1/2}(log N)^{100} ([Li–Liu, arXiv 2610.26756](https://arxiv.org/abs/2610.26756)); combined with the unrefereed 7/8 claim, this would be unconditional. State it as a chain of two preprints.

Helfgott's proof uses a finite GRH verification (zeros of L(s,χ), q ≤ Q, up to height f(q), by Platt's interval arithmetic) for the major arcs. It covers small n with the binary verification to 4·10^18 plus prime chains up to 8.875694·10^30 (§1.2.2). Cite these computations when you reuse any of its estimates.

## Minor-arc bounds: which tool

| Sum | Tool | Exponent it gives | Use when |
|---|---|---|---|
| Σ_{n≤X} e(αn^k), reduced a/q with distance ≤ q^{−2} from α | Weyl differencing (k−1 times) | X^{1+ε}(1/q + 1/X + q/X^k)^{2^{1−k}} | small k, quick bound |
| same | VMVT-based Weyl bound | exponent 1/(k(k−1)) in place of 2^{1−k} ([Bourgain, Thms 4–5](https://arxiv.org/abs/1601.08173)) | better than classical Weyl exactly when k(k−1) < 2^{k−1}, i.e. for k ≥ 6 (30 < 32) |
| Σ e(f(n)), f in the derivative class of Trudgian–Yang (1.1) | van der Corput A/B processes, exponent pairs | (κ, λ): Σ ≪ (F/N)^κ N^λ (their y=F ≥ N) | zeta and divisor problems |
| Σ n^{it}, ζ(1/2+it) | Bourgain's decoupling exponent pair | μ(1/2) ≤ 13/84 | published bound (Trudgian–Yang §1) |
| Kloosterman S(m,n;c) | Weil | \|S\| ≤ τ(c)(m,n,c)^{1/2} c^{1/2} | individual sums |
| Sums of Kloosterman sums over c | Kuznetsov formula, Deshouillers–Iwaniec | extra saving on average | levels beyond 1/2 (BFI, Maynard I) |
| Multivariable algebraic sums, trace functions | Deligne (Weil II) | square-root cancellation off a bad locus | Type III sums, Zhang |

Weyl's bound needs a rational approximation with q in a range; on the major arcs use the explicit approximation S(a/q + β) ≈ q^{−1}S(q,a) v(β) instead. Hua's lemma ∫|S|^{2^k} ≪ X^{2^k−k+ε} is the classical mean value; Bourgain's ℓ² decoupling for (t, …, t^{ℓ−1}, t^k) improves it ([Pierce §2.1, (13)](https://www.bourbaki.fr/TEXTES/1134.pdf)).

**Exponent pairs.** Start from (0, 1); A: (κ, λ) → (κ/(2κ+2), (κ+λ+1)/(2κ+2)); B: (κ, λ) → (λ − 1/2, κ + 1/2). The set of known pairs and optimisation for a given objective are tabulated in [Trudgian–Yang, arXiv 2306.05599](https://arxiv.org/abs/2306.05599). Four new pairs are added in [Tao–Trudgian–Yang, arXiv 2501.16779](https://arxiv.org/abs/2501.16779), and their [ANTEDB](https://teorth.github.io/expdb) ([GitHub](https://github.com/teorth/expdb)) records exponent pairs, zero-density, moment and large-value exponents as executable Python. Query it before optimising by hand.

## Vinogradov's mean value theorem

J_{s,k}(X) = ∫_{[0,1)^k} |Σ_{n≤X} e(α₁n + ⋯ + α_k n^k)|^{2s} dα ≪ X^{s+ε} + X^{2s − k(k+1)/2 + ε}, for positive integers s,k and fixed ε > 0 (constant may depend on all three).

- Proved: k = 3, all s ([Wooley, arXiv 1401.3150](https://arxiv.org/abs/1401.3150)); k ≥ 4 by ℓ² decoupling ([Bourgain–Demeter–Guth, arXiv 1512.01565](https://arxiv.org/abs/1512.01565)); all k by nested efficient congruencing, with variants for number fields and for function fields (check the characteristic; the classical powers in §17 require p > k) ([Wooley, arXiv 1708.01220](https://arxiv.org/abs/1708.01220)).
- Gives: the Weyl exponent 1/(k(k−1)); G̃(k) ≤ k² − k + O(√k); Heath-Brown's k-th derivative estimate and new bounds for ζ near σ = 1.
- Does **not** give: a better zero-free region shape. VMVT with ε-losses leaves the Vinogradov–Korobov exponent (log t)^{2/3}(log log t)^{1/3} unchanged (Pierce §2.2). Do not promise an improved PNT error term from VMVT alone.

## Delta-symbol method and the Kloosterman refinement

- **Delta method** (Duke–Friedlander–Iwaniec 1993; Heath-Brown, J. reine angew. Math. 481, 1996): write δ(n = 0) for |n| ≤ Q² as a sum over q ≪ Q of Ramanujan-type sums with a smooth weight h(q/Q, n/Q²): the support condition is q/Q ≤ max(1,2|n|/Q²), not always q ≤ Q ([support lemma](https://arxiv.org/abs/2411.11355), Lemma 2.1). There is no major/minor split. Use it for quadratic forms in few variables, for counting points on quadrics with weights, and for some GL(2)/GL(3) subconvexity arguments.
- **Kloosterman refinement**: on each Farey arc, sum over the numerators a before estimating, which produces complete Kloosterman sums and their Weil bound. This is how nonsingular cubic forms were done in 10 variables (Heath-Brown 1983) and 9 (Hooley).
- When the form has few variables relative to degree, the singular series can vanish or diverge and local–global can fail. Check local solubility at every p and the real place before trusting an asymptotic.

## Failure modes to check

- **Too few variables** for the degree: compute the Birch-type bound before starting.
- **Singular series is not bounded below**: it vanishes when there is a local obstruction (e.g. k-th powers modulo p^γ in Waring, parity kills the two-odd-prime main term for odd N, not the isolated representation 2 + (N−2)).
- **Using a Weyl bound off its range**: q between X^{θ} and X^{k−θ} yields a power saving for fixed 0<θ<1. The inequality remains true outside this range but may give too little cancellation.
- **ε-losses**: VMVT with X^ε does not feed an argument needing a log-power saving without the ε-removal step (Pierce discusses its removal for s > k(k+1)/2).
- **Binary problem**: expect an almost-all theorem, not an everywhere one.
