# Transfer an exact counting bound through a reduction

## First choose the scale

In the [October 2026 manuscript, first theorem](https://github.com/openai/math/blob/0a7d702ba75d/preprints/The-Exponential-Time-Hypothesis-is-False-October-25-2026/build/main_full_version.tex#L73-L94) fixed k≥2 gives deterministic exact counting of width-at-most-k CNF on n≥20 declared variables with m clauses. Apart from a polynomial in n+m, the cost is `2^O_k(n log log n / √log n)`, improved to `2^O_{k,D}(n/√log n)` when m≤Dn for fixed D.

The [released Lean entry](https://github.com/openai/math/blob/0a7d702ba75d/lean/OAI/Algorithms/SubexponentialSAT/Main.lean) points to the [exact counting and decision target](https://github.com/openai/math/blob/0a7d702ba75d/lean/ComparatorChallenges/SubexponentialSAT.lean#L191-L217). Its [runtime scale](https://github.com/openai/math/blob/0a7d702ba75d/lean/ComparatorChallenges/SubexponentialSAT.lean#L130-L140) has **two** powers of log log. The running time is bounded by

`C (L+1)^d 2^(A n (log log(n+16))² / √log(n+16))`,

with visited tape space polynomial in L at every prefix. The machine and constants may depend on fixed width. Do not attribute the sharper sparse estimate to this target. See `math-combinatorics` for the fixed-substitution identity behind one counting step.

Under either input, fixed-width CNF with polynomial-length encodings takes subexponential time in n. This contradicts ETH and SETH in their usual fixed-width, deterministic decision forms. A reduction from k-SAT to another problem still proves an implication. Its ETH or SETH antecedent no longer supports an exclusion if accepting this input. The direction SAT→OV does not give a new OV algorithm. A lower bound based directly on OV needs its own assessment. Neither width growing with n nor polynomial-time SAT follows.

## Price the encoding, including unused variables

The [canonical input](https://github.com/openai/math/blob/0a7d702ba75d/lean/ComparatorChallenges/SubexponentialSAT.lean#L19-L79) uses sets of clauses and literals. Sort distinct codes within each clause, then sort the resulting distinct lists. Variables are in [0,n). A literal has code u=2i+1 for positive and 2i for negative. The encoding of an integer is unary with a terminator. Framing a bit string of length b costs 2b+1 bits. Including list tags and terminators gives exactly

`L=n+2+Σ_clauses (4 + Σ_literals (8+4u))`.

In particular L is polynomial in n for fixed width after deduplication. If an external format uses enormous sparse binary names, compress the **distinct occurring** names before this conversion. To count assignments on n declared Boolean variables with only r retained, multiply by `2^(n−r)` for variables omitted without any constraints. Writing that answer explicitly may itself be exponential in the bit length of a succinct n. Keep a tautological clause distinct from the empty clause, which forces zero solutions.

## Which reductions preserve subexponential time?

For an original size N and a polynomial-length encoding, fixed-width reductions with n=O(N) retain the declared scale. More generally the displayed bound suffices if `n(log log n)²/√log n=o(N)`. For n≈N(log N)^a this holds for a<1/2. At a=1/2 this estimate stops giving the desired deduction. For multiple calls also charge the log of their number and any decoding work.

**Count independent sets of each size on an N-vertex graph.** Use one Boolean x_v per vertex and `¬x_u∨¬x_v` per edge. A sequential table indexed by vertex and current size can create Θ(N²) variables, even though its size is polynomial. Instead pad to M<2N leaves with fixed zeros, M a power of two. At level j≥1 add pairs of j-bit counts with j full adders. The total is `Σ_j Mj/2^j < 2M` adders. Encode the sum and carry of each from the three incoming bits by their full truth tables. Each output costs eight width-four clauses and one variable. Use the carry as the next input, starting with zero. Pin the root bits to the requested size.

There is exactly one auxiliary assignment per independent set of that size. N+1 calls give the entire independence polynomial. A dense graph has up to Θ(N²) edge clauses, so this construction retains the general fixed-width bound, with the sparse improvement only when the density condition also holds.

```python
from itertools import product

# Clause (a,b,c) != pat OR out == op(pat). Integers ±1,... encode literals.
def gate(op):
    for pat in product((0,1), repeat=3):
        yield tuple((-i if bit else i) for i,bit in enumerate(pat,1)) + (
            4 if op(sum(pat)) else -4,)

def sat(cnf,x):
    return all(any(x[abs(i)-1]==(i>0) for i in row) for row in cnf)

for op in (lambda s:s%2, lambda s:s//2):
    rows = list(gate(op))
    for bits in product((0,1),repeat=3):
        assert [v for v in (0,1) if sat(rows,bits+(v,))]==[op(sum(bits))]
# One implication for an AND gate preserves existence but doubles some counts.
partial = [(-3,1),(-3,2)]
assert sum(sat(partial,(1,1,v)) for v in (0,1))==2
```

**Reverse the test for circuit consequences.** A fast algorithm on bounded-width CNF only reaches a circuit class when the reduction fits its exponent budget. Replacing a size-S bounded-fan-in circuit by a functional gate encoding uses O(S) extra variables. At S=N² the direct substitution into this bound no longer even beats enumerating the original N inputs.
