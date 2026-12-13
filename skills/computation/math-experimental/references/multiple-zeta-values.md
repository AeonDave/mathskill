# Reduce multiple zeta candidates before an integer-relation search

## Fix orientation with an asymmetric word

Use decreasing indices `n₁>…>n_d≥1` and first exponent ≥2. This is the [PARI convention](https://pari.math.u-bordeaux.fr/dochtml/html/Transcendental_functions.html#zetamult) and the [Zagier target](https://github.com/openai/math/blob/0a7d702ba75d/lean/ComparatorChallenges/ZagierMZV.lean#L42-L68). Reverse the exponent list when reading the [Hoffman target](https://github.com/openai/math/blob/0a7d702ba75d/lean/ComparatorChallenges/HoffmanBasis.lean#L9-L23), which uses increasing indices with the **last** exponent ≥2. A dimension check is blind to this bug because reversal permutes all words of a given weight.

PARI/GP 2.17.4. Flag 12 requests exactly weight 5 and returns the index vector too. Decode it by indexing (a `t_VECSMALL` cannot be passed directly to `apply`). The second argument 1 to `zetamult` permits ties and changes the answer by a merged-index term at depth two.

```gp
? default(realprecision,60);
? [Z,M]=zetamultall(5,12); print([type(M),#Z,vector(#M,i,Vec(zetamultconvert(M[i])))])
["t_VECSMALL", 8, [[5], [4, 1], [3, 2], [3, 1, 1], [2, 3], [2, 2, 1], [2, 1, 2], [2, 1, 1, 1]]]
? A=zetamult([2,3]); B=zetamult([3,2]); C=zetamult([4,1]);
? print([round(10^10*A),round(10^10*B),round(10^10*C)])
[7115661976, 2288103976, 965511600]
? print([abs(zetamult([2,1])-zeta(3))<10^-48,abs(zetamult([2,3],1)-A-zeta(5))<10^-48])
[1, 1]
```

## Test which double sums reduce using these equations

Let `Z_i=ζ(i,w−i)` for 2≤i<w. Build `M Z = B V`, where V starts with ζ(w), followed by `ζ(r)ζ(w−r)` for 2≤r≤w/2. Use three sources of rows.

- [Euler's sum formula, §2](https://arxiv.org/pdf/1602.03399#page=2) gives `Σ Z_i = ζ(w)`.
- Split the product at equal summation indices to get `Z_r + Z_s = ζ(r)ζ(s) − ζ(w)` for s=w−r. Double the coefficient when r=s.
- Starting with `x^(−r)y^(−s)` for positive integers x,y, multiply by `(x+y)/(x+y)` at each step. Each branch reduces one exponent and adds a denominator x+y. Stop at the first exponent zero. Counting paths by their last step gives `binom(i−1,r−1)+binom(i−1,s−1)` copies of Z_i after summation.

```python
from math import comb
from sympy import Matrix

def system(w):
    assert w >= 3
    I = list(range(2,w))
    R = list(range(2,w//2+1))
    rows = [[1]*len(I)]
    rhs = [[1]+[0]*len(R)]
    for j,r in enumerate(R):
        s = w-r
        rows.append([int(i==r)+int(i==s) for i in I])
        rows.append([comb(i-1,r-1)+comb(i-1,s-1) for i in I])
        rhs += [[-1]+[int(k==j) for k in range(len(R))],
                [ 0]+[int(k==j) for k in range(len(R))]]
    return Matrix(rows), Matrix(rhs)

M,B = system(5)
D = Matrix([[9,-4],[-11,6],[4,-2]])
assert M.det() != 0 and M*D == 2*B
M,B = system(8)
v = Matrix([-2,5,0,-5,2,0])
assert M.rank() == 5 and M*v == Matrix.zeros(M.rows,1)
U = Matrix([[6,-3,-3,-1,1,0,0],[8,-4,-4,0,0,1,1]])
assert U*M == Matrix.zeros(2,6)
assert U*B == Matrix([[10,-6,0,0],[11,-8,0,2]])
```

At weight 5 each row of D/2 is a proved reduction. In particular `2ζ(3,2)=6ζ(2)ζ(3)−11ζ(5)`. At weight 8 a linear combination of the six Z_i reduces by these rows iff its coefficients annihilate v. Thus Z₄ reduces, Z₅ alone can supply the one remaining coordinate, and Z₄ cannot. A nonzero kernel only diagnoses what the chosen equations leave undecided.

Use **both** kernels. Any row u annihilating M on the left gives a proved relation `(u B)V=0`. At weight 8 the two rows of U eliminate `ζ(2)ζ(6)=(5/3)ζ(8)` and `ζ(4)²=(7/6)ζ(8)`. For a double sum, try only `ζ(8), ζ(3)ζ(5), ζ(5,3)`. Otherwise PSLQ can return a short relation with coefficient zero on the target even at high precision. This is a spanning list for the double sums, with no independence assumption.

## Size the full search

If using the December 2026 [Hoffman basis declarations](https://github.com/openai/math/blob/0a7d702ba75d/lean/OAI/NumberTheory/Transcendence/MixedTate/HoffmanBasis.lean#L13-L28) with [their definitions](https://github.com/openai/math/blob/0a7d702ba75d/lean/ComparatorChallenges/HoffmanBasis.lean#L33-L50), generate ordered words over 2,3 of weight w. Recursively prepend either symbol to words of the remaining weight. Start with the empty word for 0 and no words for negative weights. This gives `d_w=d_{w−2}+d_{w−3}`, hence four columns at weight 8. Products already lie in their span. Appending all products creates dependencies before the target enters PSLQ. A basis theorem supplies no coordinates for a new word.

The hypothesis covers ordinary convergent MZVs over Q or the algebraic numbers. Alternating Euler sums, regularizations and denominators with shifts require separate reductions. See [databases-and-lookup.md](databases-and-lookup.md) for tabulated data.
