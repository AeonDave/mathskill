---
name: number-theory
description: "Test and prove integer claims using local obstructions, congruences, divisibility, certificates and input-size bounds. Separate evidence for a finite instance from a uniform theorem."
license: MIT
metadata:
  author: AeonDave
  topic-source: "https://skilldb.dev/skills/mathematics-skills/number-theory"
---

# Number Theory

## Choose the obstruction or witness

- Normalize signs and gcds, remove common factors and choose whether variables range over all integers or positive primes. Unique prime factorization and Euclid's lemma operate in the integers. A proof in another ring needs the corresponding property. Bézout's identity decides ax+by=c exactly by gcd(a,b) dividing c when a,b are not both zero.
- For congruence classes reduce mod small primes and their powers. A contradiction at one modulus rules out that entire case. Local solvability at every modulus searched gives a necessary condition, not an integer solution. Two congruences with moduli m,n are compatible exactly when their residues agree modulo gcd(m,n). The combined class then repeats modulo lcm(m,n).
- Use Fermat or Euler exponent reductions on the units of the modulus. Separate nonunits before cancelling or reducing exponents. Euler's totient is multiplicative on coprime factors. For distinct odd primes apply quadratic reciprocity with its sign determined by the two residue classes modulo 4 and handle the supplementary laws for −1 and 2.
- For approximation by rationals use continued fractions. For a proposed Pell solution substitute back in the integer equation and distinguish a solution from a fundamental generator. Descent arguments require a strict decrease in a well-founded integer measure for every unresolved case.
- A nontrivial divisor and its cofactor certify compositeness by exact multiplication. For a claim of primality use a proved algorithm, a checkable certificate, or a deterministic base set with a stated valid range. Label randomized probable-prime outcomes. To claim a semiprime decomposition, also certify that both factors are prime. Existence of a factorization, verification of supplied factors, and finding them in time polynomial in the bit length are distinct claims. On prime inputs, trial division up to √n takes exponentially many candidate steps in log n. [Shoup, primality testing, Chapter 10](https://www.shoup.net/ntb/ntb-v2_1.pdf#page=322)
- Use densities and asymptotic laws such as the prime number theorem for estimates over growing ranges. They do not by themselves force a representation at each particular integer. For a universal additive claim, record the exact coverage of a search and the missing argument for the tail. For multiplicative or elliptic-curve group claims, identify the group and the order of the chosen element before reducing scalar arithmetic.
- Choose a factor search for the mathematical family at hand: trial division exposes small factors, a difference of squares exposes close odd factors, and a generic factor search may have no useful worst-case guarantee. A nontrivial gcd or factor found on a subfamily counts as a witness for those inputs. To claim a faster uniform algorithm, include unsuccessful branches, arithmetic cost and the worst-case family as a function of input bit length.

Load [worked checks](references/worked-checks.md) when checking modular compatibility, a prime test or a continued-fraction witness.
