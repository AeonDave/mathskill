# Identify the whole optimal face or an irreducible contradiction

Use max cᵀx subject to Ax≤b with **free variables**. Encode sign restrictions as extra rows before using the equalities below. These reductions use exact linear feasibility and linear algebra.

## Which inequalities are tight at every optimum?

One optimal vertex can suggest false equalities. A positive entry of **any** optimal dual forces tightness at **all** primal optima, since the nonnegative terms in `yᵀ(b−Ax)` sum to zero. A zero multiplier on one dual gives no converse.

For a feasible LP of finite value, solve the following single linear feasibility problem. The [strict complementarity reduction](https://github.com/openai/math/blob/0a7d702ba75d/preprints/Strongly-polynomial-linear-programming-November-24-2026/build/lp.tex#L196-L231) needs no input value of the optimum. Capital letters denote scaled variables.

`α≥1, S=αb−AX≥0, Y≥0, AᵀY=αc, bᵀY=cᵀX, S+Y≥1`.

Divide X,Y by α. The last inequality replaces componentwise strict positivity by a common scale. Conversely, a strictly complementary pair exists by LP strict complementarity and scales to meet these inequalities. In general, homogenize **all** constants, including those in weak constraints and equalities, and require each strict slack to be ≥1. A fixed positive tolerance in the original coordinates can discard the entire face.

- `Y_i>0` certifies universal tightness. `S_i>0` supplies a single optimum slack there. These exhaust the rows.
- If I is the positive support of Y, the optimal face is exactly the feasible set cut out by `A_I x=b_I`, since `AᵀY=αc`. Its dimension is `d−rank A_I`. Small moves in either direction in the kernel preserve all remaining strict slacks at X/α. A kernel vector therefore generates a second optimum whenever the dimension is positive.

```python
from sympy import Matrix as M, Rational as R
h = 10**12
A = M([[1,0],[2,0],[-1,0],[0,1],[0,-1]])
b,c = M([1,2,0,R(1,h),0]), M([1,0])
x,y = M([1,0]), M([1,0,0,0,0])
assert min(b-A*x)>=0 and min(y)>=0 and A.T*y==c and b.dot(y)==c.dot(x)
assert [i for i,t in enumerate(b-A*x) if t==0] == [0,1,4]
a = 2*h
X,Y = M([a,1]), M([h,h//2,0,0,0])
S = a*b-A*X
assert min(S)>=0 and min(Y)>=0 and min(S+Y)>=1
assert A.T*Y==a*c and b.dot(Y)==c.dot(X)
I = [i for i,t in enumerate(Y) if t>0]
assert I==[0,1] and A.cols-A[I,:].rank()==1
assert min(b-A*M([1,R(1,h)]))==0  # second optimum
```

Row 1 (zero-based) was forced despite the first dual's zero multiplier. Row 4 was tight by accident. With c=0 the same calculation recovers the affine hull of any nonempty polyhedron, including one with no vertices.

## Compress a Farkas multiplier into an irreducible subsystem

Given y≥0 with Aᵀy=0 and bᵀy<0, normalize to bᵀy=−1. For `D=[Aᵀ; bᵀ]`, preserve Dy while dropping positive entries. This obtains the [circuit support bound](https://github.com/openai/math/blob/0a7d702ba75d/preprints/Strongly-polynomial-linear-programming-November-24-2026/build/lp.tex#L175-L194) from an arbitrary exact ray.

```python
from sympy import Matrix as M, zeros

def shrink(A,b,y):
    assert min(y)>=0 and A.T*y==zeros(A.cols,1) and b.dot(y)<0
    y = y/(-b.dot(y))
    D = A.T.col_join(b.T)
    while True:
        I = [i for i,v in enumerate(y) if v>0]
        N = D[:,I].nullspace()
        if not N:
            return I,y
        z = N[0] if max(N[0])>0 else -N[0]
        t = min(y[i]/w for i,w in zip(I,z) if w>0)
        for i,w in zip(I,z):
            y[i] -= t*w

A,b = M([[1,0],[0,1],[-1,-1],[1,0],[-1,0]]), M([0,0,-1,0,-1])
I,y = shrink(A,b,M([1,1,1,1,1]))
assert min(y)>=0 and A.T*y==zeros(2,1) and b.dot(y)==-1
D = A.T.col_join(b.T)
assert D[:,I].rank()==len(I)<=A.rank()+1
for J in ([0,1,2], [3,4]):
    assert D[:,J].rank()==len(J) and D[:,J]*M.ones(len(J),1)==M([0,0,-1])
```

Each step deletes a row and keeps nonnegativity. Independent surviving columns give uniqueness of the normalized ray **on this support**. Any infeasible proper subset would yield a different normalized ray there by Farkas, a contradiction. This proves inclusion minimality. The example admits both a three-row obstruction and a two-row one. Minimum cardinality is a separate search.

## Audit a complexity claim

The November 2026 [paper, Theorem 1 and model](https://github.com/openai/math/blob/0a7d702ba75d/preprints/Strongly-polynomial-linear-programming-November-24-2026/build/introduction.tex#L13-L45) treats real inputs with exact scalar operations. The [formal optimization result](https://github.com/openai/math/blob/0a7d702ba75d/lean/OAI/Optimization/LinearProgramming/Optimization.lean#L13-L16) uses a [fixed rational RAM and output contract](https://github.com/openai/math/blob/0a7d702ba75d/lean/ComparatorChallenges/LinearProgramming.lean#L116-L170). For positive m,d the instruction bound is polynomial in m+d and intermediate scalar bit lengths are polynomial in input bits. Its finite output requires an optimal pair of equal value. **Strict** complementarity is extra. Its unbounded output includes a feasible point and a ray normalized to gain 1. A direction alone could certify the recession inequalities of an empty system.

A dimension-only operation count does not follow from repeated bisection to a tolerance set by input denominators. A polynomial bit bound does not follow from counting operations either. Squaring 2 repeatedly takes k multiplications and reaches 2ᵏ+1 bits. No path of adjacent basic solutions is required by this contract. For lower bounds on such moves see `math-discrete-geometry`.
