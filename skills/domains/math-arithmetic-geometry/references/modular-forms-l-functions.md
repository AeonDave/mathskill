# Modular forms, L-functions and Galois images as computational objects

The gp and Sage runs below used PARI 2.17.4 and Sage 10.10 (2026-12). LMFDB queries were made live on 2026-12-09.

## Spaces, newforms, dimensions

```gp
mf=mfinit([11,2],0); mfdim(mf)                  \\ 1  (space flag: 0 new, 1 cusp, 2 old, 3 Eisenstein, 4 full)
mfcoefs(mfeigenbasis(mf)[1],10)                  \\ [0,1,-2,-1,2,1,2,-2,0,-2,-2]
mf23=mfinit([23,2],0); mffields(mf23)            \\ [y^2 - y - 1]: one Galois orbit of dimension 2
f=mffrometaquo([1,2;11,2]); mfisequal(f, mfeigenbasis(mf)[1])   \\ 1: eta(z)^2 eta(11z)^2 is the newform 11.2.a.a
```

- In Sage, `Newforms(23, names='a')` gives `q + a0*q^2 + (-2*a0 - 1)*q^3 + ...`. `Gamma0(23).dimension_new_cusp_forms(2)` is 2 and `Gamma1(13).dimension_cusp_forms(2)` is 2. Cross-check `mfdim` against the Sage formula and the LMFDB `dim` before trusting a basis.
- LMFDB newform labels have the form N.k.c.x, where c is the Galois orbit of the character and x the orbit of the newform. The query `curl "https://www.lmfdb.org/api/mf_newforms/?label=23.2.a.a&_fields=label,dim,field_poly,analytic_rank,sato_tate_group&_format=json"` returned dim 2, field_poly [−1,−1,1], analytic_rank 0 and sato_tate_group `1.2.3.c1`.
- `mffrometaquo` returns **0**, not the zero form, when the eta quotient has fractional valuation at ∞ or is only meromorphic. Use flag 1 to obtain the meromorphic quotient ([PARI manual, Modular forms](https://pari.math.u-bordeaux.fr/dochtml/html/Modular_forms.html)).
- **Half-integral weight**: `mfinit([4,3/2])` has dimension 1 and contains θ³ (`mfcoefs(mfpow(mfTheta(),3),10)` = `[1,6,12,8,6,24,24,0,12,30,24]`). In `mfhecke` the index n must be a perfect square, **otherwise T_n acts as 0**, and T_p for p | N is not supported. The Kohnen plus space is `mfkohnenbasis`, which requires the conductor of χ or of χ·(−4/·) to divide N/4. The Shimura lift `mfshimura` can land at a lower level than expected. A "Hecke eigenvalue" in half-integral weight means one for T(p²).

## Proving an identity or a congruence: Sturm bound

Let f ∈ M_k(Γ) and let m be the index of ±Γ in SL₂(Z). If a_n(f) = 0 for every n ≤ ⌊km/12⌋, then f = 0 ([Brunault, Thm 1](https://perso.ens-lyon.fr/francois.brunault/recherche/Sturm-bound-general.pdf), which also corrects the statement when the cusp width exceeds 1). Sturm's theorem gives the same bound modulo a prime 𝔭 of O_F for f, g ∈ M_k(Γ, O_F) ([Murty, Thm 5](https://mast.queensu.ca/~murty/congr.pdf)).

- Conventions differ. PARI `mfsturm([N,k])` returns ⌊kN∏(1+1/p)/12⌋, the largest order a nonzero form can have, and `mfsturm(mf)` returns the exact bound for that space (4 and 2 for [23,2] and its new space). Sage `ModularForms(Gamma0(23),2).sturm_bound()` returns 5, the number of coefficients to compare.
- Use m for ±Γ, not for Γ. For Γ₁(N) with N > 2, −1 ∉ Γ₁(N), so m is half of [SL₂(Z):Γ₁(N)].
- Both sides must lie in the same space: same weight, same level and same character. A level-N form and a level-M form are compared at level lcm(N,M). Comparing coefficients of q-series that are not modular proves nothing.

```python
# Ramanujan's congruence tau(n) = sigma_11(n) mod 691, proved by checking two coefficients.
# F = 691*E_12 - 65520*Delta lies in M_12(SL2(Z)) with integral coefficients:
# a_0 = 691 and a_n = 65520*(sigma_11(n) - tau(n)). Sturm bound: n <= floor(12*1/12) = 1.
N = 40
poly = [1] + [0] * N                      # prod_{n>=1} (1 - q^n)^24, truncated
for n in range(1, N + 1):
    for _ in range(24):
        for i in range(N, n - 1, -1):
            poly[i] -= poly[i - n]
tau = [0] + poly[:N]                      # Delta = q * prod(...)
sigma11 = lambda n: sum(d**11 for d in range(1, n + 1) if n % d == 0)
F = [691] + [65520 * (sigma11(n) - tau[n]) for n in range(1, N + 1)]
assert tau[:4] == [0, 1, -24, 252]
assert all(c % 691 == 0 for c in F[:2])   # the proof
assert all(c % 691 == 0 for c in F)       # agreement beyond the bound, as the theorem predicts
```

## L-functions: what `lfun` gives

- The PARI manual says that the generic L-function package cannot return proven results and that its "intended use ... is not to prove theorems, but to experiment and formulate conjectures" ([PARI manual, L-functions](https://pari.math.u-bordeaux.fr/dochtml/html/_L_minusfunctions.html)). Raising `realbitprecision` and recomputing estimates the error.
- `lfuncheckfeq(L)` returns b such that the functional equation holds to 2^b. A value near −bitprecision indicates consistent data, and a value near 0 indicates wrong data (conductor, gamma factors or root number). Runs: −133 for 11a1 and −126 for `lfunsympow(E,2)`. `lfunconductor` is "a heuristic program and the result is not proven in any way". Dedekind zeta functions are factored assuming Artin's conjecture.
- `lfun(lfuncreate(ellinit([0,-1,1,-10,-20])),1)` = 0.2538418608559106843... Prove vanishing or nonvanishing by an exact algebraic quotient (modular symbols: L(E,1)/Ω ∈ Q, or Sage `E.sha().an()` at rank 0), not by the float.
- The functional equation is known for a motive only when modularity, or potential modularity, is proved for it (next section). For a genus-2 curve over Q, `genus2red` can return only the odd part of the conductor. The manual says so when the factorization contains 2^(−1). Supply the conductor at 2 from a correct source before building an L-function.

## Modularity: what is proved (as of 2026-12)

| Field | Result | Source |
|---|---|---|
| Q | Every E/Q is modular (Breuil–Conrad–Diamond–Taylor) | [Siksek notes, Thm 2](https://www.math.leidenuniv.nl/~evertse/siksek-modular.pdf) |
| Real quadratic | Every elliptic curve is modular | [Freitas–Le Hung–Siksek](https://arxiv.org/abs/1310.7088) |
| Totally real cubic | Every elliptic curve is modular | [Derickx–Najman–Siksek](https://arxiv.org/abs/1901.03436), ANT 2020 |
| Totally real quartic, √5 ∉ K | Every elliptic curve is modular | [Box](https://arxiv.org/abs/2103.13975), TAMS 2022 |
| Imaginary quadratic F with rank X₀(15)(F) = 0 (includes Q(√−d), d = 1, 2, 3, 5) | Every elliptic curve is modular | [Caraiani–Newton](https://arxiv.org/abs/2301.10509) |
| CM fields | Every elliptic curve is potentially modular and satisfies Sato–Tate | [Allen et al.](https://arxiv.org/abs/1812.09999) |
| Totally real, abelian surfaces | Potentially modular, so genus-2 curves have meromorphic continuation and a functional equation; infinitely many modular abelian surfaces over Q with End = Z | [Boxer–Calegari–Gee–Pilloni](https://www.numdam.org/item/10.1007/s10240-021-00128-2.pdf) |

A note from October 2026 claims modularity of all elliptic curves over all totally real fields and over CM fields without ζ₅ ([listing](https://hexagonmath.org/2610.00156v1), which parses an argument attributed to OpenAI and labels its own text part AI-generated). It was unrefereed as of 2026-12. Cite it only as a claim and check its status.

## The modular method: computational steps

1. Attach a Frey curve E to a putative solution, and compute the conductor N and the minimal discriminant (`ellglobalred`).
2. Prove ρ̄_{E,p} irreducible: Mazur over Q; over totally real fields, the criteria of [Freitas–Siksek](https://www.numdam.org/item/10.5802/jtnb.894.pdf).
3. Prove E modular, using the table above.
4. Lower the level (Ribet; over Q with p ≥ 5 and no p-isogeny, [Siksek notes, Thm 3](https://www.math.leidenuniv.nl/~evertse/siksek-modular.pdf)): ρ̄_{E,p} arises from a weight-2 newform f of level N_p = N / ∏ q, the product over q ‖ N with p | ord_q(Δ_min). Δ must be the minimal discriminant, and N_p can differ from the Serre conductor.
5. Run `mfinit([N_p,2],0)`, `mfeigenbasis`, and eliminate every Galois orbit f. For ℓ ∤ p·N·N_p, require a_ℓ(E) ≡ a_ℓ(f) (mod 𝔭). For ℓ ∤ p·N_p with ℓ ‖ N, require ℓ+1 ≡ ±a_ℓ(f) (mod 𝔭) (Prop. 4.1 there). For a rational f, that is an elliptic curve F, the condition ℓ ≠ p can be dropped (Kraus–Oesterlé, Prop. 4.2), which matters when p is the unknown exponent. Range a_ℓ(E) over the values allowed by the Hasse bound and the known torsion, take the norm of the product of differences, and p must divide its gcd over several ℓ.
6. Newforms that survive (CM forms, forms coming from trivial solutions) need multi-Frey arguments, symplectic criteria or image-of-inertia arguments. Over totally real fields replace step 5 with Hilbert newforms; see the [survey arXiv 2401.03099](https://arxiv.org/html/2401.03099v1), which covers irreducibility, modularity and elimination. Solved signatures are tabulated in `math-number-theory`.

## Sato–Tate

- Proved for non-CM regular algebraic cuspidal automorphic representations of GL₂ over totally real fields, which includes classical newforms of weight ≥ 2 and elliptic curves over totally real fields ([Barnet-Lamb–Gee–Geraghty](https://arxiv.org/abs/0912.1054)), and for elliptic curves over CM fields ([Allen et al.](https://arxiv.org/abs/1812.09999)).
- Abelian surfaces: at most 52 Sato–Tate groups occur, 34 of them over Q. The classification is checked against moment statistics, not proved equidistribution ([Fité–Kedlaya–Rotger–Sutherland](https://arxiv.org/abs/1110.6638)). LMFDB `st_group` returned `USp(4)` for the genus-2 curve 249.a.249.1.

## Images of Galois representations attached to E/Q

- Serre: for non-CM E/Q the adelic image is open, of finite index in GL₂(Ẑ) (cited in [Zywina 2022](https://arxiv.org/abs/2206.14959)). Zywina's algorithm there computes the adelic image up to conjugacy. His full classification is conditional on a positive answer to Serre's uniformity question and on the rational points of finitely many modular curves of genus ≥ 2. The mod-ℓ images are in [Zywina 2015](https://arxiv.org/abs/1508.07660).
- ℓ-adic images ([Rouse–Sutherland–Zureick-Brown](https://arxiv.org/abs/2106.11141)): besides the families that occur infinitely often, exactly 22 exceptional images occur, realized by 20 non-CM j-invariants. The authors conjecture that the list is complete. Any counterexample comes from X_ns⁺(ℓ) with ℓ ≥ 19 or from six named curves (X_ns⁺(N) for N = 25, 27, 49, 121, and two level-49 curves of genus 9).
- Sage `E.galois_representation().non_surjective()` returns primes where ρ̄_{E,p} "*might* not be surjective". At any prime not listed, surjectivity is proved. CM curves return `[0]`. Runs: `[5]` for 11a1 and `[]` for 37a1. `image_type(5)` on 11a1 reports a Borel image because of the rational 5-torsion point.
- The LMFDB curve record (live, 11.a2) carries `adelic_level` 550, `adelic_index` 1200, `adelic_genus` 37, `elladic_images` `['5.120.0.1']` (RSZB labels), `modm_images` and `nonmax_primes` `[5]`. Treat it as the output of the algorithms above, with the same conditionality.
