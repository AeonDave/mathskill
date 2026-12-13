# Hadamard searches by periodic correlation

## Which symmetries can be excluded?

The [2026 solution declaration](https://github.com/openai/math/blob/0a7d702ba75d/lean/OAI/LinearAlgebra/CirculantHadamard/Main.lean#L19-L33) classifies positive orders for **one** real sign row with all its cyclic shifts. Only 1 and 4 survive. For a cyclic difference set of size k in order v>1 this rules out parameters k−λ=v/4 except at v=4. The sign row 1−2·1_D has off-peak periodic correlations v−4k+4λ. The [even Barker result](https://github.com/openai/math/blob/0a7d702ba75d/lean/OAI/LinearAlgebra/Barker/Main.lean#L63-L73) concerns a different test, absolute **aperiodic** correlations ≤1 at every lag 1,…,n−1. Its positive even lengths are 2 and 4.

Multiple circulant blocks, noncyclic development and other phase alphabets escape the single-row exclusion. For supplementary blocks on a finite abelian group, write * for conjugate reversal and multiplication for convolution. From Σ Xᵢ Xᵢ* = Wδ₀, sum each block over fibres of **any quotient**. The images satisfy the same equation, including the coefficient W at zero. Thus both the squared row sums and the squared norms of the compressed blocks must total W (use squared moduli). When joining lists of pairs, key by the entire sum of two correlation vectors and look up its complement in Wδ₀. Keep all collisions until the uncompressed cross conditions are checked.

## A two-prime filter before lifting

For odd u with **exactly two** distinct prime divisors p,q, suppose a Gaussian integer row X on C_{u²} satisfies XX*=u²δ₀. Project to C_p × C_q by summing fibres. If the image is Y with row sums r, column sums c and total T, require **T Yᵢⱼ = rᵢ cⱼ**. The margins determine every entry since |T|=u. Reject nonintegral entries before searching the fibres.

Indeed the [alternating character product](https://github.com/openai/math/blob/0a7d702ba75d/preprints/The-circulant-Hadamard-conjecture-September-23-2026/build/sections/products.tex#L189-L196) gives this identity in Fourier coordinates at all pairs of nontrivial frequencies. A trivial coordinate gives equality by the definitions. Invert the transform. The argument concerns one perfect row. It does not apply to a sum of correlations or an arbitrary pair of primes from a longer list.

```python
def perfect(x,w):
    n = len(x)
    return all(sum(v*x[(j+h)%n] for j,v in enumerate(x))==w*(h==0)
               for h in range(n))
def lowrank(y):
    # j -> (j mod 3, j mod 5)
    return all(sum(y)*v==sum(y[j%3::3])*sum(y[j%5::5])
               for j,v in enumerate(y))

y = [-13]+[2]*14
assert perfect(y,225) and not lowrank(y)
x = [2*(j%15==7)-15*(j==7) for j in range(225)]
z = [sum(x[j::15]) for j in range(15)]
assert perfect(x,225) and perfect(z,225) and lowrank(z)
```

Here y passes every correlation on C₁₅ but cannot come from a Gaussian solution on C₂₂₅.

## A sign branch rejected only after lifting modulo 8

Use the [order-2572 certificate](https://github.com/vatskishan03/Hadamard/blob/d885022144ba6bf4efa8315e14871a3736947527/hadamard/2572/certificate.json) as a reproducible search instance. In [Kumar's reduction, §§81–83](https://github.com/vatskishan03/Hadamard/blob/d885022144ba6bf4efa8315e14871a3736947527/search/NOTES.md#L5303-L5440), A,B are symmetric with just the origin zero. All other entries, including C,D, are signs. Write j∈C₁₆₁ as (k,l)=(j mod 23,j mod 7). The three values at l=0, nonzero squares and nonsquares are x₀,x₊,x₋. Put

    e=(x₊+x₋)/2,   T=(x₊−x₋)/2,   S=x₀−e.
    X(k,l)=e(k)+S(k)1_{l=0}+T(k)χ₇(l),     Y(k)=Σ_l X(k,l)=S(k)+7e(k).

Since x₀∈{0,±1}, Y determines e and S. At a defect e≠0 and T=0. Only the signs of T where e=0 remain. For A,B impose T(−k)=−T(k). At the two zeros e=±1 by symmetry. Thus the compressed energy is 90+2·36+24n₅+48n₇=642, where nⱼ counts entries of magnitude j. This forces n₅+2n₇=20 before placing signs.

Let [U,V]ₖ sum Uᵢ(j)Vᵢ(j+k) over the four blocks and j∈C₂₃. After checking [Y,Y]=642δ₀, the missing equations are

    R = [S,S]+7[T,T]−642δ₀ = 0,     D = [T,S]−[S,T] = 0.

Indeed the nontrivial C₇ Fourier modes replace χ₇ by ±i√7. In any integer quadratic residual replace signs by 1−2b. A residual has form c+2L(b)+4Q(b) with integral linear L and quadratic Q. Reject odd c. Divide by two and solve mod 2. On the affine solution space each residual divided by 4 is quadratic mod 2. To see it, lift each XOR to its integer sum minus twice its pair products mod 4, including constant bits. Therefore a linear combination equal to 1 mod 2 at zero, singles and pairs remains 1 everywhere. Find such a combination by solving over 𝔽₂ with one column per residual, one row per evaluation and right side all ones. No such combination need exist even for inconsistent equations. For signs s,t the residuals 2(1−s) and (1−s)(1−t)−4 reduce after division to x and xy+1 over 𝔽₂, with x=(1−s)/2 and y=(1−t)/2. Substitution detects what linear combinations miss. Check survivors on the original integer equations.

Below are the quotient rows computed from the certificate. Bit 0 is the first free sign in block order and increasing k, keeping k≤11 for A,B. A set bit means −1. The positive branch checks the original 161 positions. Flip bit 0 and pin only the first 40 bits. The remaining 18 bits leave 8 free modulo 4. Just 37 evaluations prove inconsistency modulo 8 on all 256 continuations.

```python
from itertools import combinations

rows = ["6+-----+--x--x--+-----+", "6+++x+--+--++--+--+x+++",
        "+-----++-77--+-5---5+--", "7-+--+--+---5--+---5x--"]
Y = [[dict(zip("+-567x",[1,-1,5,6,7,-7]))[x] for x in r] for r in rows]
e = [[(y>1)-(y<-1) for y in r] for r in Y]
S = [[y-7*d for y,d in zip(r,f)] for r,f in zip(Y,e)]
slots = [(i,j) for i,r in enumerate(e) for j,d in enumerate(r)
         if not d and (i>=2 or j<=11)]
assert len(slots)==58
def signs(mask):
    T = [[0]*23 for _ in Y]
    for k,(i,j) in enumerate(slots):
        T[i][j] = 1-2*((mask>>k)&1)
        if i<2:
            T[i][-j] = -T[i][j]
    return T
def dot(V,W,k):
    return sum(x*w[(j+k)%len(w)] for v,w in zip(V,W) for j,x in enumerate(v))
def equations(mask):
    T = signs(mask)
    return ([dot(S,S,k)+7*dot(T,T,k)-642*(k==0) for k in range(12)]
            +[dot(T,S,k)-dot(S,T,k) for k in range(1,12)])
m = 0x34c1193e52ac4cf
assert not any(equations(m))
T = signs(m)
chi = [0,1,1,-1,1,-1,-1]
F = [[d[j%23]+s[j%23]*(j%7==0)+t[j%23]*chi[j%7] for j in range(161)]
     for d,s,t in zip(e,S,T)]
for i,r in enumerate(F):
    assert [j for j,x in enumerate(r) if abs(x)!=1]==([0] if i<2 else [])
    if i<2:
        assert r[0]==0 and r[1:]==r[:0:-1]
for V in [Y,F]:
    assert [dot(V,V,k) for k in range(len(V[0]))]==[642]+[0]*(len(V[0])-1)

# Wrong sign in a pinned prefix. Eliminate the high 18 bits modulo 4.
def f(v):
    return equations((v<<40)|0x93e52ac4ce)
base = f(0)
assert all(x%2==0 for x in base)
def bits(row):
    return sum(((x//2)&1)<<k for k,x in enumerate(row))
pivots = {}
o,U = 0,[]
for j in range(18):
    v = 1<<j
    z = bits(f(v))^bits(base)
    while z and z.bit_length() in pivots:
        a,b = pivots[z.bit_length()]
        z,v = z^a,v^b
    if z:
        pivots[z.bit_length()] = z,v
    else:
        U.append(v)
z = bits(base)
while z:
    a,b = pivots[z.bit_length()]
    z,o = z^a,o^b
assert len(U)==8
for v in [o]+[o^u for u in U]+[o^u^w for u,w in combinations(U,2)]:
    r = f(v)
    assert all(x%4==0 for x in r)
    assert sum(r[j] for j in (1,3,8,9,10,13,22))%8==4
```

## Recheck the final sign matrix

- [Hanson, order 2396](https://github.com/roberthansonco/hadamard-2396/blob/38b44246668e6ee6ebcd645cd846a0b0334a1224/H_2396.txt.gz) supplies one row of plus/minus signs per line. The uncompressed SHA-256 is `5541488d9d8542767e99d419aa0bb9677a2fe9a1aa647604a506883570bc45b1`.
- [Kumar, order 2572, construction steps 1–3](https://github.com/vatskishan03/Hadamard/blob/d885022144ba6bf4efa8315e14871a3736947527/hadamard/2572/README.md) still needs the conference matrix, Yamada–Kiyasu construction and real doubling after the correlation check. Compare the final CSV of 1 and −1 (ASCII minus, no spaces, LF after each row) with `sha256` in the certificate.

Validate n rows of n signs, then pack each (+ to 1, − to 0). For every unordered pair require `2*(a^b).bit_count()==n`. The two instances give 2,869,210 pairs at distance 1198 and 3,306,306 at 1286 respectively.
