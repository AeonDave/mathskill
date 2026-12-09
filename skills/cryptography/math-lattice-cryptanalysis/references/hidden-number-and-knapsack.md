# Which observations constrain the unknown?

## Hidden numbers: specify the observation channel

In the [Boneh–Venkatesan DH result (1996)](https://crypto.stanford.edu/~dabo/pubs/abstracts/dhmsb.html), the hypothesis is access to an oracle for leading bits of related modular products. A single ordinary DH transcript is not such an oracle. In (EC)DSA leakage studies distinguish the signature group **order** from the base field modulus; a timing observation, an exact prefix, a known bit length, and a bit reported only on selected samples are four different experiments. An extended HNP with several bounded components per observation also has more unknowns; do not model those components as additional independent signatures.

For an exact interval [L,U], the centered observation has radius (U−L)/2 about (U+L)/2; multiply through by two to avoid rounding half-integers. If the interval wraps modulo q, unwrap it before computing a midpoint. Centering reduces the enclosing radius; it does not add information. A noisy label does not justify a hard interval at all unless errors are accounted for. Check the original interval for every accepted candidate, not just its aggregate squared residual.

**A non-identifiability certificate.** Two explicit witnesses are enough to disprove uniqueness. Here 8 copies of each bounded modular observation still admit both public test labels, regardless of how short a vector a reducer returns. This checks the observations, not a secret-recovery algorithm.

```python
from flint import fmpz
q = fmpz(29)
observations = [(2, 2, 4), (3, 3, 6)] * 8  # multiplier, inclusive bounds
for label in (1, 2):
    ok = all(lo <= (fmpz(a)*label) % q <= hi for a,lo,hi in observations)
    assert ok
    print(label, ok)
```

Expected: `1 True` and `2 True`; ordinary Python integers give the same witness. In the idealized model of independent balanced b-bit labels on a uniform q-element space, q·2^(−mb) is a candidate-count scale after m labels, **not** a sufficient number of signatures. Repeated labels above show why the independence premise matters.

**Recover a planted hidden number and recheck every interval.** Nonces below K=2^(log₂q−b) give kᵢ=tᵢx+uᵢ mod q with public tᵢ,uᵢ; the row lattice below contains (qk₁,…,qk_m, Kx, qK). Everything is generated inside for a 128-bit toy order.

```python
from random import Random
from flint import fmpz_mat
from sympy import nextprime

rng = Random(11)
q = nextprime(rng.getrandbits(128) | 1 << 127)
b, m = 8, 24                                   # known-zero top nonce bits, samples
K = 2**(q.bit_length() - b)
x = rng.randrange(1, q)                        # planted; used below only to build u and to compare
t = [rng.randrange(1, q) for _ in range(m)]
u = [(rng.randrange(K) - ti * x) % q for ti in t]
rows = [[q * q * (i == j) for j in range(m)] + [0, 0] for i in range(m)]
rows += [[q * ti for ti in t] + [K, 0], [q * ui for ui in u] + [0, q * K]]
R = fmpz_mat(rows).lll().tolist()
cand = {int(s * r[m]) // K % q for r in R for s in (1, -1) if int(s * r[m + 1]) == q * K}
ok = [c for c in cand if all((ti * c + ui) % q < K for ti, ui in zip(t, u))]
assert ok == [x]
print(len(R), ok == [x])
```

Expected: `26 True`. The interval test, not shortness, accepts the candidate. With the same seed the assertion fails without `.lll()`, at m=12 (mb<log₂q, the counting scale above) **and** at m=17 (mb>log₂q): the counting bound is necessary, and LLL is not a closest-vector oracle.

**Which sample count can you cite?** For uniformly random multipliers, the proved Boneh–Venkatesan algorithm needs about √log q+log log q leading bits and 2√log q samples with Babai's algorithm, as restated by [Nguyen–Shparlinski (2002), §§1–2](https://doi.org/10.1007/s00145-002-0021-3). They extend the proof to DSA under hypotheses on the hash and on the size of q relative to p, and separately *report* an experiment: 160-bit q, 3 known low bits, about 100 signatures. The proved bit count far exceeds the measured one; quote neither as the other. [Minerva (2020), abstract and evaluation](https://eprint.iacr.org/2020/728) reports 500 simulated, 1200 library and 2100 smartcard signatures for timing leakage of scalar **bit length** on a 256-bit curve. Those are not results for a fixed number of correct prefix bits per signature. For experiments holding the number of known bits fixed, [Albrecht–Heninger (2021), Figs. 4–5 and Table 4](https://eprint.iacr.org/2020/1540.pdf) distinguish curve size, samples, success fraction and CPU time; e.g., the 256-bit panels plot 3 and 4 known bits separately, and Table 4 lists for 256 bits 65 samples at 4 known bits (sieving with predicate, 76 CPU-seconds, 66% success) and 87 samples at 3 bits (5400 s, 63%). Do not copy a sample count from an analytical cost table into an experimental-success column.

- When the desired vector is no longer uniquely short, plain SVP has lost its identifying property. It does **not** follow that lattice methods have reached an impossibility boundary: [BDD with predicate](https://eprint.iacr.org/2020/1540) uses independent nonlinear information to recognize a candidate in a list. Charge list generation and predicate tests, not just reduction. [One-bit sieving experiments (2023)](https://eprint.iacr.org/2023/1137) explicitly report a regime with many short vectors related to q; a model of *unrelated random* short vectors misses this obstruction.
- Nor is one known bit an absolute threshold. [LadderLeak (2020)](https://eprint.iacr.org/2020/615) used the Bleichenbacher Fourier approach for a channel revealing the nonce MSB with probability less than one, with demonstrations on sect163r1 and NIST P-192. This is statistical information aggregated across samples, not a shorter Euclidean error vector for every observation. Neither the curve sizes nor the leakage distribution transfer automatically.

## Other models that look like noisy linear equations

| Evidence | Decision that changes the analysis |
|---|---|
| Truncated LCG outputs | Specify the recurrence, known parameters and whether the known window is high, low or internal. Fixed linear congruences plus truncation boxes are not the same problem as jointly unknown multipliers and states. [Frieze et al. (1988)](https://weizmann.elsevierpure.com/en/publications/reconstructing-truncated-integer-variables-satisfying-linear-cong) give **most-instance** reconstruction results and distinguish end bits from an arbitrary consecutive window. Check a claimed state against the recurrence and every observed window. |
| Noisy common multiples | Specify whether there is an exact multiple N and a lower bound for its divisor. In the partial approximate-GCD model, [Cohn–Heninger (2011)](https://arxiv.org/abs/1108.2714) distinguish a one-variable bound from a multivariate improvement conditional on independent relations: for a divisor of size N^β the tolerated error grows from N^(β²) to N^(β^((m+1)/m)) with m noisy samples (abstract). Without an exact multiple, do not quote that partial-ACD bound. Check each remainder against its original interval and the divisor against its size constraint. |
| NTRU-style short pairs | For the convention h = g/f mod q in a quotient ring R, a candidate pair (a,b) must satisfy b = ha in R/qR and the stated coefficient/norm restrictions. Multiplication by a common ring unit preserves the modular relation; in a negacyclic coefficient norm, multiplication by x is a signed rotation and preserves length. A short relation is not proof of the originally sampled pair. [Overstretched NTRU analysis (2018)](https://eprint.iacr.org/2018/630) concerns special large-modulus parameters, not all NTRU instances; [Ducas–van Woerden (2021)](https://eprint.iacr.org/2021/999) place the onset for ternary secrets at q≈0.004·n^2.484, a heuristic estimate backed by experiments. |

## Hidden subset sum problem (HSSP)

**Problem.** Given m public values s_j = Σᵢ xⱼᵢ αᵢ mod M (j = 1,…,m), where the n weights α₁,…,αₙ ∈ Z/MZ and the m×n binary matrix X = (xⱼᵢ) ∈ {0,1}^{m×n} are both unknown, recover X (and then α). The classical subset sum fixes the weights and hides only X; here both are hidden.

**Nguyen–Stern orthogonal-lattice attack** ([Nguyen–Stern, Crypto 1999, §4](https://doi.org/10.1007/3-540-48405-1_3)). Two steps:

1. Build the modular lattice L⊥ = {v ∈ Zᵐ : ⟨v, s⟩ ≡ 0 mod M}. Represent it as the rows of the (m+1)×(m+1) matrix [Iₘ | s; 0 | M] and reduce with LLL. Short rows whose last coordinate is 0 mod M lie in ker(X^T) over Z when M is large enough that no short vector accidentally satisfies ⟨v, s⟩ ≡ 0 mod M via wraparound.
2. Compute the integer kernel of the orthogonal vectors found in step 1. This kernel is the column space of X, an n-dimensional sublattice of Zᵐ with entries in {0,1}. Reduce it with BKZ to recover the binary column vectors. The required block size grows with n; for large n this step takes time exponential in n.

**Parameter regime.** Step 1 is proved when M is prime of at least 2mn·log m bits and the lattice of X has rank n (Nguyen–Stern, Theorem 1, restated as Theorem 1 in [Coron–Gini 2021](https://journals.flvc.org/mathcryptology/article/view/130558), §3.1; probability ≥ 1/2 over α). For m = 2n that is 4n²·log n bits; heuristically log M = O(n²) suffices, concretely about 0.07·n² + n·log n bits. Nguyen–Stern take m = 2n samples (the theorem needs only m > n). When it succeeds, the weights α are recovered by solving s = Xα mod M.

**Polynomial-time improvements.** Both Coron–Gini variants keep step 1, replace step 2, and need far more samples, m ≃ n² instead of 2n. [Coron–Gini, Crypto 2020](https://doi.org/10.1007/978-3-030-56880-1_1): a multivariate technique, heuristic polynomial time, n = 250 in a few hours on one PC (abstract). [Coron–Gini, Mathematical Cryptology 1(2), 2021, pp. 70–84](https://journals.flvc.org/mathcryptology/article/view/130558): a proven polynomial-time algorithm based on statistical learning; its FastICA step took 76 s at n = 250 where the multivariate step took 45 minutes (§6.2).

**Cost.** Step 1 is polynomial in m and log M (LLL on the (m+1)-row basis). The original step 2 needs a BKZ approximation factor 2^(ιn) ≤ √n/2, which heuristically costs time 2^(Ω(n/log n)) with block size ω(n/log n); the 2021 authors did not solve instances with n > 170 this way (§6.2).

Self-checking example (Sage 10.10, seed 2; ran in the lab 2026-12-09 in a few seconds):

```sage
from sage.all import *
set_random_seed(2)
nn, m, M = 3, 15, next_prime(2**80)
alpha = [ZZ.random_element(1, M) for _ in range(nn)]
X = matrix(ZZ, m, nn, [randint(0,1) for _ in range(m*nn)])
s = vector(ZZ, [(X[j]*vector(alpha)) % M for j in range(m)])
L = block_matrix([[identity_matrix(m), matrix(ZZ,m,1,list(s))],
                   [zero_matrix(1,m), matrix(ZZ,1,1,[M])]])
orth = [vector(ZZ,r[:m]) for r in L.LLL()
        if r[-1]%M==0 and vector(ZZ,r[:m])!=0 and X.T*vector(ZZ,r[:m])==0]
V = matrix(ZZ, orth)
K = V.right_kernel().basis_matrix().BKZ(block_size=nn+2)
cols = set(tuple(X.column(i)) for i in range(nn))
rec = set()
for row in K:
    fnz = next((x for x in row if x!=0),1)
    t = tuple(row if fnz>0 else -row)
    if t in cols: rec.add(t)
assert rec == cols
```

Expected: assertion passes; all 3 binary columns recovered. `nn` is used in place of `n` to avoid Sage's symbolic variable. The example uses a toy 80-bit prime; in a real attack M has about n² ≈ 10⁴ bits and m ≈ 2n.

## Low-density subset sum: do not certify a decoder with a density

For positive weights use density n/log₂(max aᵢ), not the target's bit length. [Coster, Joux, LaMacchia, Odlyzko, Schnorr and Stern (1992)](https://experts.umn.edu/en/publications/improved-low-density-subset-sum-algorithms) improve the earlier 0.6463… threshold to 0.9408… for **almost all** instances in their random model **given a shortest-vector oracle**. Neither “every instance below 0.9408” nor “polynomial-time LLL finds it” follows. Check the binary entries and their exact dot product; finding one subset does not certify uniqueness.

Counterexample to reading low density as uniqueness: weights (1,2,3,1024), target 3 have density 4/10=0.4. Both {3} and {1,2} work. Making the unused largest weight still larger lowers density without removing the collision.
