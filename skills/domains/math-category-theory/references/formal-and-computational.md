# Checking categorical claims: mathlib, string diagrams, tools, enumeration

The Lean workflow and search belong to `lean4`, statement fidelity to `math-lean-formalization`; this file says what the category theory library contains and where it bites. Runs below: Lean 4.37.0-rc2 with mathlib commit `0c200c9` (2026-12-03), lab, 2026-12-09.

## mathlib's category theory library

| Concept | Name (verified by `#check` in the lab run) |
|---|---|
| Adjunction, hom bijection | `F ⊣ G`, `Adjunction.homEquiv : (F.obj X ⟶ Y) ≃ (X ⟶ G.obj Y)` |
| General / special AFT | `isRightAdjoint_of_preservesLimits_of_solutionSetCondition`, `isRightAdjoint_of_preservesLimits_of_isCoseparating` (needs `WellPowered`, `LocallySmall`, a small coseparating `ObjectProperty`) |
| Locally presentable | `IsLocallyPresentable`, `IsAccessibleCategory`, `IsCardinalLocallyPresentable` (`Mathlib/CategoryTheory/Presentable/`) |
| Kan extensions | `Functor.LeftExtension`, `Functor.lan`, `Functor.LeftExtension.IsPointwiseLeftKanExtension` (an `IsColimit` of the cocone at each `Y`; the short name `LeftExtension.…` needs `open Functor`) |
| Monads, Beck | `Monad.Algebra`, `Monad.monadicOfHasPreservesReflectsGSplitCoequalizers`, crude form `Monad.monadicOfHasPreservesReflexiveCoequalizersOfReflectsIsomorphisms` |
| Monoidal, bicategory, abelian | `MonoidalCategory`, `BraidedCategory`, `Bicategory`, `Abelian` |
| Sheaves, condensed | `Sheaf J A`, `CondensedSet : Type (u+2)`, `Mathlib/Condensed/Light/` |
| Simplicial | `SSet`, `SSet.Quasicategory`; folders `AlgebraicTopology/Quasicategory/`, `ModelCategory/` |

Universe rules that change statements:
- `Category.{v, u} C`: objects in `Type u`, homs in `Type v`. `SmallCategory C` means `v = u` with C : Type u; `LargeCategory` means homs in `Type u` and objects in `Type (u+1)`.
- `Type u` has `HasLimitsOfSize.{u, u}` and `HasColimitsOfSize.{u, u}` (both found by `inferInstance`), not limits indexed by `Type (u+1)`; the exact criterion is `Limits.Types.hasLimit_iff_small_sections : HasLimit F ↔ Small.{u} F.sections` (`Types.` alone resolves only after `open Limits`).
- `Monad.monadicOfHasPreservesReflectsGSplitCoequalizers` takes `C` and `D` with the same hom universe `u_1`; Beck for functors between categories of different hom universes needs a `ULift`/`ShrinkHoms` step first (a natural suggestion: `ShrinkHoms.{u} : Type u → Type u` exists; that use of it is untested).
- The AFT lemmas are parametrized by a size `w`: `HasLimitsOfSize.{w, w} D`, `LocallySmall.{w}`. Instantiating `w` wrongly yields a true but useless statement.
- (∞,1)-category theory at HTT level is not in mathlib on the date above: `AlgebraicTopology/Quasicategory/` holds the definition, inner fibrations, strict Segal, two-truncated quasi-categories and a homotopy category, and `AlgebraicTopology/ModelCategory/` the general model-category machinery; a grep of Mathlib finds no `JHom` (mapping spaces) and no `ModelQuasi` (Joyal model structure). The ∞-cosmos blueprint is a separate project (`higher-categories-and-toposes.md`).

Coherence tactics: `monoidal` closes equations between structural morphisms (pentagon verified); `coherence` still closes them but warns "Usually, use `monoidal` or `bicategory` instead"; on `(β_ X X).hom = 𝟙 _` `monoidal` stops with an unsolved goal and `coherence` reports with "`coherence` tactic failed, non-structural morphisms don't match", the correct verdict (σ_{X,X} ≠ id in general).

```lean
import Mathlib
open CategoryTheory MonoidalCategory

example {C : Type*} [Category C] [MonoidalCategory C] (W X Y Z : C) :
    (α_ W X Y).hom ▷ Z ≫ (α_ W (X ⊗ Y) Z).hom ≫ W ◁ (α_ X Y Z).hom
      = (α_ (W ⊗ X) Y Z).hom ≫ (α_ W X (Y ⊗ Z)).hom := by monoidal
```

(Same statement checked in the lab run, no error.)

## String diagrams: what they prove

