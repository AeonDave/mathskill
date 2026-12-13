# Quasi-isometry invariants, growth, amenability, property (T), rigidity

## Quasi-isometry: separate with invariants, identify with rigidity theorems

Finitely generated groups G, H with finite generating sets; Švarc–Milnor makes a group QI to any proper geodesic space it acts on properly and cocompactly, and to each finite-index subgroup.

| Invariant | Values / test | Notes |
|---|---|---|
| Number of ends | 0 (finite), 1, 2 (virtually ℤ), ∞ | [Stallings, Theorem 2.1](https://math.uchicago.edu/~dannyc/courses/3manifolds_2014/3_manifolds_notes.pdf#page=7) gives >1 iff a nontrivial splitting over a finite group. C₂∗C₂ splits but has two ends since it contains ℤ with index two |
| Growth type | polynomial of degree d, intermediate, exponential | Polynomial degree d is a QI invariant and an integer (Bass–Guivarc'h, below) |
| Hyperbolicity; Gromov boundary | hyperbolic or not; ∂G up to homeomorphism | Boundary S¹ ⇔ virtually a closed surface group (or Fuchsian) — classical (Tukia, Gabai, Casson–Jungreis) |
| Amenability | Følner, Kesten | QI invariant |
| Finite presentability; Dehn function up to ≃ | | ℤ² has quadratic, hyperbolic linear, Baumslag–Solitar BS(1,2) exponential |
| Asymptotic dimension, property A | | Coarse invariants used for Novikov/Baum–Connes |

- Property (T) is **not** a QI invariant ([de Cornulier–Stalder–Valette, arXiv:1403.5446, intro](https://arxiv.org/abs/1403.5446)); do not transfer it along a QI. (The example usually quoted, a lattice in the universal cover of Sp(2n,ℝ), n ≥ 2, with (T) and QI to the base lattice times ℤ, was not source-checked here.) It does pass to quotients and to finite-index subgroups and overgroups.
- Agreement of all invariants above proves nothing. Rigidity theorems that identify: QI to ℤⁿ ⇒ virtually ℤⁿ (Gromov + Bass–Guivarc'h); QI to a free group of rank ≥ 2 ⇒ virtually free (Stallings + Dunwoody accessibility).

## Growth

| Situation | Theorem | What it decides |
|---|---|---|
| Polynomial growth | Gromov: virtually nilpotent. Finitary form (Shalom–Tao): if \|B(R₀)\| ≤ R₀^d for one R₀ > exp(exp(C d^C)), G is virtually nilpotent of step < C^d ([arXiv:0910.4148](https://arxiv.org/abs/0910.4148), abstract) | A single ball bound suffices in principle, but R₀ is astronomically large: never conclude from feasible BFS |
| Virtually nilpotent, degree | Bass–Guivarc'h: d = Σ_k k · rank(γ_k G/γ_{k+1} G) | Heisenberg group: 1·2 + 2·1 = 4 |
| Solvable (or virtually solvable) | Milnor–Wolf: polynomial iff virtually nilpotent, otherwise exponential | No intermediate growth among solvable groups |
| Linear over a field | Tits alternative: virtually solvable or contains F₂ | Linear groups have no intermediate growth |
| Intermediate growth | First Grigorchuk group: lim log log v(n)/log n = α₀ = log 2/log λ₀ ≈ 0.7674, λ₀ the positive root of X³ − X² − 2X − 4 ([Erschler–Zheng, arXiv:1802.09077](https://arxiv.org/abs/1802.09077), abstract; Invent. Math. 219 (2020) 1069–1155) | Settles the exponent; earlier bounds were only upper/lower estimates |
| Gap conjecture (Grigorchuk) | Growth below e^{√n} ⇒ polynomial; reduced to simple and residually finite groups ([Grigorchuk, arXiv:1202.6044](https://arxiv.org/abs/1202.6044), abstract) | Open as stated there (2012); re-check before citing |

- Exponential growth certificate: two elements generating a free subsemigroup, or a free subgroup. Growth rate lim |S(n)|^{1/n} depends on the generating set; exponential vs not does not.
- Uniform exponential growth (a lower bound on the growth rate uniform over generating sets) is a separate, stronger property; do not infer it from exponential growth for one generating set.

## Amenability

- Criteria: Følner sets (|FS Δ F| < ε|F|); Kesten: the spectral radius of the simple random walk on a symmetric generating set equals 1 iff amenable; equivalently return probabilities p_{2n}(e,e) decay subexponentially. Containing F₂ ⇒ nonamenable.
- Elementary amenable (closure of finite and abelian groups under subgroups, quotients, extensions, directed unions) is strictly smaller: the Grigorchuk group has intermediate growth, hence is amenable and not elementary amenable.
- No F₂ does not imply amenable (Ol'shanskii, Adian; finitely presented examples by Ol'shanskii–Sapir). Thompson's group F: status, including a 2026 nonamenability preprint claim, is tracked in `math-group-theory` (infinite-groups reference); cite it as a claim until refereed.
- Numerics: Følner ratios or return probabilities on a ball are evidence only. A proof of nonamenability is a paradoxical decomposition, a free subgroup, a spectral gap bound, or property (T) on an infinite group.

## Property (T)

Decision facts (Bekka–de la Harpe–Valette level, used constantly):
- (T) ⇒ finitely generated, finite abelianization. Infinite amenable groups, groups acting properly on a tree or a CAT(0) cube complex (Haagerup), and groups with a finite-index subgroup surjecting onto ℤ fail (T).
- **Ozawa's criterion** ([as stated in KNO, Thm 3](https://arxiv.org/abs/1712.07167)): G = ⟨S⟩, Δ = \|S\| − Σ_{s∈S} s ∈ ℝG. G has (T) iff Δ² − λΔ = Σ ξ_i*ξ_i for some λ > 0 and finitely many ξ_i ∈ ℝG. This turns (T) into a finite semidefinite program on a ball; the certificate workflow is in `computation-in-ggt.md`.

Status (as of the sources below; re-check):

| Group | (T)? | Source |
|---|---|---|
| SL_n(ℤ), n ≥ 3 | Yes; explicit Kazhdan constant lower bounds improved for n > 6 | [Kaluba–Kielak–Nowak, arXiv:1812.03456](https://arxiv.org/abs/1812.03456), abstract |
| Aut(F₅) | Yes, computer-assisted; κ(SAut(F₅), transvections) > 0.18 | [Kaluba–Nowak–Ozawa, Math. Ann. 375 (2019), arXiv:1712.07167](https://arxiv.org/abs/1712.07167), Thm 1 |
| Aut(F_n), n ≥ 6 | Yes, computer-assisted, with explicit Kazhdan-constant lower bounds for SAut(F_n) | KKN, abstract; Annals of Math. 193 (2021) 539–562 |
| Aut(F₄) | Yes, via a simplified SDP using strong duality | [Nitsche, arXiv:2009.05134](https://arxiv.org/abs/2009.05134), abstract (2020) |
| Aut(F_n), all but finitely many n | Computer-free proof | [Nitsche, arXiv:2312.13917](https://arxiv.org/abs/2312.13917) (2023) |
| Aut(F₂), Aut(F₃) | No: Aut(F₂) ↠ Out(F₂) ≅ GL₂(ℤ), virtually free; Aut(F₃) ↠ Out(F₃), virtually residually torsion-free nilpotent (McCool), and Aut(F₃) is large (Grunewald–Lubotzky) | [KKN, §1](https://arxiv.org/abs/1812.03456) |
| Out(F_n), n ≥ 4 | Yes, as a quotient of Aut(F_n) | follows from the rows above |
| Random groups, density > 1/3 | Yes w.h.p. (Żuk) | cited in [Ollivier, intro](https://arxiv.org/abs/math/0301187) |

KNO record a failed attempt for Aut(F₄) on the ball of radius 2 (spectral gap too small to certify, or a larger ball needed): an SDP that returns λ ≈ 0 is inconclusive, not a disproof.

## Rigidity theorems as tools

- Mostow: for n ≥ 3, finite-volume complete hyperbolic n-manifolds with isomorphic fundamental groups are isometric. So volume and every geometric invariant are group invariants; compute them (SnapPy, `math-low-dimensional-topology`) to separate 3-manifold groups. Fails in dimension 2 (Teichmüller space).
- Bieberbach: a crystallographic group in dimension n contains ℤⁿ as a maximal abelian normal subgroup of finite index, and there are finitely many up to isomorphism in each dimension (219 space groups in dimension 3, 230 counting enantiomorphic pairs separately). A torsion-free one is the fundamental group of a flat manifold. GAP's `cryst`/`carat` packages handle these (not in the lab: doc-level only).
- Superrigidity (Margulis) and QI rigidity of lattices are the tools for higher-rank lattices; they need the lattice to be irreducible and the real rank ≥ 2.

## A word invisible to every finite quotient

The [September 2026 declaration](https://github.com/openai/math/blob/0a7d702ba75d/lean/OAI/GroupTheory/Hyperbolic/Main.lean#L7-L16) exhibits a torsion-free word-hyperbolic group failing residual finiteness. Hyperbolicity alone therefore cannot justify a search for a separating finite quotient. The cubulated case has extra hypotheses. Separate two obligations about a candidate word. Prove that the relations kill it **in every finite image**, and exhibit an action, normal form or geometric criterion proving it survives in the group.

Small independent test for `⟨a,t | ta²t⁻¹=a³⟩`. In a finite image a has order m with `m/gcd(m,2)=m/gcd(m,3)`, hence coprime to 6. Thus t normalizes ⟨a⟩, so the commutator of a and `b=tat⁻¹` dies. To prove it nontrivial, act on Z×N₀. Let a increment the first coordinate. Map the 2-step tracks to 3-step tracks by preserving the track number and the position q along the track.

```python
def a(x): return x[0]+1,x[1]
def change(x,m,n):
    z,i = x
    q,r = divmod(z,m)
    j,s = divmod(m*i+r,n)
    return n*q+s,j
def t(x): return change(x,2,3)
def b(x): return t(a(change(x,3,2)))
for z in range(-10,11):
    x = z,4
    assert change(t(x),3,2)==x and t(a(a(x)))==a(a(a(t(x))))
x = (0,0)
assert a(b(x))==(2,0) and b(a(x))==(3,0)
```

Swapping m,n inverts the change by uniqueness of the two divisions. Increasing z by 2 increments q and leaves the track fixed, proving the relator everywhere. This example tests the quotient argument independently of hyperbolicity.

## From a rank bound to many invisible words

Adapt the [rectangle trace calculation](https://github.com/openai/math/blob/0a7d702ba75d/preprints/a-torsion-free-hyperbolic-group-that-is-not-residually-finite-September-23-2026/build/sections/construction.tex#L175-L229). Put an r×s array of group labels into an action on D points, r,s≥2, yielding a block matrix Y of permutation matrices P_ij. For i≠k and j≠l let f be the **average fraction of fixed points** of `P_ij P_kj⁻¹ P_kl P_il⁻¹` over ordered rectangles. With G=YYᵀ,

`tr G=rsD, tr(G²)=rsD [r+s−1+(r−1)(s−1)f]`.

Expand the trace. Equal rows or columns contribute D each, with their intersection counted once. All other terms count fixed points. Cauchy–Schwarz on the nonzero eigenvalues gives

`rank_R Y ≥ rsD / [r+s−1+(r−1)(s−1)f]`.

In the regular action of a finite image f is exactly the fraction of collapsed rectangles. If a separate factorization proves `rank_R Y≤ρD` for **every** such image, at least the fraction `(rs/ρ−r−s+1)/((r−1)(s−1))` lies in the intersection of all finite-index normal subgroups. Indeed, take one separating quotient for each rectangle separable anywhere and use the finite image of their product. Count with multiplicity and verify which words were nonidentity in the original group before concluding non-residual finiteness.

For a nonregular action even a faithful permutation representation can break the estimate with f set to zero. Take r=s=2, all blocks I₅ except the bottom right, a transposition P. Then `rank Y=5+rank(P−I)=6`. Every rectangle is nonidentity, but f=3/5. Omitting f would demand rank at least 7. For prime p>min(r,s), the [minor bound](https://github.com/openai/math/blob/0a7d702ba75d/preprints/a-torsion-free-hyperbolic-group-that-is-not-residually-finite-September-23-2026/build/sections/construction.tex#L183-L202) gives `rank_R Y≤2 rank_Fp Y`, transposing to use the smaller row norm. The trace estimate itself can fail for small p. Index i,j,x by F₄, use addition by XOR and take P_ij(x)=x+ij. Each genuine rectangle translates by (i−k)(j−l)≠0, so f=0.

```python
from sympy import Matrix, GF
from sympy.polys.matrices import DomainMatrix

def mul(x,y):  # nonzero elements 1,t,t² in that order, t²=t+1
    return 0 if x*y==0 else 1+(x+y-2)%3

ix = [(i,x) for i in range(4) for x in range(4)]
Y = Matrix([[int(y == x^mul(i,j)) for j,x in ix] for i,y in ix])
assert Y.rank()==13 and DomainMatrix.from_Matrix(Y).convert_to(GF(2)).rank()==9
assert 9*7 < 64 <= 13*7
```

Here 9 falls below the real lower bound 64/7. See `math-number-theory` on simultaneous divisibility of minors.

## Other questions

- Gap conjecture on growth: open per [Grigorchuk 2012](https://arxiv.org/abs/1202.6044).
- Amenability of Thompson's F: see `math-group-theory`.
- Kourovka notebook problems: cite edition and arXiv version as described in `math-group-theory`.
