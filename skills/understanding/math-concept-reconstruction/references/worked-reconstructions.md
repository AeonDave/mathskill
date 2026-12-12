# Worked reconstructions of definitions from their uses

Each case runs the moves of the entry point: design theorem, minimal axioms with one witness per deleted axiom, pinning examples, the equivalent form that proofs consume, and where to read motivation at research level. Use them as templates: the shape of the argument transfers, the content does not.

## Sheaf (topology, algebraic geometry)

- **Uses.** Define global objects by local conditions (continuous, holomorphic, regular functions; sections of bundles; solutions of a PDE); decide whether local solutions glue; measure the obstruction by cohomology.
- **Design theorem.** For every open cover {Uᵢ} of U, the sequence F(U) → ∏ F(Uᵢ) ⇉ ∏ F(Uᵢ ∩ Uⱼ) is an equalizer: a compatible family of local sections comes from exactly one section on U. ([Stacks, tag 006S](https://stacks.math.columbia.edu/tag/006S), Definition 6.7.1.)
- **Minimal axioms with witnesses.** The equalizer splits into *locality* (injectivity of the first map) and *gluing* (exactness in the middle).
  - Gluing fails, locality holds: bounded continuous functions on ℝ. Cover ℝ by (−n, n); f(x) = x is bounded on each piece, the pieces agree on overlaps, and no bounded global function restricts to them. Also the constant presheaf U ↦ A (A with two elements, F(∅) a singleton) on two disjoint opens: two different values do not glue to a constant. Keep F(∅) = A and locality fails too, on the empty cover of ∅ ([Stacks, tag 006S](https://stacks.math.columbia.edu/tag/006S), Remark 6.7.2).
  - Locality fails, gluing holds: on X = ℝ set F(X) = ℤ and F(U) = 0 for U ≠ X, with zero restrictions. Every compatible family on a cover by proper opens is zero and glues to 0, but the cover {(−∞, 1), (0, ∞)} cannot tell 1 ∈ F(X) from 0.
- **Discriminating example (why cohomology is forced).** On ℂ* the exponential map O → O* is surjective as a map of sheaves (logarithms exist locally) but not on global sections: z has no global logarithm. The failure is measured by H¹(ℂ*, ℤ) ≅ ℤ in the long exact sequence of 0 → ℤ → O → O* → 0 (with ℤ → O being n ↦ 2πin). Global sections are left exact only; this is the use that makes derived functors the right next definition (`math-homological-algebra`).
- **Universal property.** Sheafification is left adjoint to the inclusion of sheaves in presheaves; proofs use the adjunction and the fact that it preserves stalks.
- **Motivation.** [nLab: sheaf](https://ncatlab.org/nlab/show/sheaf) (beware: ∞-sheaves nearby); MathOverflow [45212](https://mathoverflow.net/questions/45212) (sheaf versus presheaf, sheafification) and [302934](https://mathoverflow.net/questions/302934) (why sheaves matter, topos viewpoint); Leray's original closed-set definition in [462672](https://mathoverflow.net/questions/462672).

## Ultrafilter (logic, topology, combinatorics)

- **Uses.** Limits of arbitrary bounded sequences; ultraproducts and nonstandard models; compactness theorem of first-order logic; Stone–Čech compactification βℕ; colouring theorems (Hindman) via idempotent ultrafilters.
- **Design theorem.** A notion of "almost all n" for which every bounded real sequence has a unique limit lim_U xₙ, linear, multiplicative and order-preserving; equivalently a finitely additive {0,1}-valued measure on *all* subsets of ℕ. For ultraproducts the design theorem is Łoś's theorem: a first-order sentence holds in ∏ Mₙ/U iff it holds in U-almost every Mₙ.
- **Minimal axioms with witnesses.** Filter axioms (upward closed, closed under finite intersection, ∅ excluded) plus maximality (A or ℕ∖A belongs).
  - Maximality fails: the Fréchet filter of cofinite sets contains neither the evens nor the odds, and the sequence (−1)ⁿ has no limit along it.
  - The axioms hold but the object is useless: a principal ultrafilter {A : 5 ∈ A} gives lim_U xₙ = x₅ and an ultraproduct isomorphic to one factor. Non-principal ultrafilters on ℕ exist by the ultrafilter principle, a weak form of the axiom of choice; without some choice it is consistent that every ultrafilter is principal ([nLab: ultrafilter](https://ncatlab.org/nlab/show/ultrafilter)).
- **Pinning example.** lim_U (−1)ⁿ equals 1 or −1 according to whether U contains the evens: the limit exists for every U and depends on U. No non-principal ultrafilter can be written down explicitly, so any computation must be U-independent.
- **Equivalent form proofs consume.** Compact Hausdorff spaces are exactly the algebras of the ultrafilter monad (Manes' theorem, stated on the nLab page): "every ultrafilter converges to a unique point" is compact + Hausdorff in one axiom.
- **Motivation.** Tao, [Ultrafilters, nonstandard analysis, and epsilon management](https://terrytao.wordpress.com/2007/06/25/ultrafilters-nonstandard-analysis-and-epsilon-management/) (2007): ultrafilters as a device that converts asymptotic ε-δ bookkeeping into exact statements.

## Sobolev space (analysis, PDE)

- **Uses.** Weak formulations: find u with B(u, v) = F(v) for all test v; the direct method in the calculus of variations; regularity and embedding theorems.
- **Which completion?** For homogeneous Dirichlet data close C_c^∞(Ω) in H¹ to obtain H¹₀(Ω). On bounded Ω, Poincaré makes the gradient norm equivalent there. Closing unrestricted smooth functions loses the boundary condition. The constant 1 on (0,1) has zero energy and trace 1. [Hunter, §§3.6, 3.9](https://www.math.ucdavis.edu/~hunter/pdes/ch3.pdf)
- **Which existence proof?** For a bounded coercive bilinear form on a real Hilbert space and bounded linear F, [Lax–Milgram, Thm. 4.20](https://www.math.ucdavis.edu/~hunter/pdes/ch4.pdf) gives a unique solution even without symmetry. Minimizing B(u,u)/2 − F(u) sees only the symmetric part of B. Do not lose a skew term by switching proofs.
- **Two definitions, one space.** H^{k,p}: completion of smooth functions in the W^{k,p} norm. W^{k,p}: L^p functions with weak derivatives in L^p. They coincide for 1 ≤ p < ∞ on every open set ([Meyers–Serrin, "H = W", PNAS 1964](https://doi.org/10.1073/pnas.51.6.1055)); boundary regularity matters only for approximation by functions smooth up to the boundary and for traces and extensions.
- **Critical exponent.** On the unit disk in ℝ² the unbounded u(x) = log(1 − log|x|) belongs to H¹. The energy calculation below only uses the punctured disk. To identify the weak gradient, integrate against a smooth compactly supported test function off radius ρ. The inner boundary term is O(ρ log(1−log ρ)) → 0, so no point contribution was missed.
- **Motivation.** Tao, [245C Notes 4: Sobolev spaces](https://terrytao.wordpress.com/2009/04/30/245c-notes-4-sobolev-spaces/) (2009), including the scaling heuristics that predict every embedding exponent: test the inequality on u(λx) and on sums of separated bumps before believing it.

```python
# u(x) = log(1 - log|x|) on the unit disk B of R^2 lies in W^{1,2}(B) but is unbounded at 0.
import sympy as sp, mpmath as mp
r = sp.symbols('r', positive=True)
u = sp.log(1 - sp.log(r))
energy = sp.integrate(sp.diff(u, r)**2 * 2*sp.pi*r, (r, 0, 1))   # integral of |grad u|^2 in polar coordinates
assert sp.simplify(energy - 2*sp.pi) == 0
# squared L^2 norm after r = e^(1-t): the integrand log(t)^2 e^(2(1-t)) decays exponentially
l2 = mp.quad(lambda s: 2*mp.pi*mp.log(s)**2*mp.e**(2*(1 - s)), [1, mp.inf])
assert 0.66 < l2 < 0.67
assert sp.limit(u, r, 0, '+') == sp.oo
assert sp.limit(r*u, r, 0, '+') == 0
```

## Stable homotopy group (algebraic topology)

- **Uses.** Dimension-independent homotopy computations; framed cobordism (Pontryagin–Thom: πₖˢ is the group of framed k-manifolds up to framed cobordism); generalized (co)homology theories and spectra.
- **Design theorem.** Homotopy groups lack excision; homology has it. Freudenthal's suspension theorem makes π_{n+k}(Sⁿ) independent of n once n ≥ k + 2, and in that range cofibre sequences give long exact sequences: stabilization is the cheapest way to make homotopy behave like a homology theory.
- **Pinning example.** π₃(S²) ≅ ℤ (Hopf map) is unstable; suspension sends it onto π₄(S³) ≅ ℤ/2 = π₁ˢ. A claim proved for stable groups does not transfer to π_{n+k}(Sⁿ) with n < k + 2.
- **Universal property.** Spectra are the stabilization of spaces; Σ^∞ is left adjoint to Ω^∞, and stable groups are homotopy groups of the sphere spectrum.
- **Motivation.** [nLab: homotopy groups of spheres](https://ncatlab.org/nlab/show/homotopy+groups+of+spheres) (stabilization by Freudenthal, the framed-bordism description, tables); for computations route to `math-homological-algebra` and `math-topology`.

## Reusing the pattern

For a new definition D, fill in: uses (three theorems with D as hypothesis) → design theorem → one witness per axiom → a surprising admitted example → the equivalent form the target proof uses, with its scope → universal property if D is a construction. If no witness exists for some axiom, test whether it is redundant before teaching it as essential.
