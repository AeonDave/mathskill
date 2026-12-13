# Complete spectral bounds, derivatives and a checkable scalar domain

## Decide which constant is being used

For a complex n×n matrix A let † denote adjoint and use W(A)={x†Ax : ‖x‖₂=1}. For F(z)=Σ zʲ Bⱼ with m×m matrix coefficients, evaluate F[A]=Σ Aʲ⊗Bⱼ. All norms here are Euclidean operator norms. A **complete** bound gives

    ‖F[A]‖ ≤ C max_{z∈W(A)} ‖F(z)‖

uniformly in m. Pad with zeros for rectangular coefficients. [Crouzeix–Palencia, Thm 6 and corollary](https://arxiv.org/pdf/1702.00668#page=6) give 1+√2. For C=2 see the 2026 [direct argument](https://github.com/openai/math/blob/0a7d702ba75d/preprints/A-direct-proof-of-the-complete-Crouzeix-inequality-September-26-2026/build/main.tex#L58-L69), [matrix proof entry point](https://github.com/openai/math/blob/0a7d702ba75d/lean/OAI/Analysis/NumericalRange/Main.lean#L61-L63), [finite polynomial target including sharpness](https://github.com/openai/math/blob/0a7d702ba75d/lean/ComparatorChallenges/CompleteCrouzeix.lean#L5-L33) and [Hilbert space target](https://github.com/openai/math/blob/0a7d702ba75d/lean/ComparatorChallenges/CrouzeixHilbert.lean#L95-L153). The latter uses the **closure** of W(A) for bounded operators, holomorphic functions on a neighbourhood, and rational functions with poles outside the closure. A scalar result alone would not justify substituting a column of polynomials. To witness sharpness take A with only A₁₂=2 nonzero in size two and F(z)=z. The range is the closed unit disk by varying the relative phase and moduli of the coordinates, while ‖A‖=2.

### When a pole falls inside W(A)

Look for an annulus. If R>1 and ‖A‖, ‖A⁻¹‖ ≤ R, [Putinar–Tsikalas 2026, Thm B and Cor. 5.3](https://arxiv.org/pdf/2611.01503#page=5) give the complete constant 2 on 1/R ≤ |z| ≤ R. Check R⁻²I ≤ A†A ≤ R²I. For example A with rows (0,R),(1/R,0) has A=A⁻¹ and 0∈W(A). The Laurent test z+1/z has annular maximum R+1/R and evaluates to 2A. The ratio tends to 2. A gap in the eigenvalue moduli alone cannot certify the inner radius.

## Spend the constant once

- For steps Fⱼ[A] on the **same A**, form their ordered product as matrix polynomials before applying the bound. A factor C per step can create fictitious instability. To bound accumulated energy stack Gⱼ=Fⱼ⋯F₁ vertically. If Σ Gⱼ(z)†Gⱼ(z) ≤ M²I on the boundary of an enclosing polygon, then Σ ‖Gⱼ[A]v‖² ≤ C²M²‖v‖². Noncommuting coefficients are fine. Changing the base A between steps destroys the product identity.
- For a block Krylov action on v=Σ vᵢ⊗eᵢ let Q be an isometry onto a subspace containing Aʲvᵢ for all i and 0≤j<k. Write B=Q†AQ, U=Q⊗I. Then F[A]v−U F[B]U†v is unchanged on subtracting any polynomial P of degree <k from F, by induction on powers. With a common numerical-range constant C for A and B, W(B)⊆W(A) so the error is ≤ 2C ‖v‖ max_{W(A)} ‖F−P‖. For a test of degree d, taking k=d+1 preserves the output exactly with at most (d+1)m basis vectors when using just this span. See the [bounded-operator corollary and compression proof](https://github.com/openai/math/blob/0a7d702ba75d/preprints/The-complete-Crouzeix-theorem-September-23-2026/build/main.tex#L1175-L1239). A *strict* violation would survive compression by choosing a witnessing v. A success on one v says nothing about the other inputs.

### Bound derivatives without computing an eigenbasis

For k≥1 and arbitrary directions ‖Eⱼ‖≤1 form the (k+1)-block upper bidiagonal matrix T with A on the diagonal and r βⱼ Eⱼ immediately above it, r>0. Use the weights of the [Crabb matrix, Lewis–Overton §4](https://arxiv.org/pdf/1901.00050#page=10). Take v₀=vₖ=1 and vᵢ=√2 at the interior indices, βⱼ=2/(vⱼ₋₁ vⱼ).

Then W(T) lies in W(A) enlarged by a disk of radius r. The diagonal contribution is a convex combination by convexity of W(A). For unit block vector x the rest is bounded by

    r Σ βⱼ ‖xⱼ₋₁‖ ‖xⱼ‖ ≤ r Σ (‖xⱼ₋₁‖²/vⱼ₋₁² + ‖xⱼ‖²/vⱼ²) = r.

The product of these k weights is 2. This is optimal among positive weights keeping the same scalar quadratic bound. Testing the bound at v/‖v‖ gives Σ βⱼ vⱼ₋₁ vⱼ ≤ 2k and AM–GM gives ∏ βⱼ ≤ 2.

The top-right block of F[T] collects exactly the words with k ordered insertions and carries the factor 2rᵏ. Sum over all k! permutations of the directions to obtain 2rᵏ times the mixed Fréchet derivative. Therefore for every polynomial P of degree <k,

    ‖DᵏF[A] (E₁,…,Eₖ)‖ ≤ (C/2) k! r⁻ᵏ max_{dist(z,W(A))≤r} ‖F(z)−P(z)‖.

Use a numerical-range constant valid for **every** T, including all orders of insertion. A matrix-specific constant can fail even at A=0. Taking F(z)=zᵏ, Eⱼ=I and P=0 gives equality at C=2. Optimize r against the remainder bound. For rational F take radii keeping every pole outside the enlarged set and expand the resolvent along the superdiagonal for the block identity.

## Certify the boundary instead of sampling it

For each complex normal a of a proposed polygon verify (āA+aA†)/2 ≤ hI. This gives Re(āz)≤h for every z∈W(A). To bound a polynomial F on the resulting bounded polygon it suffices to check edges by the scalar maximum principle applied to each y†F(z)x. For rational functions exclude poles throughout the filled polygon, then clear the common denominator with its squared modulus.

On an affine edge z(t), 0≤t≤1, put H(t)=sI−F(z(t))†F(z(t)). Verify nonnegativity of **all coefficients in u** of det(uI+H(t)). They are real, and their nonnegativity is equivalent to H(t) being PSD since a negative eigenvalue gives a positive root. This needs only m coefficient tests. For rational data use exact square-free decomposition and real-root counts. A nonzero real polynomial must start positive just right of 0 and have no odd-multiplicity root in (0,1).

```python
from sympy import I, QQ, Matrix, Poly, Rational as Q, eye, expand, symbols
t,u = symbols("t u", real=True)
def nonnegative(f):
    p = Poly(expand(f),t,domain=QQ)
    if p.is_zero:
        return True
    if p.terms()[-1][1] < 0:   # sign just to the right of zero
        return False
    for g,m in p.sqf_list()[1]:
        ends = int(g.eval(0)==0) + int(g.eval(1)==0)
        if m%2 and g.count_roots(0,1)>ends:
            return False
    return True

def bounded(B,s):             # B* B <= s I
    H = s*eye(B.cols)-B.H*B
    return all(map(nonnegative, Poly((u*eye(B.cols)+H).det(),u).all_coeffs()))

A = Matrix([[-3,2],[0,3]])/4
X,Y = (A+A.H)/2,(A-A.H)/(2*I)
assert X**2==Q(5,8)*eye(2) and Y**2==eye(2)/16
P = [-1-I/4, 1-I/4, 1+I/4, -1+I/4]
def F(z):
    return Matrix([[1-z**2,0],[z/2,Q(1,2)]])
assert all(bounded(F(z),1) for z in P)
assert not bounded(F(I/4),1)    # x=(1,i)/sqrt(2) has x* A x=i/4
def check(s):
    return all(bounded(F(a+t*(b-a)),s) for a,b in zip(P,P[1:]+P[:1]))
assert not check(1) and check(Q(37,32))
```

Here ‖F(z)‖≤1 at every polygon vertex but fails even on W(A). The edge certificate gives ‖F[A]‖≤C√(37/32). A failed check on an **outer** polygon alone is inconclusive. To refute the proposed scalar-domain maximum supply a point of W(A), as done here.

## A spectral-norm trap and a finite alternative

For a normal A diagonalized unitarily and scalar polynomial f, the derivative acts in the eigenbasis as entrywise multiplication by Dᵢⱼ=f[λᵢ,λⱼ] with f′ for **every** equal pair. Expand powers and sum the geometric progressions. Thus max |Dᵢⱼ| gives the Frobenius-to-Frobenius norm. For spectral-to-spectral it is only a lower bound. Take A=diag(0,1), f(z)=z+2z²−2z³. Then D has rows (1,1),(1,−1). Perturb in direction D itself. The output is all ones, so the ratio is √2. This is exact since the Frobenius norm of a 2×2 input is at most √2 times its spectral norm.

For a **fixed** A avoid invoking any universal constant when the following certificate is cheaper. Write the derivative as

    L(E) = Σᵢⱼ dᵢⱼ Uᵢ E Vⱼ.

For f(z)=Σ aₖ zᵏ use Uᵢ=Aⁱ, Vⱼ=Aʲ and dᵢⱼ=a_{i+j+1} (indices from zero, missing coefficients zero). For diagonal A use coordinate projections and the divided differences above. Find Hermitian X,Y and t≥0 with

    [ X   D ] ≥ 0,    Σ Xᵢⱼ Uᵢ Uⱼ† ≤ t I,    Σ Yᵢⱼ Vᵢ† Vⱼ ≤ t I.
    [ D†  Y ]

Then ‖L(E)‖ ≤ t ‖E‖. Factor the first block as [P; Q][P; Q]†, so D=P Q†. Sandwich identical copies of E between the block row [Uᵢ] (P⊗I) and the block column (Q†⊗I)[Vⱼ]ᵀ (stack the Vⱼ without transposing their entries). Both have norm at most √t. For the counterexample take X=Y=√2 I since D†D=2I. For larger problems have an SDP solver suggest entries and check all three PSD inequalities with exact or enclosed arithmetic, as in `math-optimization`. Failure to find a certificate at t need not give a perturbation violating it.
