# Spectral sequences

A spectral sequence computes an associated graded object of a filtered abutment. It does not, by itself, give the abutment as a group, its ring structure, or the maps between abutments. State the convergence type and hypotheses before reading anything off.

## Decision map

| Situation | Spectral sequence | E₂ (or E₁) | Hypotheses that are easy to drop | Convergence |
|---|---|---|---|---|
| Fibration F → E → B, B connected | Serre (cohomology) | H^p(B; H^q(F)) | Untwisted coefficients need π₁(B) to act trivially on H^*(F) (e.g. B simply connected); otherwise local coefficients ([nLab, citing Hatcher SSAT Thm 1.14](https://ncatlab.org/nlab/show/Serre+spectral+sequence)) | first quadrant, strong |
| Map f: X → Y of ringed spaces / sites | Leray | H^p(Y, R^q f_* F) | F bounded below complex ([Stacks 01F2](https://stacks.math.columbia.edu/tag/01F2)) | strong |
| Composite G∘F of left exact functors | Grothendieck | R^pG(R^qF(X)) | F sends injectives to G-acyclics; X ∈ D⁺ ([Stacks 015N](https://stacks.math.columbia.edu/tag/015N)) | bounded, finite filtration |
| N ⊲ G, G-module M | Lyndon–Hochschild–Serre | H^p(G/N; H^q(N; M)) | Grothendieck for (−)^G = (−)^{G/N} ∘ (−)^N; H^q(N;M) carries the conjugation action of G/N | first quadrant, strong |
| Complexes over R, C flat | Künneth | Tor^R_p(H(C), H(D)) | Over a PID collapses to a short exact sequence that splits, but not naturally | strong for bounded below |
| Coefficient change | Universal coefficients | Ext/Tor of H(C) | Same non-natural splitting: a map can be zero on the "Hom part" and nonzero overall | — |
| Pullback of a fibration E → B along X → B | Eilenberg–Moore | Tor_{H^*(B)}(H^*(X), H^*(E)) | Field coefficients, finite type; strong convergence for B simply connected, extended to a nilpotent action of π₁(B) on the fibre homology by Dwyer, *Strong convergence of the Eilenberg–Moore spectral sequence*, Topology 13 (1974) 255–265 | strong under those hypotheses only |
| Stable homotopy of a spectrum X | Adams (E = HF_p or MU, BP) | Ext over the dual Steenrod algebra (or E_*E) | Abutment is π_* of the E-nilpotent completion; equals the localization only under stronger hypotheses ([nLab](https://ncatlab.org/nlab/show/Adams+spectral+sequence)); for HF_p and X connective of finite type, the p-completion | conditional; strong given R¹lim E_r = 0 |
| Integral torsion from mod p data | Bockstein | E₁ = H^*(X; F_p), d₁ = Bockstein | A nonzero d_r detects Z/p^r summands; E∞ is the free part mod p (finite type) | strong for finite type |
| Complex of sheaves K on X | Two hypercohomology spectral sequences | H^q(X, K^p) and H^p(X, H^q(K)) | K bounded below: a Cartan–Eilenberg resolution is defined and exists only for bounded below complexes ([Stacks 015G](https://stacks.math.columbia.edu/tag/015G)); for unbounded K both may fail to converge | strong for bounded below |
| X smooth proper over k | Hodge-to-de Rham | H^q(X, Ω^p) | Degenerates at E₁ in characteristic 0; in characteristic p, for k perfect, under dim X < p and a lift to W₂(k) (Deligne–Illusie, Invent. Math. 89, 1987); fails in general without the lift or without properness | finite |

Convergence vocabulary ([nLab, after Boardman 1999](https://ncatlab.org/nlab/show/spectral+sequence)): weak (E∞ = gr of an exhaustive filtration), convergent (also Hausdorff), strong (also complete). A *conditionally* convergent spectral sequence converges strongly once R¹lim_r E_r = 0 ([Boardman 1999, Thm 7.3](https://ncatlab.org/nlab/show/conditional+convergence+of+spectral+sequences); primary source: Boardman's 1999 preprint *Conditionally convergent spectral sequences* (the uio.no copy linked from nLab returned 404 on 2026-12-09, so cite the theorem through the nLab page)). Whole-plane and Adams-type spectral sequences are where this matters; first-quadrant ones converge strongly.

## What a spectral sequence does not determine

- **Additive extensions.** E∞ gives gr H^n. Z/4 and Z/2 ⊕ Z/2 have the same associated graded. Settle by an independent computation (a different spectral sequence, a known abutment, a cellular model, a transfer, an explicit cocycle), never by "the simplest choice".
- **Multiplicative extensions.** For a multiplicative spectral sequence (Serre and LHS in cohomology with ring coefficients; d_r are derivations) E∞ ≅ gr H^* as rings. A product that vanishes in E∞ can be nonzero in H^* in higher filtration.
- **Maps.** A map of spectral sequences that is an isomorphism on some E_r is an iso on the abutments only under convergence (comparison theorem); a map of abutments is not determined by its E∞ shadow.
- **Edge maps and low degrees.** In Serre cohomology E₂^{p,0} → H^p(E) is pullback from the base and H^n(E) → E₂^{0,n} is restriction to the fibre; transgression is d_{n+1}: E^{0,n} → E^{n+1,0}. The five-term sequence 0 → E₂^{1,0} → H¹ → E₂^{0,1} → E₂^{2,0} → H² is exact with no further hypothesis (inflation–restriction for LHS).
- **Signs of differentials.** d₂ formulas (e.g. d₂ = cup with the extension class in LHS) hold up to a convention-dependent sign; this changes no rank over F₂ and can matter elsewhere.

## Degeneration criteria that are actually theorems

- Sparsity: all of E₂ in even total degree, or rows/columns spaced so that every d_r lands in zero.
- Leray–Hirsch: H^*(E) → H^*(F) surjective (fibre totally non-homologous to zero) with field coefficients makes Serre collapse at E₂.
- Dimension count: total dimension of E₂ equals that of a known abutment.
- Products with field coefficients: Künneth collapse for G = N × Q in LHS. A split (semidirect) extension guarantees only that the bottom row E₂^{*,0} survives, not degeneration.
- Comparison: a map to a degenerate spectral sequence that is injective on E₂ forces the source differentials to vanish.

Not a criterion: "E₂ looks like the expected answer". The next example has identical E₂ pages and different abutments.

## Worked check: LHS for C₂ → G → C₂ over F₂

For both extensions E₂^{p,q} = H^p(C₂; H^q(C₂; F₂)) = F₂ for all p, q ≥ 0, so the total degree n part of E₂ has dimension n + 1. For C₂ × C₂ it degenerates; for C₄ the transgression d₂: E₂^{0,1} → E₂^{2,0} is multiplication by the nonzero extension class and leaves one class per degree. The code computes H^n(G; F₂) from the inhomogeneous bar complex and asserts both outcomes.

```python
import itertools
import numpy as np

def rank_f2(A):
    A = A.copy() % 2; r = 0
    for c in range(A.shape[1]):
        piv = next((i for i in range(r, A.shape[0]) if A[i, c]), None)
        if piv is None: continue
        A[[r, piv]] = A[[piv, r]]
        for i in range(A.shape[0]):
            if i != r and A[i, c]: A[i] ^= A[r]
        r += 1
    return r

def cohom_dims_f2(elems, mul, top):
    idx = {n: {t: i for i, t in enumerate(itertools.product(elems, repeat=n))} for n in range(top + 2)}
    def delta(n):                                   # trivial action: alternating face sum mod 2
        D = np.zeros((len(idx[n + 1]), len(idx[n])), dtype=np.uint8)
        for g, row in idx[n + 1].items():
            faces = [g[1:]] + [g[:i] + (mul(g[i], g[i + 1]),) + g[i + 2:] for i in range(n)] + [g[:-1]]
            for t in faces:
                D[row, idx[n][t]] ^= 1
        return D
    rk = [rank_f2(delta(n)) for n in range(top + 1)]
    return [len(idx[n]) - rk[n] - (rk[n - 1] if n else 0) for n in range(top + 1)]

c4 = cohom_dims_f2(range(4), lambda a, b: (a + b) % 4, 3)
v4 = cohom_dims_f2([(a, b) for a in range(2) for b in range(2)],
                   lambda g, h: ((g[0] + h[0]) % 2, (g[1] + h[1]) % 2), 3)
assert v4 == [1, 2, 3, 4]      # E2 = E_infinity
assert c4 == [1, 1, 1, 1]      # d2 nonzero: same E2, different abutment
```

The bar complex has |G|ⁿ cochains in degree n; at real sizes use a minimal resolution (HAP, `p_group_cohomology` in `math-group-theory`).

## Software

- Kenzo (effective homology; Romero–Rubio–Sergeraert, "Computing spectral sequences", listed at [nLab](https://ncatlab.org/nlab/show/spectral+sequence)) computes pages and differentials of filtered complexes with effective homology, including Serre and Eilenberg–Moore for simplicial sets. Not run here: doc-level only.
- For a finite filtered complex, compute every page directly: E_r^p = Z_r^p / B_r^p from ranks of the filtered differential (exact linear algebra, Sage or python-flint). This is the certificate for a claimed differential in a finite model.
- Adams E₂ charts: use published Ext charts with their date and version and treat a chart differential as a citation, not a computation.
