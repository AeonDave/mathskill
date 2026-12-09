# PARI/GP recipes and trust flags

Tested with GP/PARI 2.17.4 (64-bit), `gp -q -f` at default real precision unless noted. See the [versioned user's guide](https://pari.math.u-bordeaux.fr/pub/pari/manuals/2.17.4/users.pdf), chapter 3, under each function. Keep polynomial variables unassigned: if `x` holds a `Mod`, `bnfinit(x^2-13)` is not receiving the defining polynomial.

## Session settings

- `default(parisizemax, 2^31)`: the default of 0 never grows the stack. With a maximum set, gp can grow the stack up to that cap. Put this line in `gprc`.
- `\p 60` gives 60 displayed digits and 77 internal digits. Displayed digits are not an error bound for subsequent calculations.
- `default(factor_proven, 1)`: proves the prime factors in full integer factorizations; not explicitly partial factorizations or unrelated outputs such as class groups. Entries added with `addprimes` are still used without testing.
- For a scalable table of trial primes inspect `default(primelimit)`; it is not a bound on the size of factors PARI can find.

## Default answer versus proved answer

| Function | What the default returns | Call that proves the answer |
|---|---|---|
| `isprime(n)` | Proved, by combining BPSW, a Selfridge p−1 test, APRCL below 1500 bits and ECPP | Flag 1 selects Pocklington–Lehmer, 2 APRCL, 3 ECPP |
| `ispseudoprime(n,{k})` | BPSW; for k>0, k Miller–Rabin rounds with random bases | `isprime`, `primecert` |
| `factor`, `factorint` | Factors above 2^64 have only passed BPSW. Flag 8 of `factorint` can declare a huge composite prime | `default(factor_proven,1)` or `isprime(fa[,1])` |
| `factor(n, D)` | Bounded trial division (also private-table factors and power tests); the remaining entry can be composite | `isprime` on the cofactor |
| `nextprime`, `precprime`, `randomprime` | Pseudoprime; below 2^64 the default test is exact | `isprime` |
| `qfbclassno(D)`, D<0 | Unconditional only for \|D\| < 2·10^10. Above that it may be wrong when the class group has many cyclic factors | Use `qfbclassno(D,1)` (slower analytic algorithm); `bnfcertify` takes a BNF for a number field, not a quadratic-order result |
| `quadclassunit(D)`; `bnfinit(P)`, `bnfisintnorm`, `bnfsunit` | Quadratic-order class/regulator data are conditional (`.normfu == -1` is unconditional); number-field routines inherit GRH for class/unit completeness from the BNF | For the field, build `K=bnfinit(P,1)` and require `bnfcertify(K)==1` on that K |
| `thueinit(P)`, `thue` | Assume GRH when a≠±1 and P has one irreducible factor whose GRH-computed h and R satisfy h>1 and R/0.2>1.5 | `thueinit(P,1)` |
| `quadregulator(D)` | Unconditional, Õ(D^{1/2}) | — |
| `quadunit(D)` | Unconditional, Õ(D). The output can be exponentially large | For compact field units use `bnfinit(P,1)` (GRH until certified); account separately for nonmaximal orders |
| `ellrank(E)` | Bounds r ≤ rank ≤ R. The bounds never meet when Sha has a point of order 4. A nonzero `effort` randomizes the search | Close the gap with descent or analytic input from `math-arithmetic-geometry` |
| `ellanalyticrank(E)` | A numerical order of vanishing that treats \|value\| < eps as 0. BSD in general relates the **true** analytic rank to the algebraic rank; the numerical test proves neither. For E/Q the equality is known at proved analytic ranks 0 and 1 ([Gross–Zagier/Kolyvagin, overview §1](https://arxiv.org/pdf/2402.17656)) | — |
| `ellgenerators(E)` | Looked up in the elldata database | — |
| `znlog(x,g)` | Returns `[]` when x is not a power of g, but Pollard rho may then loop forever. The result is undefined if the supplied order is wrong | Check `g^e == x` |
| `fflog(x,g)` | Undefined when no solution exists. Without o PARI factors the full group size; supply the order of g for a proper subgroup | Check `g^e == x` |
| `contfrac(real)` | Trailing partial quotients can be precision artifacts | Use exact quadratic irrational arithmetic or certify each floor from bounds; dropping a fixed number is not a certificate |
| `primepi(x)` | Exact; the manual lists an O(x) sieve with checkpoints | — |

## Modular arithmetic, orders, structure

```gp
Mod(3,7)^-1                                  \\ Mod(5, 7)
chinese([Mod(2,3),Mod(3,5),Mod(2,7)])        \\ Mod(23, 105)
chinese(Mod(1,4),Mod(2,6))                   \\ error: inconsistent chinese
chinese(Mod(1,4),Mod(3,6))                   \\ Mod(9, 12): moduli need only agree mod gcd
matsolvemod([6,10;15,21],[30,35]~,[4,7]~)    \\ [14, 52]~ (linear system modulo a vector of moduli)
matsnf([6,4;10,14])                          \\ [22, 2]
sqrt(Mod(4,15))                              \\ error: not a prime number in sqrt [modulus]
[kronecker(2,15), issquare(Mod(2,15))]       \\ [1, 0]: Jacobi symbol 1 is not a square
polrootspadic(x^2+7, 2, 8)                   \\ two 2-adic roots (Hensel lifting)
znstar(100)                                  \\ [40, [20, 2], [Mod(77,100), Mod(51,100)]]
znorder(Mod(2,2^61-1))                       \\ 61
znorder(Mod(3,1000003),[1000002,factor(1000002)])   \\ 333334; a factored multiple skips refactoring
znprimroot(2*3^5)                            \\ Mod(245, 486)
znprimroot(8)                                \\ error: domain error (group not cyclic)
```

## Discrete logarithms

```gp
znlog(5, znprimroot(101))                    \\ 24
znlog(6, Mod(2,3))                           \\ []
p=nextprime(10^30); g=znprimroot(p); znlog(g^123456789012345678901234567, g)  \\ 123456789012345678901234567
t=ffgen(2^61); fflog(t^123456789, t)         \\ 123456789
```

The generic path is Pohlig–Hellman, then BSGS for prime factors q < 2^32 and rho above that. For prime moduli, PARI 2.17.4 also uses **quadratic-sieve** index calculus for large prime divisors of the order (“suitable for N < 10^60, say”, §3.8.126). This is a performance estimate, not a validity cutoff. See [primality-factoring-dlp.md](primality-factoring-dlp.md) for larger computations.

## Quadratic forms, conics, Pell

```gp
qfsolve(matdiagonal([1,1,-3]))               \\ 3: no local solution at 3
qfsolve(matdiagonal([1,1,-34]))              \\ [3, 5, -1]~
G=matdiagonal([1,1,-34]); qfparam(G, qfsolve(G))   \\ 3x3 matrix: binary forms parametrizing all points
[hilbert(3,5,3), qfsolve(matdiagonal([3,5,-1]))]   \\ [-1, 3]: the Hilbert symbol and qfsolve agree
qfbsolve(Qfb(1,1,6),2,3)                     \\ []   (D = -23)
qfbsolve(Qfb(2,1,3),2,3)                     \\ [[-1, 0], [1, 0]]: same genus, different class
qfbsolve(Qfb(1,0,2),603,3)                   \\ [[-21,9],[-19,-11],[5,-17],[5,17],[19,-11],[21,9]]
qfbsolve(Qfb(1,0,-13),-4,3)                  \\ [[-3,-1],[-3,1],[36,10]] modulo SO(Q,Z)
K=bnfinit(x^2-13,1); [bnfisintnorm(K,-4), bnfcertify(K)]   \\ [[x - 3], 1] (also seen: [[-x + 3], 1]; same unit orbit)
quadunit(4*13)                               \\ 18 + 5*w
u=quadunit(4*61); [u, norm(u)]               \\ [29718 + 3805*w, -1]
R=quadregulator(4*4729494)*quadunitindex(4*4729494,9314); R/log(10)   \\ 103272.87...
```

Flag 1 of `qfbsolve` returns all primitive solutions and flag 2 adds imprimitive ones. When D>0 the solutions are listed modulo the infinite group SO(Q,Z). For real forms the time is exponential in log D because a whole cycle of reduced forms is computed. The last line is the cattle problem, with D = 4729494·9314²: the field regulator is 102.10 and the unit index is 2329, so the fundamental solution has about 1.03·10^5 digits. Keep it in factored form, as in [Lenstra, Notices AMS 2002](https://wstein.org/129/references/lenstra-pell.pdf).

## Continued fractions

```gp
contfrac(sqrt(13))                           \\ at \p 38: [3, 1,1,1,1,6, ..., 1,1,1,1, 7]: the final 7 is an artifact
contfracpnqn([3,1,1,1,1,6])                  \\ [119, 18; 33, 5]
bestappr(Pi, 1000)                           \\ 355/113
```

## Thue equations and elliptic search

```gp
thue(thueinit(x^13-5), -4)                   \\ [[1, 1]]; unconditional because h = 1
P=x^3-2*x^2+3*x-17; thue(thueinit(P,1),-15)  \\ [[1, 1]] proved; without flag 1 the answer assumes GRH (h = 3)
thue(thueinit(x^3-3*x+1,1),1)                \\ six solutions, [[-3,-2],[-1,-1],[0,1],[1,0],[1,3],[2,-1]]
thue(x^3+2, 10^30)                           \\ error: overflow in thue (SmallSols)
thueinit(x^2-2)                              \\ domain error: a real quadratic form is Pell, use qfbsolve
E=ellinit([0,0,0,0,-2]); ellrank(E)          \\ [1, 1, 0, [[3, 5]]]
ellratpoints(E, 10^3)                        \\ [[3,5],[3,-5],[129/100,383/1000],[129/100,-383/1000]]
ellrank(ellinit([-113^2,0]))                 \\ [0, 2, 0, []]: the rank stays undetermined
?ellintegralpoints                           \\ unknown identifier in 2.17.4
```

`ellratpoints` enumerates only to its height bound; its list is not an integral-point certificate. Use Sage `integral_points` or Magma with a proved Mordell–Weil basis; see [diophantine-equations.md](diophantine-equations.md).

## Primality and factorization

```gp
fa=factor(2^128+1); isprime(fa[,1])          \\ [1, 1]~
factor(1000003*1000033, 10^5)                \\ [1000036000099 1]: a composite entry
ispseudoprime(318665857834031151167461)      \\ 0  (passes Miller-Rabin to the first 12 prime bases)
c=primecert(10^35+69); primecertisvalid(c)   \\ 1; after c[1][1]++ it returns 0
primecert(2^127-1, 1)                        \\ an N-1 (BLS) certificate, valid
c=primecert(nextprime(10^300)); primecertisvalid(c)   \\ 1; certificate length can vary
primecertexport(primecert(10^35+69))         \\ readable; format 1 = Primo, 2 = Magma
default(factor_proven,1); factor(2^256+1)    \\ factors proved
[primepi(10^9), ispower(3^100*7^50), sqrtnint(10^100,7)]   \\ [50847534, 50, 193069772888325]
```

For N ≥ 2^64 compare `c[1][1]` to the intended N, then require `primecertisvalid(c)==1`. A full ECPP chain [N_i, t_i, s_i, a_i, P_i] ends with a checked prime q ≤ 2^64. A partial chain with a larger unproved terminal q is not a primality certificate for N.
