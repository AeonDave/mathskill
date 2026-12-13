# Algebraic combinatorics as a counting toolkit

## Decision map

| Question shape | Structure to use | What it proves | Watch for |
|---|---|---|---|
| Count of SYT, words with a given shape, longest increasing subsequences | RSK; hook-length formula; Schensted | Bijection S_n ↔ pairs of SYT of equal shape; LIS = first row length | RSK of an involution has P = Q; counts of permutations with a constrained descent set go through quasisymmetric functions, not RSK alone |
| Plane partitions, ASMs, lozenge tilings | LGV determinants, MacMahon box formula, symmetry classes | Product formulas | A product formula guessed from 10 terms is not a theorem; plane-partition symmetry classes each have their own proof |
| Connected or irreducible from all objects | Möbius inversion on the right poset (subsets, partitions, flats, divisors) | Exact counts | μ is computed in the poset you actually need; `posets.BooleanLattice(3)` has μ(0̂,1̂) = −1 |
| Sign or value of μ, topology of a poset | EL-labelling: μ(0̂,1̂) = (−1)^r·#(maximal chains with strictly decreasing labels) | Shellable order complex (Cohen–Macaulay) | Sage `P.is_EL_labelling(f)` checks a given labelling; it does not search for one |
| Counting in Weyl/Coxeter groups (reduced words, Bruhat intervals, parking functions, Catalan objects of type W) | Root system data, Sage `CoxeterGroup`, `WeylGroup` | Exact sizes and length statistics | Type-dependent formulas: verify in B_n and D_n, not only A_n |
| Log-concavity or unimodality of a sequence | Real roots, interlacing, Lorentzian polynomials, Hodge theory of matroids | See table below | Real-rooted ⇒ ultra-log-concave ⇒ log-concave; the converses fail |
| Class growth for a forbidden pattern | Marcus–Tardos, grid classes, insertion encodings, Combinatorial Exploration | Exponential growth; exact GF if a specification is found | Fitting an exponent from terms for 1324 is notoriously unreliable |
| Fixed points of a cyclic action | Cyclic sieving: X(q) at a primitive d-th root of unity counts fixed points of c^{n/d} | Fixed-point counts for all elements at once ([Reiner–Stanton–White 2004, JCTA 108:17](https://doi.org/10.1016/j.jcta.2004.04.009)) | The triple (X, C, X(q)) must be proved; evaluating q-binomials numerically at roots of unity needs exact cyclotomic arithmetic |

To test symmetry and elementary positivity for an ordered graph, use [chromatic-expansions.md](chromatic-expansions.md). Sorting the colour multiplicities before counting can silently impose symmetry. Sage `SymmetricFunctions(QQ).s()` changes bases exactly (`s(h[2,1])` gives `s[2, 1] + s[3]`, lab run). Route plethysm, characters and Kronecker coefficients to `math-representation-theory`.

```python
from math import factorial, prod
from functools import lru_cache

def partitions(n, m=None):
    m = n if m is None else m
    if n == 0:
        yield ()
    for k in range(min(n, m), 0, -1):
        for rest in partitions(n - k, k):
            yield (k,) + rest

def hook(lam):
    conj = [sum(1 for r in lam if r > j) for j in range(lam[0])] if lam else []
    return factorial(sum(lam)) // prod(lam[i] - j + conj[j] - i - 1 for i in range(len(lam)) for j in range(lam[i]))

@lru_cache(None)
def syt(lam):                       # remove a corner cell: independent recursion
    if sum(lam) == 0:
        return 1
    return sum(syt(lam[:i] + (lam[i] - 1,) + lam[i + 1:]) for i in range(len(lam))
               if lam[i] > (lam[i + 1] if i + 1 < len(lam) else 0))

n = 9
assert all(hook(l) == syt(l) for l in partitions(n))
assert sum(hook(l) ** 2 for l in partitions(n)) == factorial(n)            # RSK bijection
assert sum(hook(l) for l in partitions(n)) == 2620                          # involutions of [9] (RSK symmetry)
```

## Matroids: what is proved, with exact scope

| Statement | Status | Source |
|---|---|---|
| Unsigned coefficients of the characteristic polynomial χ_M (Whitney numbers of the first kind) are log-concave, any matroid (Heron–Rota–Welsh) | Proved | [Adiprasito–Huh–Katz, arXiv 2015, Annals 2018](https://arxiv.org/abs/1511.02888) |
| f-vector of the independence complex log-concave (Mason–Welsh, weak form) | Proved | same |
| Number of independent sets of size k is **ultra**-log-concave (strongest Mason) | Proved | [Anari–Liu–Oveis Gharan–Vinzant 2018](https://arxiv.org/abs/1811.01600); [Brändén–Huh, Lorentzian polynomials](https://arxiv.org/abs/1902.03719) |
| Homogenized multivariate Tutte polynomial Lorentzian for 0 < q ≤ 1 | Proved | Brändén–Huh |
| Whitney numbers of the second kind (flats by rank) log-concave | Not covered by the results above; check the current status before citing | — |
| Rota's conjecture: finitely many excluded minors for GF(q)-representability | Proof announced 2014, not published as of the sources checked here | [Geelen–Gerards–Whittle, Notices AMS 61 (2014) 736](https://doi.org/10.1090/noti1139) |

Use the Lorentzian route for a new log-concavity claim: show the generating polynomial is homogeneous with M-convex support and apply a Lorentzian-preserving operator (Brändén–Huh); real-rootedness is often false while Lorentzian holds. Discriminating example: the Neggers–Stanley conjecture (real-rooted P-Eulerian polynomials for all posets) is false, also for naturally labelled posets ([Stembridge, TAMS 359 (2007) 1115](https://doi.org/10.1090/s0002-9947-06-04271-1)); do not assume real roots from small cases.

Sage, lab run (Sage 10.10): `matroids.catalog.Fano().characteristic_polynomial()` gives `l^3 - 7*l^2 + 14*l - 8`; `.is_binary()` returns `True`; `.tutte_polynomial()` gives `y^4 + x^3 + 3*y^3 + 4*x^2 + 7*x*y + 6*y^2 + 3*x + 3*y`. `M.is_valid()` verifies the axioms for a matroid you built from data; build from a matrix with `Matroid(matrix=A, field=GF(q))` to get representability by construction.

## Permutation patterns

- Stanley–Wilf limit L(π) = lim S_n(π)^{1/n} exists and is finite for every π ([Marcus–Tardos 2004, JCTA](https://doi.org/10.1016/s0097-3165(04)00051-2)). For almost all π of length k, L(π) = 2^{k^{Θ(1)}}, disproving the Θ(k²) conjecture ([Fox 2013](https://arxiv.org/abs/1310.8378)).
- Known values: length 3: L = 4 (Catalan). Length 4, three Wilf classes: 1234 (L = 9; OEIS A005802 lists a(n) ~ 3^{2n+9/2}/(16π n⁴), an integer exponent, which rules out an algebraic GF; D-finiteness is a theorem of [Gessel 1990, JCTA 53:257](https://doi.org/10.1016/0097-3165(90)90060-a), not a consequence of the exponent); 1342 (L = 8; A022558 lists ~ 2^{3n+6}/(243√π n^{5/2}), algebraic); 1324: L unknown, rigorous 10.271 ≤ L ≤ 13.5 ([Bevan–Brignall–Elvey Price–Pantone](https://arxiv.org/abs/1711.10325)), estimate 11.600 ± 0.003 with a stretched exponential factor ([Conway–Guttmann–Zinn-Justin](https://arxiv.org/abs/1709.01248)). Status checked 2026-12; recheck.
- Brute force: `Permutations(7, avoiding=[1,3,2,4]).cardinality()` gives `2762` (lab run). Exact for that n only; brute force over S_n stops in the low teens, and the record 1324 counts (n = 50) use specialized algorithms.
- Classes with a regular insertion encoding or finitely many simple permutations have rational or algebraic GFs; Combinatorial Exploration finds such specifications automatically (see the tools reference).

## Coxeter and poset calls (Sage 10.10, lab run)

```sage
W = CoxeterGroup(['B',3]); W.cardinality(), W.long_element().length()   # (48, 9)
P = posets.BooleanLattice(3); P.chain_polynomial()                      # 6*q^4 + 18*q^3 + 19*q^2 + 8*q + 1
posets.TamariLattice(4).cardinality()                                   # 14
from sage.combinat.cyclic_sieving_phenomenon import CyclicSievingCheck, CyclicSievingPolynomial
```

`chain_polynomial` counts chains including the empty chain (constant term 1). Sage's poset Möbius function `P.moebius_function(x, y)` is exact; for large lattices compute μ via an EL-labelling count or a closed form instead of the full incidence algebra.
