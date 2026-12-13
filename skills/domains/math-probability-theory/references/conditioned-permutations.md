# Condition a random permutation without rejection

A random switch network sends input i to output j, so `Π[j,i]=1`. Let J be a nonempty marked set, Q its complement. G means **every cycle visits J**. A simulation may never see G. Compute its probability and draw a valid input string directly.

## When one-particle probabilities suffice

Use independent optional transpositions, of arbitrary biases, interleaved with fixed permutations. Form K=EΠ by applying the mean switches in order. Each switch (i,j) with probability p acts as `I−p ddᵀ` for `d=e_i−e_j`. All minors are affine along a rank-one change because selecting two changed columns gives zero. By Cauchy–Binet and independence, **every** expected minor of Π equals the corresponding minor of K. This also applies to products of independent random rank-one updates with fixed directions and integrable scalar weights. The cycle interpretation below requires permutations.

Let B=I−K_QQ. Use the [exterior moments lemma and conditional next-pin proposition](https://github.com/openai/math/blob/0a7d702ba75d/preprints/Spontaneous-magnetization-in-the-quantum-Heisenberg-ferromagnet-September-24-2026/build/source/sections/03-exposure.tex#L209-L356).

- `P(G)=det B`. On each realized permutation, `det(I−Π_QQ)` is 0 for an internal cycle and 1 otherwise because the remaining paths give a nilpotent matrix. Take expectations by expanding in minors.
- If positive, `H=K_JJ+K_JQ B⁻¹ K_QJ` gives the conditional probabilities of the **next** marked visit, including a possible return to the start. In fact for the induced permutation Σ on J, `E[det(I−WΣ) | G]=det(I−WH)`. Expand `det(I−diag(W,I_Q)Π)` in minors, then eliminate the Q block on G. Outside G an internal cycle forces zero for every W. Comparing linear terms gives H. To count returns from T⊆J into T, sum the entire T×T block. The trace counts fixed points only.
- Independence goes into the **unconditioned** calculation. One fair bit controlling both swaps (0,2) and (1,3), with J={0,1}, gives P(G)=1/2 while det B=1/4. Matching marginal switch probabilities does not justify the determinant.

## Turn the determinant into a sampler or a counting certificate

Fix a prefix of switch outcomes. Rebuild K with these factors deterministic and the suffix still independent. Let D be det B and D₀,D₁ its values after fixing the next bit. Each live prefix has D>0. Choose 1 with probability `p D₁/D`, where `D=(1−p)D₀+pD₁`. The ratios telescope to the original word probability divided by P(G) for each valid word. A zero determinant prunes the entire branch.

For m **fair** bits left, `2ᵐD` is the exact number of valid completions. A single uniform integer in that range selects a word by subtracting the size of the skipped branch. The check below compares the whole unranking map with cycle tracing on the original switches.

```python
from itertools import product
from sympy import eye, Rational as R

switches = [(0,2),(0,3),(1,3),(1,2),(2,3)]
m = len(switches)
I = eye(4)

def kernel(prefix):
    K = I
    for (i,j),p in zip(switches, prefix+(R(1,2),)*(m-len(prefix))):
        d = I[:,i]-I[:,j]
        K = (I-p*d*d.T)*K
    return K

def count(prefix):
    c = 2**(m-len(prefix))*(eye(2)-kernel(prefix)[2:,2:]).det()
    assert c.is_Integer and c>=0
    return int(c)

def unrank(r):
    assert 0<=r<count(())
    w = ()
    while len(w)<m:
        left = count(w+(0,))
        bit = int(r>=left)
        w += (bit,)
        r -= bit*left
    assert r==0
    return w

def follow(word):
    # Apply output swaps to input images and trace actual cycles.
    f = list(range(4))
    for (i,j),b in zip(switches,word):
        if b:
            f = [j if x==i else i if x==j else x for x in f]
    seen, exits = set(), []
    for start in (0,1):
        x = f[start]
        while x>=2:
            seen.add(x)
            x = f[x]
        exits.append(x)
    return exits if len(seen)==2 else None

good = [w for w in product((0,1),repeat=m) if follow(w)]
assert count(())==len(good)==19 and count((1,))==10
assert [unrank(r) for r in range(19)] == good
K = kernel(())
H = K[:2,:2]+K[:2,2:]*(eye(2)-K[2:,2:]).inv()*K[2:,:2]
assert H[1,0] == R(sum(follow(w)[0]==1 for w in good),19) == R(9,19)
```

For long networks precompute suffix means S and maintain the realized prefix P. At a live step `K=S(I−p ddᵀ)P`. Replacing p by b changes B by `(b−p)uvᵀ` with `u=(Sd)_Q, v=(Pᵀd)_Q`. The determinant lemma gives `D_b/D=1+(b−p)vᵀ B⁻¹u`. Solve once for both branches and update the inverse only on the chosen nonzero branch. Use exact arithmetic for counting. A small negative floating determinant is not a pruning certificate.

**Limit of the reduction.** Even on G, H alone does not give joint routing probabilities. Mark all four sites and take four independent fair switches (0,1),(2,3),(0,2),(1,3) in that order. Every input ends uniformly, yet inputs 0 and 1 always leave on opposite parities. The event that they reach 0 and 2 respectively is impossible. A uniform permutation has the same H and gives that event probability 1/12. Realize it with independent adjacent switches indexed by left endpoint i=0,1,0,2,1,0 and swap probabilities (i+1)/(i+2). Each descending run inserts the newest label in a uniformly chosen position by telescoping the probabilities of consecutive swaps. Conditional on that position, the other labels keep their previous relative order.
