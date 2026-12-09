# Applied and computational topology

GUDHI, Ripser, giotto-tda and Perseus were not installable in this environment (Windows Python and the lab, 2026-12-09): every call below is doc-verified against the linked documentation or source. The Python example uses NumPy and SciPy only.

## Stability: which distance, which constant

| Input | Theorem | Bound | Hypotheses |
|---|---|---|---|
| Two functions f, g on one space | [Cohen-Steiner–Edelsbrunner–Harer 2007](https://doi.org/10.1007/s00454-006-1276-5) | d_B(Dgm f, Dgm g) ≤ ‖f − g‖_∞ | Tame continuous functions on a triangulable space |
| Two persistence modules | Isometry theorem ([Lesnick, arXiv 1106.5305](https://arxiv.org/abs/1106.5305), FoCM 2015) | d_I = d_B for 1-parameter modules | Pointwise finite-dimensional; for multiparameter modules no barcode exists and d_I is the universal stable distance over prime fields |
| Two metric spaces (point clouds) | [Chazal–de Silva–Oudot, arXiv 1207.3885](https://arxiv.org/abs/1207.3885), Thm 5.2 | d_B ≤ 2 d_GH for Rips and for Čech | Totally bounded metric spaces; Rips(X, a) = simplices of diameter ≤ a |

- Convention trap: GUDHI's Rips filtration value is the diameter; "some people define the Rips complex using a bound of 2α … filtration values which are half of ours" ([GUDHI Rips docs](https://gudhi.inria.fr/python/latest/rips_complex_user.html)). Halving the filtration halves bars and the constant; state the convention with any numeric threshold.
- Stability is an upper bound on change. It does not say a long bar is a feature of the underlying space, nor that equal diagrams mean isometric inputs.
- Recovering the homology of a submanifold from a sample needs a density condition relative to the reach: [Niyogi–Smale–Weinberger 2008](https://doi.org/10.1007/s00454-008-9053-2) give sample sizes for the union of balls to deformation retract onto the manifold with high probability.

```python
import numpy as np
from scipy.spatial.distance import pdist, squareform

def h0_deaths(X):
    """Finite H0 bars [0, d) of the Vietoris-Rips filtration (edge enters at its length) = Kruskal MST edge lengths."""
    D = squareform(pdist(X)); n = len(X)
    parent = list(range(n))
    def find(i):
        while parent[i] != i:
            parent[i] = parent[parent[i]]; i = parent[i]
        return i
    iu = np.triu_indices(n, 1)
    deaths = []
    for k in np.argsort(D[iu], kind='stable'):
        ri, rj = find(iu[0][k]), find(iu[1][k])
        if ri != rj:
            parent[ri] = rj; deaths.append(D[iu[0][k], iu[1][k]])
    return np.array(deaths)

rng = np.random.default_rng(0)
t = rng.uniform(0, 2 * np.pi, 60)
X = np.c_[np.cos(t), np.sin(t)]
eps = 0.05
noise = rng.normal(size=X.shape)
noise *= eps / np.linalg.norm(noise, axis=1, keepdims=True) * rng.uniform(0, 1, (60, 1))
Y = X + noise                                   # each point moved by at most eps, so d_GH(X, Y) <= eps
a, b = h0_deaths(X), h0_deaths(Y)
assert np.max(np.abs(a - b)) <= 2 * eps + 1e-12  # sorted matching bounds d_B; Thm 5.2 predicts <= 2 eps

Z = np.vstack([X, [[5.0, 0.0]]])               # one outlier: Hausdorff distance 4
c = h0_deaths(Z)
assert c.max() > 3.9 and a.max() < 0.5          # a long H0 bar caused by one point, not by topology
```

The outlier case is consistent with stability (the input moved by 4 in Hausdorff distance) and shows why plain Rips is not robust: use distance-to-measure or weighted Rips (GUDHI `DTMRipsComplex`, `WeightedRipsComplex`) or subsampling when outliers are plausible.

## Software calls (doc-verified)

| Package | Call | Defaults that change results |
|---|---|---|
| Ripser ([ripser.py source](https://github.com/scikit-tda/ripser.py)) | `ripser(X, maxdim=1, thresh=np.inf, coeff=2, distance_matrix=False, metric="euclidean", n_perm=None)` → dict with `dgms`, `cocycles`, `num_edges`, `dperm2all` | F₂ coefficients; `n_perm` subsamples by greedy permutation with a stated bottleneck error bound; pass `distance_matrix=True` for a precomputed (possibly sparse) matrix |
| GUDHI ([Rips](https://gudhi.inria.fr/python/latest/rips_complex_user.html), [bottleneck](https://gudhi.inria.fr/python/latest/bottleneck_distance_user.html)) | `gudhi.RipsComplex(points=..., max_edge_length=...)`, `.create_simplex_tree(max_dimension=2)`, `st.persistence()`; `gudhi.bottleneck_distance(d1, d2, e=None)` | `max_dimension=k` computes H_j reliably only for j < k; `sparse=ε` builds an approximate sparse Rips; `e=None` allows last-bits error, `e=0` exact; `gudhi.hera.bottleneck_distance(X, Y, delta=0.01)` is (1+δ)-approximate; diagonal points are unsupported and must be filtered out first |
| giotto-tda ([VietorisRipsPersistence](https://giotto-ai.github.io/gtda-docs/latest/modules/generated/homology/gtda.homology.VietorisRipsPersistence.html)) | `VietorisRipsPersistence(homology_dimensions=(0, 1), coeff=2, max_edge_length=inf, infinity_values=None, reduced_homology=True, collapse_edges=False)` | Infinite H₀ bar dropped (`reduced_homology=True`); `infinity_values=None` replaces infinite deaths by `max_edge_length` per the docs |
| Perseus 6 ([page](https://people.maths.ox.ac.uk/nanda/perseus/), 6.1.0) | Rips, clique, cubical inputs | Reports the rational barcode plus every prime where F_p differs, with a certificate; also homology over Z (as stated on the page) |

- Ripser's algorithm: implicit coboundary, apparent pairs and clearing ([Bauer, arXiv 1908.02518](https://arxiv.org/abs/1908.02518), J. Appl. Comput. Topology 2021). Cost is dominated by the number of simplices up to dimension maxdim+1 below `thresh`: set `thresh` near the enclosing radius or the scale of interest before scaling n.
- Field dependence: a sample of RP² gives an H₁ bar over F₂ that disappears over F₃. Run two coefficient fields or Perseus 6 before reporting an H₁ feature of data that may carry torsion.

## Statistical inference on barcodes

- Confidence sets: [Fasy–Lecci–Rinaldo–Wasserman–Balakrishnan–Singh 2014](https://arxiv.org/abs/1303.7117) (Annals of Statistics 42(6)) build a band of half-width c_n around the diagonal from subsampling or bootstrap bounds on Hausdorff or bottleneck distance; only points outside the band are significant. A bar length compared with other bars of the same diagram has no inferential meaning.
- Means of diagrams are not unique (Fréchet means in the space of diagrams); vectorize first (landscapes, persistence images) when a test or classifier needs a vector space, and report which vectorization.
- Permutation tests on diagram distances test equality of distributions of diagrams, not of underlying spaces.

## Mapper

- Mapper is the nerve of a refined pullback cover f⁻¹(I) for an interval cover I of the image: a pixelized Reeb graph. Its features depend on how the interval cover sits relative to the critical values of f ([Carrière–Oudot, arXiv 1511.05823](https://arxiv.org/abs/1511.05823)). Report filter, cover resolution and gain, and clustering; show a feature persists across a range of these before interpreting a loop or flare.

## Claims that do not follow

- "The data lie on a circle" from one long H₁ bar: needs a sampling model and a significance test; the same bar appears for an annulus or a thickened figure-eight lobe, and for an RP² sample over F₂.
- "Topologically different" from a nonzero bottleneck distance: noise alone gives positive distance; compare with the stability or confidence bound.
- "No H₂" from a run with `maxdim=1` or `max_dimension=2`: H₂ was not computed.

## Configuration spaces and topological complexity

- Normalization: [Farber, arXiv math/0111197](https://arxiv.org/abs/math/0111197) uses the unreduced TC (number of open sets): TC(X) = 1 iff X contractible, TC(S^n) = 2 for n odd and 3 for n even, cat(X) ≤ TC(X) ≤ 2 cat(X) − 1 for X path-connected paracompact (his Thm 5; his `cat` counts categorical open sets, so cat(Sⁿ) = 2, not 1), TC(X) ≤ 2 dim X + 1, and TC(X) exceeds the zero-divisor cup length of H^*(X; k). Much later work uses reduced TC (one less): convert before comparing values.
- The zero-divisor cup length is a lower bound only; it is computable from the cohomology ring (`homology-computation` for the Sage ring over a field). Field choice matters: the cup length over F₂ and over Q can differ.
