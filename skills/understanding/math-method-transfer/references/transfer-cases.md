# Documented method transfers

For each case: what the method needs as input, what changed when it crossed fields, where it stops, and the primary sources (checked 2026-12-09 on arXiv or zbMATH Open). Records carry the year: re-check them before calling one current.

## Polynomial method: coding theory and extractors → combinatorics

- **Input.** A set S in Fⁿ (F a field of size q) with many algebraic incidences: a line in every direction, no three-term progression. **Engine.** Dimension count: when the space of polynomials of degree ≤ d has more monomials than the constraints, a nonzero polynomial vanishes on S. Vanishing lemma: a polynomial of degree < q vanishing at q points of a line vanishes on the line. These are the distance and interpolation facts of Reed–Solomon and Reed–Muller codes.
- **Origin.** Dvir, Kopparty, Saraf and Sudan trace it in computer science to list decoding (Sudan 1997) and extractors (Guruswami–Umans–Vadhan 2007), and they credit Wolff (1999) with the question while describing the mergers of Lu–Reingold–Vadhan–Wigderson (2003), whose analysis Dvir–Shpilka (2007) had improved through the finite-field Kakeya problem ([arXiv:0901.2529](https://arxiv.org/abs/0901.2529), introduction, §1.1–1.2).
- **Transfer 1, Kakeya.** Every Kakeya set in F_qⁿ has size ≥ C_n qⁿ ([Dvir 2008, arXiv:0803.2336](https://arxiv.org/abs/0803.2336)). Adding vanishing with multiplicity raised it to qⁿ/2ⁿ, within 2 + o(1) of the upper bound for every n as q → ∞ ([DKSS 2009](https://arxiv.org/abs/0901.2529)); the improvement went back to extractors (mergers). Transfers often run in both directions.
- **Transfer 2, caps.** Croot–Lev–Pach bounded progression-free sets in ℤ₄ⁿ by 4^{cn}, c ≈ 0.926 ([arXiv:1605.01506](https://arxiv.org/abs/1605.01506)); Ellenberg–Gijswijt adapted it to F_qⁿ: for α + β + γ = 0, γ ≠ 0, a set with no solution of αa₁ + βa₂ + γa₃ = 0 except a₁ = a₂ = a₃ has |A| ≤ 3m_{(q−1)n/3}, m_d the number of monomials with exponents ≤ q − 1 and degree ≤ d (Theorem 4); for caps in F₃ⁿ this is o(2.756ⁿ) (Corollary 5) ([arXiv:1605.09223](https://arxiv.org/abs/1605.09223)). What changed: a single polynomial vanishing on S became a rank bound for a polynomial in three groups of variables (now phrased as slice rank).
- **Transfer 3, ℝ.** Restriction to a line still works over ℝ. More than d distinct zeros kill a polynomial of degree ≤ d on that line ([Guth–Katz, Lemma 4.15](https://arxiv.org/pdf/1011.4105#page=28)). What fails for a real Kakeya set is the finite count that funds interpolation on the **whole set** in [Dvir, Thm. 3](https://arxiv.org/pdf/0803.2336). Bounding volume by discretization gives tubes and near-incidences, while the zero test requires exact incidences.
- **Stops.** In {0,…,8}, ternary 00, 12, 21 form a line over F₃ yet 0,5,7 are not in progression. Conversely 0,2,4 form a progression while 00,02,11 are not collinear. Check which implication the bound needs before choosing digit coordinates.

Toy check of transfer 2 against the known maxima (step 3 of the protocol):

```python
# Ellenberg-Gijswijt (arXiv:1605.09223, Thm 4, q = 3): a cap A in F_3^n has |A| <= 3*m_n,
# m_n = #monomials with exponents in {0,1,2} and total degree <= 2n/3.
def m(n):
    c = [1]
    for _ in range(n):                       # coefficients of (1 + x + x^2)^n
        c = [sum(c[k - e] for e in range(3) if 0 <= k - e < len(c)) for k in range(len(c) + 2)]
    return sum(c[: 2 * n // 3 + 1])
caps = {1: 2, 2: 4, 3: 9, 4: 20, 5: 45, 6: 112}   # OEIS A090245, exact maxima
for n, a in caps.items():
    assert a <= 3 * m(n)
assert [3 * m(n) for n in (4, 6)] == [45, 504]   # n=4: 45 vs 81 trivial; n=6: 504 vs true 112
# Give each monomial of degree j weight x^j >= x^(2n/3).
# Then m(n) <= ((1+x+x^2)/x^(2/3))^n for EVERY n. Cube to compare exactly.
from fractions import Fraction as Q
x = Q(3,5)
assert (1+x+x*x)**3 / x**2 < Q(2756,1000)**3  # hence 3*m(n) = o(2.756^n)
```

The bound beats the trivial 3ⁿ already at n = 4 but is 4.5 times the truth at n = 6: right exponential order of magnitude question, not a tool for exact small cases (those come from exhaustive search; [OEIS A090245](https://oeis.org/A090245)).

## Entropy compression: algorithms → combinatorics

- **Input.** Use a fixed budget of t independent uniform q-ary choices. Inject the tapes still running after t choices into at most Bₜ (log, state) pairs by reversing the repairs. Then P(T>t) ≤ Bₜ/qᵗ. A bound below one for one t gives existence, convergence to zero gives almost sure termination, summability gives finite expected cost in choices. A single compressible tape can run arbitrarily long. [Esperet–Parreau, Lemmas 1–2 and §4.2](https://arxiv.org/pdf/1206.1535)
- **Origin.** Moser's constructive proof of the local lemma for k-CNF ([arXiv:0810.4812](https://arxiv.org/abs/0810.4812)) and Moser–Tardos for the general local lemma ([arXiv:0903.0544](https://arxiv.org/abs/0903.0544)).
- **Transfer.** Direct counting of algorithm logs, without the local lemma, for nonrepetitive sequences from lists ([Grytczuk–Kozik–Micek, arXiv:1103.3809](https://arxiv.org/abs/1103.3809)) and acyclic edge coloring ([Esperet–Parreau, arXiv:1206.1535](https://arxiv.org/abs/1206.1535)). What changed: the local lemma's dependency condition is replaced by a count of possible logs (often a Catalan-type count), so the bound comes from the problem-specific repair step; compare its constant with the local-lemma bound for the same problem before choosing.
- **Stops.** Include any initialization randomness and the position of the next repair in the reconstruction argument. A count of repair types without a decoder need not bound the number of tapes.

## Probabilistic method: probability → combinatorics

- **Input.** A probability space on the objects and bad events whose probabilities can be bounded. **Engine.** Union bound, first or second moment, alteration, local lemma.
- **Origin.** Erdős's lower bound for diagonal Ramsey numbers by a random colouring ([Bull. AMS 53 (1947) 292–294](https://zbmath.org/?q=an:0032.19203)). Standard text: Alon–Spencer, *The Probabilistic Method* (4th ed. 2016, [Zbl 1333.05001](https://zbmath.org/?q=an:1333.05001)).
- **Frontier (re-check).** Upper bound R(k) ≤ (4 − ε)^k, the first exponential improvement over Erdős–Szekeres ([Campos–Griffiths–Morris–Sahasrabudhe 2023, arXiv:2303.09521](https://arxiv.org/abs/2303.09521)).
- **Stops.** Gives existence, not explicit constructions; explicit Ramsey graphs are a separate problem with much weaker bounds.

## Ergodic theory → additive combinatorics

- **Input.** A set of positive upper Banach density in ℤ. **Engine.** Furstenberg's correspondence turns it into a set of positive measure in a measure-preserving system; Szemerédi's theorem becomes multiple recurrence, proved by structure theory of the system ([Furstenberg 1977, J. Anal. Math. 31, 204–256](https://zbmath.org/?q=an:0347.28016)).
- **What changed.** A finite combinatorial statement became an infinitary one where compactness and decomposition into compact and weak-mixing parts are available. The structure/randomness dichotomy later returned to finite settings (Green–Tao, [arXiv:math/0404188](https://arxiv.org/abs/math/0404188), primes in progressions).
- **Stops.** No quantitative bounds as stated; a finitary version is needed for any explicit N(k, δ).

## Model theory → number theory and arithmetic geometry

- **Inputs (o-minimal route).** Definability of a uniformizing map restricted to a fundamental domain in an o-minimal structure; the counting theorem: a definable set has at most c(X, ε)T^ε rational points of height ≤ T outside its algebraic part ([Pila–Wilkie, Duke 133 (2006) 591–616](https://zbmath.org/?q=an:1217.11066)); a functional transcendence statement (Ax–Lindemann type); and a lower bound for Galois orbits of special points, which is arithmetic and usually the hardest input.
- **Results.** André–Oort for ℂⁿ ([Pila, Ann. Math. 173 (2011) 1779–1840](https://zbmath.org/?q=an:1243.14022)); André–Oort in full generality, where the missing Galois-orbit bound came from canonical heights ([Pila–Shankar–Tsimerman–Esnault–Groechenig, arXiv:2109.08788](https://arxiv.org/abs/2109.08788), posted 2021, five authors since v4).
- **Stability route.** Mordell–Lang for function fields in all characteristics ([Hrushovski, JAMS 9 (1996) 667–690](https://zbmath.org/?q=an:0864.03026)).
- **What changed.** Point counting replaced height machinery; the arithmetic content concentrated into one Galois-orbit inequality. When transferring, list which of the four inputs is missing in the new setting.

## Homotopy theory → algebraic geometry

- **Input.** Smooth schemes over a field, the Nisnevich topology, and the affine line as the interval. **Engine.** A model category of (simplicial) sheaves localized at 𝔸¹ ([Morel–Voevodsky, Publ. IHÉS 90 (1999) 45–143](https://zbmath.org/?q=an:0983.14007)); motivic Steenrod operations.
- **Results.** Milnor's conjecture on Galois cohomology mod 2 ([Voevodsky, Publ. IHÉS 98 (2003) 59–104](https://zbmath.org/?q=an:1057.14028)); the Bloch–Kato conjecture for odd primes ([Voevodsky, Ann. Math. 174 (2011) 401–438](https://zbmath.org/?q=an:1236.14026)).
- **What changed.** Two kinds of circle (simplicial and 𝔾_m) give bigraded spheres; topological arguments survive only when a motivic analogue of each tool (Steenrod algebra, Thom spaces) exists. Check the characteristic and perfect-field hypotheses statement by statement.

## Fourier analysis → additive combinatorics

- **Input.** For f the indicator of a set of density α in a finite abelian group of **odd** order N, use normalized Fourier coefficients. If there are no proper 3-APs, α/N = Σ f̂(γ)² f̂(−2γ). Remove the zero frequency and use Parseval. For 1/N < α² < 1 some nontrivial coefficient has magnitude ≥ (α²−1/N)/(1−α). Doubling is invertible here. In F₂ⁿ even the whole group has no three distinct points in progression and every nontrivial Fourier coefficient vanishes. [Sanders, §§1,3](https://arxiv.org/pdf/0807.5101)
- **What changed for longer progressions.** Linear Fourier coefficients do not control four-term progressions; Gowers introduced the uniformity norms U^k and proved quantitative Szemerédi ([GAFA 11 (2001) 465–588](https://zbmath.org/?q=an:1028.11005)).
- **Model setting to integers, successful.** Kelley–Meka developed analytic techniques in F_qⁿ first and then integer analogues, proving that sets of density 2^{−O((log N)^β)} contain a 3-AP ([arXiv:2302.05537](https://arxiv.org/abs/2302.05537), 2023); Bloom–Sisask took β = 1/9: |A| ≤ exp(−c(log N)^{1/9})N ([arXiv:2309.02353](https://arxiv.org/abs/2309.02353), 2023). Lower bound: Behrend's 1946 construction, first improved beyond lower-order factors by [Elsholtz–Hunter–Proske–Sauermann, arXiv:2406.12290](https://arxiv.org/abs/2406.12290) (2024). Records as of these papers; re-check.
- **Contrast.** The same F₃ⁿ problem is solved far better by the polynomial method, whose input (a finite field of fixed size with n → ∞) has no integer counterpart. Ask which input a model-setting proof uses before predicting that it transfers.
