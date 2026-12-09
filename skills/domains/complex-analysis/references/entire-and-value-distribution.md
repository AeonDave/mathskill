# Entire functions, value distribution, zeros of polynomials and families

Run version: python-flint 0.9.0 (2026-12-09). Statements below give the hypotheses that a proof must check; the shortcut that fails is listed with each.

## Growth, factorization, uniqueness

| Goal | Tool | Exact hypotheses | Witness against the shortcut |
|---|---|---|---|
| Write f as a product over its zeros | Hadamard factorization: f = z^m e^{Q(z)} ∏ E_p(z/a_n) | f entire of finite order ρ; p = ⌊ρ⌋ (genus of the zero set ≤ ρ), deg Q ≤ ρ | Infinite order (e^{e^z}) has no such product with polynomial Q |
| Bound f inside a sector from its boundary values | Phragmén–Lindelöf | Sector of opening π/α; \|f\| ≤ M on the boundary; \|f(z)\| ≤ C exp(\|z\|^β) inside with β < α | exp(z^α) is unbounded in the sector of opening π/α but bounded by 1 on its edges: β = α is not enough |
| f vanishes at 0, 1, 2, … ⇒ f ≡ 0 | Carlson's theorem | f holomorphic in Re z > 0, continuous on Re z ≥ 0, \|f(z)\| ≤ C e^{τ\|z\|} there, and \|f(iy)\| ≤ C e^{c\|y\|} with c < π ([statement and sharpness](https://en.wikipedia.org/wiki/Carlson%27s_theorem)) | sin(πz) has type exactly π on the imaginary axis and vanishes on Z. Rubel (1956): vanishing on a set of upper density 1 suffices; density < 1 does not |
| Identify the continuation of a sequence (Newton series, moments) | Carlson for uniqueness | Check the type on the imaginary axis, not only on R | n! does not qualify: Γ(z+1) is not of exponential type, so Carlson says nothing and Γ(z+1) + sin(πz)·g(z) also interpolates; characterize Γ by log-convexity (Bohr–Mollerup) instead |
| Count zeros from growth | Jensen's formula: n(r) ≤ log(M(er)/\|f(0)\|), f(0) ≠ 0 | Upper bounds only | Lower bounds on zero counts need a lower bound on log\|f\| on many circles, not on M(r) |

## Value distribution

