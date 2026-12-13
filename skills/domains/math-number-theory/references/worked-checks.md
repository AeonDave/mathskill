# Worked checks

## Combine local rank losses on one determinant

Adapt [One determinant for all primes](https://github.com/openai/math/blob/0a7d702ba75d/preprints/The-extended-Riemann-hypothesis-for-Dedekind-zeta-functions-December-11-2026/build/main.tex#L546-L587) to force an auxiliary equation on integer points. Put the candidate monomials in n columns of an integer evaluation matrix A. For each of several distinct primes p prove `rank(A mod p) ≤ r_p`, possibly by a **different** column basis. Subtract integer lifts of pivot combinations from the dependent columns. Then `p^(n−r_p)` divides **every** maximal n-row minor. If their product over p exceeds a uniform absolute upper bound on the minors, all vanish. Recover a rational relation by taking the kernel. A nontrivial relation on a sample extends to the whole set only with a bound on the whole set and enough independent sample rows to span it.

For columns (1,x,y), any line containing all reductions mod p saves one factor p. In a box of widths W,H every determinant is at most WH in magnitude (affine in each coordinate, so check corners). Equality is dangerous.

```python
from itertools import combinations
from math import prod
from flint import fmpz_mat, nmod_mat

def check(points, primes):
    rows = [[1,x,y] for x,y in points]
    widths = [max(u)-min(u) for u in zip(*points)]
    div = prod(p**(3-nmod_mat(len(rows),3,sum(rows,[]),p).rank()) for p in primes)
    dets = [abs(int(fmpz_mat(list(m)).det())) for m in combinations(rows,3)]
    assert all(d % div == 0 and d <= prod(widths) for d in dets)
    return div, prod(widths), max(dets)

assert check([(0,0),(1,1),(3,3),(4,4)], [2,3,5]) == (30,16,0)
assert check([(0,0),(2,0),(0,3)], [2,3]) == (6,6,6)
```

For columns `1,x,…,x^d` switch instead to monic falling factorials. Column j is divisible by j! even for negative x, hence `∏ j!` divides the determinant. For distinct nodes the **exact** p-adic valuation is `Σ_{h≥1} Σ_a binom(n_{a,h},2)` where `n_{a,h}` counts nodes in class a mod p^h. Each difference contributes once per power dividing it. This already includes the factorial saving. Adding both valuations double counts. Raising the determinant to a power multiplies the size cost and the divisibility gain equally.

## Solver counterexamples

SymPy 1.14: contrast an exact periodic continued fraction with the finite-precision tail in [pari-gp.md](pari-gp.md).

```python
from sympy import Rational
from sympy.ntheory.continued_fraction import continued_fraction_periodic, continued_fraction_convergents
cf = continued_fraction_periodic(0, 1, 13)
assert cf == [3, [1, 1, 1, 1, 6]]
u, v = list(continued_fraction_convergents([cf[0]] + cf[1]*2))[4::5]
assert (u, v) == (Rational(18,5), Rational(649,180))
assert [q.p**2 - 13*q.q**2 for q in (u,v)] == [-1, 1]
```

```python
from sympy import isprime, jacobi_symbol, is_quad_residue, symbols, divisors
from sympy.ntheory.primetest import mr
from sympy.solvers.diophantine.diophantine import diophantine, diop_DN
# A fixed base set is valid only below its proved bound.
psi12 = 318665857834031151167461
assert psi12 == 399165290221 * 798330580441
assert mr(psi12, [2,3,5,7,11,13,17,19,23,29,31,37]) and not mr(psi12, [41]) and not isprime(psi12)
assert jacobi_symbol(2, 15) == 1 and not is_quad_residue(2, 15)
# D = -23: the second form represents 2; 4(x²+xy+6y²)=(2x+y)²+23y²=8 forces y=0.
from math import isqrt
from sympy import Matrix
G, H = Matrix([[2,1],[1,12]]), Matrix([[4,1],[1,6]])  # twice the Gram matrices
for d,A in [(2,Matrix([[1,-3],[1,1]])), (3,Matrix([[3,-3],[1,2]]))]:
    T = A/d
    assert T.det()==1 and T.T*G*T==H  # for every prime, at least one denominator is a unit
assert H[0,0]//2 == 2 and 23 > 8 and isqrt(8)**2 != 8
x, y, z = symbols('x y z', integer=True)
(a,b,c), = diophantine(x**2 + y**2 - z**2)
p,q = sorted(a.free_symbols, key=str)
assert (a,b,c) == (2*p*q, p**2-q**2, p**2+q**2)
# Includes nonprimitive (6,8,10), yet misses (12,9,15): p*q=6, so test all positive divisors.
assert tuple(t.subs({p:3,q:1}) for t in (a,b,c)) == (6,8,10)
assert 12**2+9**2 == 15**2 and all(d*d-(6//d)**2 != 9 for d in divisors(6))
assert set(diop_DN(13,-4)) == {(3,1),(393,109),(36,10)}
try:
    diophantine(y**2 - x**3 - 2)
except NotImplementedError as e:
    assert 'cubic_thue' in str(e)
else:
    raise AssertionError('Recheck the solver contract')
```

The nine non-unit-base rows of Ratcliffe–Grechuk Table 1.2 (the tenth identity is `1**p + 2**3 == 3**2`, hyperbolic for p>6), and Booker–Sutherland's triples; see [sources and coverage](diophantine-equations.md). A witness verifies existence, not exhaustiveness.

```python
from math import gcd
S = [(1414,3,2213459,2,65,7), (9262,3,15312283,2,113,7), (17,7,76271,3,21063928,2),
     (43,8,96222,3,30042907,2), (33,8,1549034,2,15613,3), (2,5,7,2,3,4), (7,3,13,2,2,9),
     (2,7,17,3,71,2), (3,5,11,4,122,2)]
assert all(a**p+b**q == c**r and gcd(a,b,c)==1 and q*r+p*r+p*q<p*q*r for a,p,b,q,c,r in S)
assert 569936821221962380720**3 + (-569936821113563493509)**3 + (-472715493453327032)**3 == 3
assert (-80538738812075974)**3 + 80435758145817515**3 + 12602123297335631**3 == 42
```

With python-flint 0.9, `fmpz(psi12).is_probable_prime()` returns `0`; use `is_prime()` for a proof on a positive result.