Equational soundness and completeness for each doctrine (Selinger, [arXiv 0908.3347](https://arxiv.org/abs/0908.3347), 2009, citing Joyal–Street):

| Doctrine | Diagrams equal up to | Selinger |
|---|---|---|
| Monoidal | planar isotopy | Thm 3.1; Caveat 3.2: proof covers progressive (recumbent) isotopy only |
| Braided | isotopy in 3 dimensions | Thm 3.7; Caveat 3.8: isotopies again progressive |
| Symmetric | isomorphism of diagrams (ambient isotopy in 4D) | Thm 3.12 |
| Compact closed, traced, dagger variants | listed per doctrine | Thms 4.33, 5.22, 7.3 ff. |

Consequences: a diagrammatic proof is valid only in the doctrine whose moves it uses (crossing a wire through another needs braided; sliding a box around a cap needs pivotal/autonomous structure). Equality of diagrams says nothing about non-structural equations between named boxes; those must be applied as rewrite steps.

## Tools

- **Catlab.jl** (AlgebraicJulia; release v0.17.7, 2026-11-24, [GitHub](https://github.com/AlgebraicJulia/Catlab.jl)): finitely presented categories (`FinCat`, `ob_generators`, `hom_generators`, `is_free`), naturality checks (`is_natural`, `naturality_failures`), C-sets with limits/colimits, functorial data migration `migrate`, `chase` ([API docs](https://algebraicjulia.github.io/Catlab.jl/stable/apis/categorical_algebra/)). Doc-verified only: Julia is not in the lab.
- **homotopy.io** (browser proof assistant for finitely presented semistrict globular n-categories, [arXiv 2402.13179](https://arxiv.org/abs/2402.13179), 2024; Rust/WASM repo `homotopy-io/homotopy-rs` pushed 2026-12-06): successor of **Globular** ([arXiv 1612.01093](https://arxiv.org/abs/1612.01093)). Its semistrict model is weaker than full weak n-categories in general; a proof there is a proof in that model. Doc-verified only.
- **Barrier**: whether two composites agree in a finitely presented category is undecidable in general (a finitely presented monoid is a one-object category; Post's undecidable semigroup word problem, [summary](https://en.wikipedia.org/wiki/Word_problem_for_semigroups)). Knuth–Bendix completion decides it when it terminates; a timeout is no information.

## Enumeration on finite instances

A finite check certifies the claim for that instance only; it refutes a general claim when it fails. Represent objects as finite sets and morphisms as dicts; check every element, not a sample.

```python
# Free F2-vector space -| forgetful, on finite sets: Hom_Vect(F2^A, V) ~ Hom_Set(A, U V), natural in V.
from itertools import product
def vecs(n): return list(product((0, 1), repeat=n))
def add(u, v): return tuple((a + b) % 2 for a, b in zip(u, v))
def extend(phi):                                  # F(phi): the linear map F2^A -> V extending phi: A -> V
    def f(x):
        y = (0,) * len(phi[0])
        for b, v in zip(x, phi):
            if b:
                y = add(y, v)
        return y
    return {x: f(x) for x in vecs(len(phi))}
def basis(n): return [tuple(int(i == j) for j in range(n)) for i in range(n)]
A, V, W = 2, 3, 2                                 # |A| = 2 generators, V = F2^3, W = F2^2
phis = list(product(vecs(V), repeat=A))           # all functions A -> V
lin = [extend(p) for p in phis]                   # their linear extensions F2^A -> V
assert len(lin) == len({tuple(f[e] for e in basis(A)) for f in lin}) == len(vecs(V)) ** A == 64   # bijection
for hcols in list(product(vecs(W), repeat=V))[::13]:   # some linear h: V -> F2^W, by their columns
    h = extend(hcols)
    for p in phis:                               # naturality in V: F(h phi) = h F(phi)
        f = extend(p)
        assert extend([h[v] for v in p]) == {x: h[f[x]] for x in f}
e1, e3 = (1, 0, 0), (0, 0, 1)
s = {v: v for v in vecs(V)}
s[e1], s[(1, 1, 0)] = (1, 1, 0), e1               # swap e1 and e1+e2: a bijection fixing 0, not linear
assert s[add(e1, e3)] != add(s[e1], s[e3])
assert any(extend([s[v] for v in p]) != {x: s[extend(p)[x]] for x in vecs(A)} for p in phis)
assert len(lin) < len(vecs(V)) ** len(vecs(A))    # 64 < 8^4: Hom(FA, V) is not Set(UFA, UV)
```

```python
# Powerset monad: unit and associativity laws on |X| = 2, and its Eilenberg-Moore algebras
# on a 3-element set are exactly the 6 complete lattices (labelled 3-chains), not all 3^8 maps.
from itertools import chain, combinations, product
def P(xs):
    xs = list(xs)
    return [frozenset(c) for c in chain.from_iterable(combinations(xs, r) for r in range(len(xs) + 1))]
eta = lambda x: frozenset([x])
mu = lambda SS: frozenset().union(*SS)
Pmap = lambda f: (lambda S: frozenset(f(s) for s in S))
X = [0, 1]
for S in P(X):
    assert mu(eta(S)) == S == mu(Pmap(eta)(S))
for SSS in P(P(P(X))):                                 # all 2^16 elements
    assert mu(Pmap(mu)(SSS)) == mu(mu(SSS))
Y = [0, 1, 2]
PY, PPY = P(Y), P(P(Y))
count = 0
for vals in product(Y, repeat=len(PY)):
    a = dict(zip(PY, vals))
    if any(a[eta(y)] != y for y in Y):
        continue
    if all(a[frozenset(a[S] for S in SS)] == a[mu(SS)] for SS in PPY):
        count += 1
assert count == 6
```

Scaling: |P(P(P(X)))| = 2^(2^(2^n)), so the associativity check is exhaustive only for n ≤ 2; algebra enumeration costs n^(2^n) candidates. For larger instances check the laws on random elements (evidence, not proof) or prove them symbolically; for finite categories given by generators and relations use Catlab or a rewriting system.