- Picard: a nonconstant entire function omits at most one value of C, a meromorphic function at most two values of the sphere; near an isolated essential singularity every value except at most one is taken infinitely often (DLMF [§1.10(iii)](https://dlmf.nist.gov/1.10)).
- Nevanlinna second main theorem: for distinct a_1, …, a_k on the sphere, (k−2)T(r,f) ≤ Σ N̄(r, a_j, f) + S(r,f), with S(r,f) = o(T(r,f)) as r → ∞ outside a set of finite length; the exceptional set cannot be removed (Hayman). Defect relation Σ_a δ(a,f) ≤ 2 over all a on the sphere ([summary with locators to Ru 2001](https://en.wikipedia.org/wiki/Nevanlinna_theory)).
- Consequences that change a proof: two nonconstant meromorphic functions sharing five values (ignoring multiplicity) coincide (Nevanlinna's five-value theorem); sharing four values counted with multiplicity forces only that one is a Möbius transformation of the other, not equality. Use the second main theorem with k = 3 to bound T(r,f) by counting functions.
- "S(r,f) is small" holds only outside an exceptional set; a statement for every r needs finite order or a separate argument.
- In several variables Picard's theorem in the naive form fails: a Fatou–Bieberbach domain is a proper subdomain of C² biholomorphic to C², so an injective holomorphic map C² → C² can have a proper image ([several variables](several-variables-and-tools.md)).

## Real zeros of entire functions and their preservers

- Laguerre–Pólya class LP: locally uniform limits of real polynomials with only real zeros; equivalently f(z) = z^m e^{a + bz + cz²} ∏ (1 − z/z_n) e^{z/z_n} with a, b, c real, c ≤ 0, z_n real, Σ 1/z_n² < ∞. e^{−z²} is in LP; e^{z²} is not, although it has no zeros at all: zero-free is not enough.
- Linear operators preserving real-rootedness: Pólya–Schur (1914) for diagonal operators (multiplier sequences); the complete characterization of all linear preservers of real-rootedness, and of stability with respect to any circular domain, is Borcea–Brändén, [Ann. of Math. 170 (2009) 465–492](https://arxiv.org/abs/math/0607416); multivariate stable polynomials and the Weyl algebra in [Proc. LMS 101 (2010)](https://arxiv.org/abs/math/0606360). Use these instead of ad hoc interlacing arguments when a transformation must preserve real roots.
- Riemann ξ and the de Bruijn–Newman constant Λ: RH ⇔ Λ ≤ 0; Λ ≥ 0 (Rodgers–Tao, [arXiv:1801.05914](https://arxiv.org/abs/1801.05914)); Λ ≤ 0.22 (Polymath 15, [arXiv:1904.12438](https://arxiv.org/abs/1904.12438), 2019; Research in the Mathematical Sciences per the arXiv record). Unrefereed Nov 2026 preprints claim less (Planat–Raymond, Λ < 0.156821, [arXiv:2611.06245](https://arxiv.org/abs/2611.06245); [2610.18214](https://arxiv.org/abs/2610.18214)); none has a journal record as of 2026-12-09 and the first rests on a "starting inequality Λ ≤ 1/5" whose source the abstract does not identify. Keep 0.22 as the accepted value until a refereed improvement exists. An improvement of the upper bound is not progress toward disproving RH.

## Polynomial zero location

| Statement | Hypotheses | Use |
|---|---|---|
| Gauss–Lucas | Zeros of P' lie in the convex hull of the zeros of P | Critical points; iterate for P^{(k)} |
| Eneström–Kakeya | Real 0 < a_0 ≤ a_1 ≤ … ≤ a_n ⇒ all zeros of Σ a_k z^k in \|z\| ≤ 1 | Fast annulus bounds; apply to P(ρz) to scale |
| Cauchy bound | All zeros in \|z\| ≤ 1 + max\|a_k/a_n\| | Bounds for root isolation |
| Rigorous location | `fmpz_poly.complex_roots()` (balls, multiplicities) or the winding test of [contours](contours-and-residues.md) | Proof for exact input |

Sendov's conjecture (zeros in the closed unit disk ⇒ every zero a has a critical point within distance 1). Status on 2026-12-09, re-check:
- Known for n < 9 before 2020 and for n ≥ n₀ by Tao, [arXiv:2012.04125](https://arxiv.org/abs/2012.04125) (2020; Acta Math. per the arXiv record). The threshold was not quantified there: Tao's digest says the qualitative steps "did not easily lend themselves to quantifying" it, and a 13 Aug 2026 comment on the digest (Teng Zhang) reports n₀ = 10^200000, not in a refereed paper.
- Claimed for all n ≥ 2 by Lech Mazur with an AI-generated proof (2026); Tao's digest of the argument: [blog, 12 Aug 2026](https://terrytao.wordpress.com/2026/08/12/a-digestion-of-the-proof-of-sendovs-conjecture/). Per that digest the proof is Lean-verified but was not yet a publication-ready preprint (Aug 2026). Follow-ups on arXiv in 2026 include an elementary proof ([2611.37234](https://arxiv.org/abs/2611.37234), Borrego-Morell) and a quadratic strengthening with a Lean 4 formalization of its main results ([2609.19126](https://arxiv.org/abs/2609.19126), Zhang); none carries a journal reference on arXiv as of 2026-12-09. Cite as a 2026 proof pending refereed publication.

## Mahler measure and Lehmer's problem

M(P) = \|a_d\| ∏ max(1, \|α_i\|) over the roots. Kronecker: M(P) = 1 for P ∈ Z[x] monic irreducible iff P is cyclotomic or x.

- Lehmer's problem (1933): is inf{M(P) > 1} > 1 over P ∈ Z[x]? Open as of 2026-12-09. Smallest known value: Lehmer's degree-10 polynomial, M = 1.17628081826… . Non-reciprocal P: M(P) ≥ M(x³ − x − 1) ≈ 1.3247 (Smyth 1971, sharp). General lower bound 1 + C (log log d / log d)³ (Dobrowolski 1979; C ≥ 1/4 for d ≥ 2, Voutier 1996); locators in [Smyth's survey summary](https://en.wikipedia.org/wiki/Lehmer%27s_conjecture).
- Searches for small Mahler measure: systematic only for even degree ≤ 180 before the 2026 work of Chervonyi–Gukov–Luong ([arXiv:2610.30277](https://arxiv.org/abs/2610.30277)) on higher degrees. A new small value is a record claim: compare with Mossinghoff's tables and the latest arXiv before announcing.
- Compute M(P) rigorously from isolating balls; the max with 1 is evaluated in interval arithmetic, so roots on the unit circle (whose balls straddle 1) cause no undecided case:

```python
from flint import fmpz_poly, arb, ctx
ctx.prec = 100
P = fmpz_poly([1, 1, 0, -1, -1, -1, -1, -1, 0, 1, 1])   # x^10+x^9-x^7-...+x+1
M = arb(1)
for r, m in P.complex_roots():
    M *= abs(r).max(arb(1)) ** m
assert M.overlaps(arb("1.176280818259917506544070338474")) and M.rad() < 1e-25
M3 = arb(1)                                              # x^3 - x - 1: Smyth's extremal
for r, m in fmpz_poly([-1, -1, 0, 1]).complex_roots():
    M3 *= abs(r).max(arb(1)) ** m
assert M3 > M                                             # non-reciprocal bound exceeds Lehmer's value
```
