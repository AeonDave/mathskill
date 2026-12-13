# Recover a diagonal sum from counts with fixed substitutions

Suppose `Σ_x p_x(X)` is cheap for fixed X, even after fixing a few coordinates of x, but the target is `Σ_x p_x(x)`. Substituting first may reconnect the graph of a transfer matrix or factorization. The [Boolean substitution lemma and Taylor construction](https://github.com/openai/math/blob/0a7d702ba75d/preprints/The-Exponential-Time-Hypothesis-is-False-October-25-2026/build/main_full_version.tex#L1886-L1976) give a way to pay for just the coordinates involved in corrections.

## Test the degree in the right variables

Let each coordinate range over a finite alphabet with distinguished value 0. For every fixed x suppose p_x(X) is a sum of functions each depending on at most d **distinct coordinates of X**. Dependence on x is unrestricted. A degree-d polynomial in X suffices. For a known sparse expansion, retain only E contained in a possible interaction support.

1. For each E of size ≤d choose a nonzero symbol t_i per i∈E. Restrict the sum to `x_E=t`.
2. For U⊆E evaluate at X equal to t on U and baseline 0 everywhere else, including E∖U. Keep x fixed on **all of E**. Add the restricted sum with sign `(−1)^(|E|−|U|)`.
3. Include E empty once. The result is the diagonal sum, over any commutative ring without division.

For fixed x, expand each evaluation operator as evaluation at 0 plus the difference between evaluation at x_i and at 0. Differences outside the term's support kill it. A zero x_i kills that difference too. Regroup by E and t to obtain the recipe. For a common alphabet of size b this takes at most `Σ_{j≤d} binom(n,j) [2(b−1)]^j` restricted calls. Compare that product with the cost of the original sum. Speed requires a cheap restricted evaluator.

## Test on a statistic with dependent edges

Each site has one outgoing edge i→π(i). For all ternary colorings x sum the number of unordered pairs of distinct **edge occurrences** that are both monochromatic. Use `p_x(X)=[z²] ∏_i (1+z [x_i=X_{π(i)}])`. Only two X coordinates can enter. After fixing X the restricted sum factors by source i. An unpinned site gives 3+z and a pinned site gives `1+z[t_i=X_{π(i)}]`.

```python
from itertools import combinations, product
from math import comb

def diagonal(n,b,d,restricted):
    total = 0
    for j in range(min(n,d)+1):
        for E in combinations(range(n),j):
            for t in product(range(1,b),repeat=j):
                pins = dict(zip(E,t))
                for k in range(j+1):
                    for U in combinations(E,k):
                        X = {i:pins[i] for i in U}
                        total += (-1)**(j-k)*restricted(pins,X)
    return total

pi = [1,0,3,4,2]
def restricted(pins,X):
    a,b,c = 1,0,0
    for i,j in enumerate(pi):
        u,v = (1,int(pins[i]==X.get(j,0))) if i in pins else (3,1)
        a,b,c = u*a,u*b+v*a,u*c+v*b
    return c

def direct():
    return sum(comb(sum(x[i]==x[j] for i,j in enumerate(pi)),2)
               for x in product(range(3),repeat=len(pi)))

assert diagonal(5,3,2,restricted)==direct()==324
assert diagonal(5,3,1,restricted)!=direct()
assert comb(5,2)*3**3==270  # false independent-edge prediction
```

The two edges of the 2-cycle impose the same equality. Their joint event costs one independent color constraint. The other nine pairs each cost two. For binomial moments through order r, raise the support cutoff to d=r unless fewer distinct target sites are possible. Reuse those larger calls for all orders at once. For this π the cubic coefficient is 162, while stopping at two pins returns 144.

## When only a few parameter values separate

For a degree-D polynomial H whose factors separate at Q distinct nodes t, values alone can fail. Try `J=⌊D/Q⌋+1` Taylor coefficients per node. Replace a coupled linear input `P(t+z)·x` by `P(t)·x + (P(t+z)−P(t))·X`. Each occurrence of X now costs a power of z, so degree j in z involves at most j auxiliary coordinates for polynomial factors. Use the diagonal formula modulo z^J with d=J−1. Check that the fixed corrections and pinning still permit the evaluator.

Over a field, distinct nodes suffice since a difference vanishing modulo every `(T−t)^J` is divisible by their product of degree QJ>D. Over a ring require pairwise unit differences for this interpolation argument. Retain coefficients by truncated multiplication. Replacing them by ordinary derivatives loses information in characteristic p, where T^p has zero derivative.
