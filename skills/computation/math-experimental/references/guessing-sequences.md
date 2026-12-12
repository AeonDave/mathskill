# Guessing: from terms to a recurrence, equation or closed form

Tested 2026-12-09 with python-flint 0.9.0 and PARI/GP 2.17.4 (Sage 10.10 lab; `ore_algebra` is not installed there, FriCAS, Maple and Mathematica are absent: their lines are doc-verified). The rational-coefficient nullspace ansatz, SymPy's `find_linear_recurrence`/`guess_generating_function` traps and the circle-regions trap are in `math-research`, `discovery-from-data.md`. Proving a guessed identity (creative telescoping, closure properties) belongs to `math-asymptotics-and-special-functions`.

## Which guesser

| Target class | Tool and call | Notes |
|---|---|---|
| C-finite (constant-coefficient recurrence, rational GF) | flint `fmpz_mod_poly_ctx(p).minpoly(terms)`; Sage `from sage.matrix.berlekamp_massey import berlekamp_massey`; GP `bestapprPade(series)` | Berlekamp–Massey is O(N²) and works mod p; order d needs 2d terms plus spares |
| P-recursive / D-finite (polynomial coefficients; holonomic GF) | Sage `ore_algebra`: `guess(data, OreAlgebra(QQ['n'],'Sn'))` (shift) or `OreAlgebra(QQ['x'],'Dx')` (ODE); Maple `gfun:-listtorec`, `listtodiffeq`; FriCAS `guessPRec`, `guessHolo`; Mathematica `FindSequenceFunction` | ore_algebra installs with `sage -pip install --no-build-isolation git+https://github.com/mkauers/ore_algebra.git` ([README](https://github.com/mkauers/ore_algebra)) |
| Algebraic GF P(x, f(x)) = 0 | GP `seralgdep(s, p, r)` (degree p in f, degree r in x); Maple `listtoalgeq`; FriCAS `guessAlg`; ore_algebra with a commutative algebra | `seralgdep(Catalan series in t, 2, 2)` returned `t*x^2 - x + 1` |
| Non-linear ODE, exp of rational, q-analogues | FriCAS `guessADE`, `guessExpRat`, q-shift algebras in ore_algebra | [FriCAS Guess API](https://fricas.github.io/api/Guess.html) |
| Closed form in elementary/special functions | Mathematica `FindSequenceFunction` (returns `DifferenceRoot` objects when no closed form; returns unevaluated on failure; by default fits earlier terms and validates on later ones, per its [reference page](https://reference.wolfram.com/language/ref/FindSequenceFunction.html)); then `rsolve` / Petkovšek's Hyper on the guessed recurrence | Check the formula in the proved recurrence, including initial data and singular steps |

## How many terms make a guess credible

For Σ_{j=0}^r p_j(n) a(n+j) = 0 with deg p_j ≤ d, N terms give N−r rows for U = (r+1)(d+1) unknowns. Below U rows a fit is forced. Count **rank**, not independent trials. Nullity one singles out a candidate up to scale. Higher nullity can just reflect polynomial multiples or shifts of a lower-order relation. Reduce the ansatz and withhold a fresh tail. For an ODE of order r, differentiating a series known modulo x^N leaves coefficients through x^(N−r−1) available in general.

Discriminating failures:
- `bestapprPade` on 30 Catalan numbers (algebraic, not rational GF) returned a degree-14/15 rational function: all 30 coefficients consumed, zero spare. A rational GF is credible only if its degree is well below N/2.
- Berlekamp–Massey on 1, 2, 4, 8, 16 (regions of a circle) returns x − 2; on 9 terms it returns a wrong order-5 polynomial; on 10 or more it returns (x − 1)⁵ and stays there.

```python
from math import comb
from flint import nmod_mat, fmpz_mod_poly_ctx

# Guess a P-recurrence  sum_{j=0..r} p_j(n) a(n+j) = 0  for the Apery numbers modulo a prime,
# lift the small coefficients symmetrically, then check over Z on every computed term.
a = [sum((comb(n, k) * comb(n + k, k))**2 for k in range(n + 1)) for n in range(60)]
p, r, d = 2**61 - 1, 2, 3
unknowns = (r + 1) * (d + 1)
rows = [[pow(m, i, p) * (a[m + j] % p) % p for j in range(r + 1) for i in range(d + 1)]
        for m in range(40)]                      # 40 equations, 12 unknowns: 28 spare
K = nmod_mat(rows, p).nullspace()[0]
assert K.rank() == 1                              # a one-dimensional kernel, not a family
v = [int(K[i, 0]) for i in range(unknowns)]
v = [x * pow(v[-1], -1, p) % p for x in v]        # normalise the leading coefficient of p_r
v = [x - p if x > p // 2 else x for x in v]       # symmetric lift: small integers survive
P = [v[j*(d+1):(j+1)*(d+1)] for j in range(r + 1)]
ev = lambda c, n: sum(ci * n**i for i, ci in enumerate(c))
assert all(sum(ev(P[j], m) * a[m + j] for j in range(r + 1)) == 0 for m in range(len(a) - r))
assert P == [[1, 3, 3, 1], [-117, -231, -153, -34], [8, 12, 6, 1]]   # (n+1)^3, -(34n^3+153n^2+231n+117), (n+2)^3
# Lucas-type congruence a(n) = a(n0) a(n1) ... (mod p) for the base-p digits of n: tested, not proved.
for q in (5, 7):
    for n in range(60):
        prod, m = 1, n
        while m:
            prod, m = prod * a[m % q], m // q
        assert (a[n] - prod) % q == 0

# Berlekamp-Massey over F_p: the minimal recurrence of a window. Order 5 needs at least 10 terms.
s = [1 + comb(n, 2) + comb(n, 4) for n in range(1, 30)]       # 1, 2, 4, 8, 16, 31, ...
R = fmpz_mod_poly_ctx(10**9 + 7)
assert R.minpoly(s[:5]) == R([-2, 1])                       # 1,2,4,8,16: "a(n+1) = 2a(n)"
assert R.minpoly(s[:9]) != R.minpoly(s)                       # 9 terms: a wrong order-5 fit
assert R.minpoly(s[:10]) == R.minpoly(s) == R([-1, 5, -10, 10, -5, 1])   # (x-1)^5
```

The recovered operator is Apéry's, as listed in [OEIS A005259](https://oeis.org/A005259): (n+1)³a(n+1) = (34n³+51n²+27n+5)a(n) − n³a(n−1).

## Modular reconstruction of large terms

When terms are huge rationals (or cost a lot), guess modulo several word-size primes, as above, instead of over Q:
1. Compute a(n) mod p directly (do not reduce a float or a huge rational late).
2. Solve the ansatz mod p₁, p₂, …; discard primes where the kernel dimension jumps (bad reduction).
3. Fix a common nonzero pivot and normalize it to 1 **in every prime** before CRT. Skip primes that annihilate the pivot. Try rational reconstruction after each lift. Stability at a fresh prime is a stopping heuristic. A proved numerator bound A and denominator bound B give uniqueness for modulus M > 2AB and denominators coprime to M, by cross multiplication.
4. Verify the lifted operator over Q on all terms, including terms not used in step 2.
The cost is linear algebra over F_p plus CRT, far below fraction-free elimination over Q; the order–degree trade-off (a non-minimal-order operator can have much smaller degree and need fewer terms) is exploited by ore_algebra's guesser.

## Arithmetic evidence

- **Integrality.** A recurrence with leading coefficient (n+r)^k that produces only integers from integer initial values is non-trivial evidence (for Apéry's recurrence integrality is a theorem, not an accident of the recurrence). Run the recurrence 200 terms past the data; a denominator appearing kills the guess or the integrality conjecture.
- **Congruences.** Lucas-type a(n) ≡ ∏a(nᵢ) (mod p) over base-p digits, Dwork/Gauss congruences a(mp^k) ≡ a(mp^{k−1}) (mod p^k), and supercongruences mod p³ are signs of a geometric origin (periods, modular forms, Calabi–Yau operators: see the databases reference). They are tests; each needs its own proof.
- **p-adic valuations.** Plot v_p(a(n)) against the base-p digits of n; Kummer-type patterns suggest a binomial-sum closed form.

## Asymptotics from terms

- **From a recurrence.** First test for a factorial scale. In Σ pⱼ(n)a(n+j) = 0, a trial factor (n!)^κ forces the maximum of deg pⱼ + κj over nonzero coefficients to occur at least twice for a balance with finite nonzero exponential base. Use the Newton polygon ([Mezzarobba–Salvy §2, Algorithm 1](https://arxiv.org/pdf/0904.2452#page=6)). A unique dominant characteristic root can have zero amplitude. The recurrence a(n+2)−3a(n+1)+2a(n)=0 with a(0)=a(1)=1 has no 2ⁿ contribution. For a rational generating function cancel common factors before reading poles.
- **From terms only.** Under an expansion Cμⁿ n^θ(1+c/n+O(n⁻²)), r(n) = a(n)/a(n−1) = μ(1+θ/n+O(n⁻²)). Fit μ first, then θ from n(r(n)/μ−1). An error in μ gets amplified by n.
- **How far to trust a fitted exponent.** Richardson assumes corrections in integer powers of 1/n. Logarithmic factors (n^θ log n), confluent corrections n^(−Δ) with non-integer Δ, or oscillation (complex dominant roots, periodic terms) make the fitted θ drift slowly with N. Report θ only to the digits that agree across two disjoint windows of n and two extrapolation orders, and say that it is a fit. Rational recognition of θ or C (`asympnum`, `identify`) is a further guess.
- **Differential approximants.** For a series with algebraic singularities and few terms, fit a low-order inhomogeneous linear ODE to the truncated series (the D-finite ansatz with spare = 0 allowed) and read singularity and exponent from its indicial equation; repeat across orders and degrees and keep only stable values. Their spread measures sensitivity to the fit. Shared bias can survive every order.

## Hand-off to a proof

| Guess | Proof route |
|---|---|
| Recurrence for a definite hypergeometric sum | Zeilberger / creative telescoping (certificate checkable by rational-function identity); `math-asymptotics-and-special-functions` |
| Two D-finite sequences equal | Prove a common annihilator (e.g. a left common multiple). Compare the initial block and every value skipped by a singular leading coefficient, as below |
| Algebraic GF | Derive the equation combinatorially (kernel method, grammar) or verify the guessed equation against a D-finite equation proved separately |
| Rational GF from a transfer matrix | Verify the representation and check the residual using its state dimension, as below |
| Congruence | Lucas/Dwork theory for the specific sum, or a constant-term representation |

## When finitely many checks prove the guess

**Constant coefficients.** Suppose a(n) = u Tⁿ v over a field for all n ≥ 0, with a proved d × d transfer matrix. For a proposed polynomial P of degree r the residual is b(n) = u Tⁿ P(T)v. By Cayley–Hamilton it suffices to check b(0), …, b(d−1), using d+r terms. The cutoff can be sharp. Take T sending eᵢ to eᵢ₊₁ and e_d to zero, v=e₁, u=e_dᵀ and P=1. The first d−1 residuals vanish and the next is 1. For r ≤ d this explains the 2d budget. A shorter certificate is a linear dependence of the Krylov vectors v,…,Tʳv with coefficients P, but requiring P(T)v = 0 can miss modes killed by u. Check in the target field. Modulo 5, a(n) = 1+5·2ⁿ fits P = X−1 forever, yet over ℚ b(0) = 5.

**Polynomial coefficients in characteristic zero.** An order and degree bound alone gives no such cutoff. For a proved common recurrence starting at n₀, compare the first r values from n₀ and each a(m+r) where m ≥ n₀ is an integer root of pᵣ. Induction now covers every step. Check any earlier prefix separately. Modulo p the singular residue classes can recur indefinitely. A common polynomial factor can mask a missing step, so recheck its roots before cancelling it.

```python
from math import comb
m = 100
a = [comb(n,m) for n in range(2*m)]
assert all((n+1-m)*a[n+1] == (n+1)*a[n] for n in range(len(a)-1))
assert not any(a[:m]) and a[m] == 1   # the zero sequence also solves this order-1 equation
```
