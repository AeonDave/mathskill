# Braids, mapping class groups, mapping tori

## Decision map
| Task | Tool and call | Trust | Barrier |
|---|---|---|---|
| Equality of braid words | Sage `BraidGroup(n)`, compare `b.left_normal_form()` (Garside normal form, via libbraiding) | Exact | none in practice |
| Conjugacy of braids, conjugator | Sage `a.is_conjugated(b)`, `a.conjugating_braid(b)`, `super_summit_set()` | Exact, worst case exponential in the summit set size | A polynomial conjugacy algorithm for B_n is not known; [Birman–Gebhardt–González-Meneses 2006](https://arxiv.org/abs/math/0605230) reduce the pseudo-Anosov case to rigid ultra summit sets of a small power |
| Nielsen–Thurston type of a braid | Sage `b.thurston_type()` → `'periodic'`, `'reducible'`, `'pseudo-anosov'` | Exact | |
| NT type, dilatation, invariant lamination of a mapping class on a punctured surface | flipper: `S = flipper.load('S_1_2'); h = S('a.b.C'); h.is_pseudo_anosov(); h.dilatation()` | Decision procedure; doc example gives `True`, `2.296630262` ([docs 0.15](https://flipper.readthedocs.io/en/latest/); Python 3.8–3.12 per PyPI 0.15.6) | Doc-verified, not in the lab |
| Word problem, NT type, conjugacy of periodic classes, curve-graph geodesics and translation length | curver: `S = curver.load(0, 5)`; `f.order()`, `f.is_conjugate_to(g)` | Bell–Webb polynomial-time algorithms ([2016](https://arxiv.org/abs/1609.09392)); the README says the constants make the NT implementation impractical | Doc-verified (PyPI 0.5.1) |
| Mapping torus of a word in Dehn twists | SnapPy's bundled Twister: `snappy.twister.Surface('S_1_1').bundle('aB')` returns a `Manifold`; flipper builds Agol's layered veering triangulation for pseudo-Anosov classes | Then verify as a 3-manifold | |

Real Sage 10.10 output (lab, 2026-12-09):

```sage
B = BraidGroup(3); s1, s2 = B.gens()
b = s1*s2^-1
b.thurston_type(), (s1^3).thurston_type(), (s1*s2).thurston_type()
# ('pseudo-anosov', 'reducible', 'periodic')
s1.is_conjugated(s2), (s1*s2).is_conjugated(s2*s1)   # (True, True)
s1.conjugating_braid(s2)                              # s1*s0
b.left_normal_form()                                  # (s0^-1*s1^-1*s0^-1, s1, s1*s0)
len(b.super_summit_set())                             # 4
```

Sage names generators `s0, s1, ...` in output even when you bind them as `s1, s2`.

## Certificates
- Pseudo-Anosov: by Thurston's hyperbolization of fibered manifolds, a mapping class on a hyperbolic surface is pseudo-Anosov iff its mapping torus is hyperbolic. So `bundle(word).verify_hyperbolicity()[0] == True` certifies pseudo-Anosov type independently of flipper; the verified isometry signature of the mapping torus is then a conjugacy invariant (unoriented signatures also identify h with h⁻¹). Lab: the once-punctured torus class `aB` gives the figure-eight complement (volume 2.02988321281931).
- Reducible: exhibit the invariant multicurve (flipper and curver return canonical curve systems); periodic: exhibit the order (`h^k` is the identity, checked by the word problem).
- Conjugacy: return the conjugator and check `c^-1 * a * c == b` by normal forms. A negative conjugacy answer from summit-set computation is exact but has no short certificate; record the software and version.

```python
import snappy
M = snappy.twister.Surface('S_1_1').bundle('aB')   # mapping torus on the once-punctured torus
assert M.is_isometric_to(snappy.Manifold('m004'))   # True is rigorous
assert M.verify_hyperbolicity()[0]                  # certifies the monodromy is pseudo-Anosov
```

(Lab, about 2 s; SnapPy inside Sage.)

## Pitfalls
- Braid convention: which crossing σᵢ denotes differs between programs and papers, so closures of the "same" word can be mirrors. Check with a chiral invariant (signature, HFK τ) before transferring results; see the chirality note in `knots-and-invariants.md`.
- Surfaces in Twister and flipper are named by genus and punctures (`S_1_1`, `S_1_2`) with tool-specific curve names (`a`, `b`, …; their examples use capitals for inverse twists). The same letter is a different curve in another tool: rebuild the word from the curve pictures.
- Dilatation λ of a pseudo-Anosov is an algebraic integer; log λ is the translation length in the Teichmüller metric. Minimal-dilatation claims need a search certificate over all classes of bounded word length, not a single example.
- Curve graph distances are computable (Bell–Webb, above), but a distance obtained by a heuristic path search is only an upper bound.

## Open-problem lists
- Kirby, *Problems in Low-Dimensional Topology* (1997 edition, [Kirby's page](https://math.berkeley.edu/~kirby/)): standard numbering; check for later solutions (1.69(B) answered by [Brittenham–Hermiller 2025](https://arxiv.org/abs/2506.24088)).
- The "K3" problem list cited as Problem 1.12(d) by [Ren 2026](https://arxiv.org/abs/2604.02672) is newer; quote problems with the list's own date.
