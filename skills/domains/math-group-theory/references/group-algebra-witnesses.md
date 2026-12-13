# Verify one-sided inverses in a group algebra

For a field K and finite sums in K[G], search for **three** elements `ab=1, ac=0, c≠0`. This suffices since ba=1 would imply c=bac=0. Conversely `c=1−ba` works whenever ab=1 but ba≠1. Searching for a shorter annihilated vector can avoid reducing all of ba. The [October 2026 manuscript, first theorem](https://github.com/openai/math/blob/0a7d702ba75d/preprints/A-Torsion-Free-Group-Algebra-That-Is-Not-Directly-Finite-October-4-2026/build/sections/introduction.tex#L13-L24) uses this pattern over F₂ with a torsion-free finitely presented group.

Keep the following September results separate.

- The [zero-divisor construction](https://github.com/openai/math/blob/0a7d702ba75d/lean/OAI/Algebra/GroupRing/Main.lean#L9-L20) targets two [nonzero factors over F₂](https://github.com/openai/math/blob/0a7d702ba75d/lean/ComparatorChallenges/TorsionFreeZeroDivisors.lean#L28-L35) with product zero. It has no right-inverse requirement.
- The [finitely presented one-sided inverse declaration](https://github.com/openai/math/blob/0a7d702ba75d/lean/OAI/RingTheory/DirectFiniteness/FinitelyPresented.lean#L35-L41) gives a finite field of characteristic two and a group containing **odd prime torsion**. It cannot certify the combined hypotheses of the October construction.

## Separate equations from inequations

For `a=Σ α_i u_i, b=Σ β_j v_j⁻¹` put one vertex at each **occurrence** (i,j) with mass α_i β_j and word `u_i v_j⁻¹`. To verify ab=1 subtract one unit of mass at a vertex proved to carry the identity, or add a new vertex of mass −1 there. Repeat with c and no subtraction to verify ac=0.

Join vertices only by proved equalities. A simultaneous right step `(u,v)→(ut,vt)` preserves uv⁻¹ even in a noncommutative group. A left step generally only conjugates it. A relator derivation or a product of conjugates of relators suffices for an equality. No complete word problem algorithm is needed.

- If every component has total mass zero **in K**, the equation is proved. Components may later merge without damage. A nonzero component sum alone cannot refute it since additional equalities may exist.
- A spanning tree per component suffices. Move each leaf's mass to its parent and check the root residual. This gives a sparse flow certificate in any characteristic. For unit masses over F₂ the [simultaneous-step criterion](https://github.com/openai/math/blob/0a7d702ba75d/preprints/A-Torsion-Free-Group-Algebra-That-Is-Not-Directly-Finite-October-4-2026/build/sections/algebra.tex#L56-L120) gets the required parity without finding components. All odd degrees force even component sizes. One even-degree exception forces exactly its component odd. Before the subtraction, verify that this exceptional vertex carries the identity. Preserve parallel edges and identify a step with its reverse.
- For c≠0 instead protect **one** coefficient. Prove a nonzero total at a word and prove it distinct from every outside contribution that could cancel it. A representation separating it from all those words suffices. Mere failure to derive equality gives no separation.

Fast filters before presentation search. Augmentation forces `ε(a)ε(b)=1` and `ε(c)=0`. For each conjugacy class the coefficient sums of ab and ba agree by pairing uv with vu. Thus every class sum of the defect `e=1−ba` vanishes, including its identity coefficient. In F₂ with b obtained by inverting the terms of a, the support of a must have odd size.

## Quantify the obstruction to finite models

Every finite-dimensional unital representation over K kills c. In square matrices AB=I forces A invertible, hence AC=0 forces C=0. For a finite quotient, use its regular representation. Even different quotients separating a protected term from each of its finitely many rivals would combine by a direct product to give a contradiction. At least one rival must be indistinguishable from that term in **every** finite quotient. See `math-geometric-group-theory` for an infinite action proving a word invisible in finite quotients is nontrivial.

Even a finite-dimensional representation ρ over an infinite extension of K cannot distinguish a protected support element g from all other terms. Otherwise, for each rival h pick a matrix entry differing on ρ(g),ρ(h) and rescale it affinely to 1 at g and 0 at h. Multiply these affine functions. On the support this isolates the coefficient of g, yet the product is a linear combination of entries of tensor powers of ρ, including degree zero. Each such representation kills c, a contradiction. Taking direct sums shows that at least one rival remains indistinguishable by **all** finite-dimensional representations over a fixed extension.

There is a quantitative test even when the words are only approximately represented by permutations. Evaluate the three sums as square matrices A,B,C over the original field. If C uses s permutations and at least m columns retain a nonzero coefficient, then

`m ≤ s rank(C) ≤ s (rank(I−AB)+rank(AC))`.

Indeed, a row basis must cover the nonzero columns and each row has at most s entries in its support. Restricting A to the image of C can lose at most nullity(A), which is at most rank(I−AB) since the image of AB lies in that of A. If the two residuals together have only h bad columns counted with multiplicity, necessarily `m≤sh`. To use this on approximate generator actions, charge each derived equality the sum of the moved-point counts of its relator occurrences. Conjugation preserves that cost and composing permutations is subadditive in it.

The factor s is real. This binary example attains the inequality. A real rank computation would use the wrong field.

```python
from sympy import eye
from sympy.polys.domains import GF
from sympy.polys.matrices import DomainMatrix

def rank2(M):
    return DomainMatrix.from_Matrix(M).convert_to(GF(2)).rank()

I = eye(3)
A = (I+I[:,[0,2,1]]+I[:,[1,2,0]])%2
B = I
C = (I+I[:,[1,0,2]])%2
m = sum(any(C[:,i]) for i in range(C.cols))
assert rank2(A*C)==0 and (A*C).rank()==1
assert m==2==2*rank2(C)==2*(rank2(I-A*B)+rank2(A*C))
```

## Reject a support radius by growth

A nonzero e gives `e²=e, ae=eb=0`. The n² elements `E_ij=b^i e a^j` for 0≤i,j<n multiply as matrix units. They are independent since `e a^k E_ij b^l e` equals e for (k,l)=(i,j) and zero otherwise. A stronger test uses only support radii R_a,R_b, with no bound needed on c. Already all `b^i a^j` are independent. In a finite relation take the smallest active j and multiply on the right by `b^j c`. Since ac=0, only that column survives. Multiplying on the left by `a^i` for the largest active i in that column kills all but its leading coefficient times c, impossible.

Thus the radius-T word ball must contain at least as many elements as nonnegative integer pairs satisfying `i R_b + j R_a ≤ T`. For a common radius R and T=2nR this requires at least `(2n+1)(n+1)` elements. A single smaller ball refutes the proposed support bound.
