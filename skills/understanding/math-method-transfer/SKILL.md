---
name: math-method-transfer
description: "Extract a reusable technique from a proof and test whether it carries over to another field or problem, using documented cross-field transfers as templates; also map a field's methods by the decisions they support."
license: MIT
metadata:
  author: AeonDave
---

# Transfer a mathematical method

Isolate the inference doing the work and the structure it consumes. Carry the conclusion across with its quantifiers, loss of constants and parameter range. An analogue of the theorem's statement need not supply an analogue of its proof.

## Triage by situation

| Situation | Move | Watch for |
|---|---|---|
| A proof works in a model setting (F_p^n, function fields, finite groups) and you want ℤ, number fields or ℝ | Check which input is specific to the model: dimension counting, a subspace structure, a finite field of size q | The polynomial method gives c^n with c < 3 for caps in F_3^n but no comparable integer bound; Fourier density increment transfers, slice rank does not |
| A method from another field looks like it fits | Fill the three slots; locate each input in the target; run the toy protocol below | A resemblance in statements is not an input match |
| An existence proof should become an algorithm or a bound | Look for a constructive or effective counterpart (entropy compression for the local lemma, a priori estimates for fixed points, finitary versions of ergodic theorems) | Ergodic and compactness proofs give no explicit bounds unless finitized |
| A field's methods must be surveyed | Organize by the decision the investigator faces (which input is available), each with a case that favours it and one that defeats it | Trace each "this method recurs" claim to two distinct published arguments |
| A transferred argument appears to prove something new | Apply it to a sibling where the conclusion is false or open; check novelty | `math-research-conduct` (proof failure modes, source check) |

## Documented transfers to use as templates

| Method | From → to | Engine | Primary reference |
|---|---|---|---|
| Polynomial method | Coding theory and extractors → combinatorics | Interpolate a low-degree polynomial vanishing on the set; too many zeros force it to vanish | [Dvir 2008](https://arxiv.org/abs/0803.2336); [Ellenberg–Gijswijt 2016](https://arxiv.org/abs/1605.09223) |
| Entropy compression | Algorithms, Kolmogorov complexity → coloring problems | A long run of a resampling algorithm would compress its random bits | [Moser–Tardos 2009](https://arxiv.org/abs/0903.0544); [Grytczuk–Kozik–Micek 2011](https://arxiv.org/abs/1103.3809) |
| Probabilistic method | Probability → combinatorics | A random object has the property with positive probability | [Erdős 1947](https://zbmath.org/?q=an:0032.19203) |
| Ergodic theory | Dynamics → additive combinatorics | Correspondence principle: density statement ⇔ multiple recurrence | [Furstenberg 1977](https://zbmath.org/?q=an:0347.28016) |
| o-minimality, stability | Model theory → arithmetic geometry | Counting rational points on definable sets; geometric stability | [Pila–Wilkie 2006](https://zbmath.org/?q=an:1217.11066); [Hrushovski 1996](https://zbmath.org/?q=an:0864.03026) |
| A¹-homotopy | Algebraic topology → algebraic geometry | Homotopy theory of schemes with the affine line as interval | [Morel–Voevodsky 1999](https://zbmath.org/?q=an:0983.14007); [Voevodsky 2003](https://zbmath.org/?q=an:1057.14028) |
| Fourier analysis | Harmonic analysis → additive combinatorics | Density increment on a large Fourier coefficient; higher-order uniformity norms | [Roth 1953](https://zbmath.org/?q=an:0050.04002); [Gowers 2001](https://zbmath.org/?q=an:1028.11005) |

Each row's inputs, what changed in the transfer, where it stops, and the current records are in the reference.

## Toy-case protocol for a candidate transfer

1. **Slots.** Write input, engine, output of the source method in one line each, with the source theorem number.
2. **Input audit.** For each input name its counterpart in the target or mark it missing. A missing input needs a replacement lemma: name it; the transfer is a conjecture until it is proved.
3. **Known optimum**. For an exact small value v test L ≤ v ≤ U. Only L > v or U < v is a contradiction. A bound on the other side can still be useless. Measure the slack against the incumbent.
4. **Near miss**. Remove one input and pick an instance where the conclusion actually fails. A contraction on an incomplete space may still have a fixed point. For x ↦ x/2, [0,1) keeps 0 while (0,1] loses it. If the argument works on the former, isolate the weaker sufficient condition. If it claims existence on the latter, locate the invalid step.
5. **Incumbent.** Run the target field's standard method on the same toy and compare outputs and costs.
6. **Prior art**. Search the source method under the target field's vocabulary. In papers on the nearest variant find the first change of hypotheses. The arXiv API searches metadata, so inspect the paper body for an unnamed special case.

## Trust flags

- A numerical match between the two settings suggests a test, not a transfer. Record the checked consequence and the hypotheses it used.
- A transfer that gives a qualitative result (compactness, ergodic, ultraproduct) is not evidence for any bound; say "ineffective" when that is the case.
- Records quoted in the reference are dated; re-check before calling a bound current.

## Resources

- Load [transfer-cases.md](references/transfer-cases.md) when a template from the table is close to the problem, when a model-setting result must move to the integers, or when testing a transfer needs a worked example (it contains the cap-set toy check).
- `math-theorem-dissection` locates the key inference that a transfer must replace; the domain skills (`math-additive-combinatorics`, `math-extremal-and-probabilistic-combinatorics`, `math-logic`, `math-algebraic-geometry`, `math-dynamical-systems`) own each method's full machinery.
