# Computer-assisted proofs: anatomy, templates, formal options

Statuses and records below were checked on 2026-12-09 against the linked abstract, journal record or source; re-check before citing.

## Anatomy of an accepted proof

1. **Reduction to finitely many checkable statements.** A pen-and-paper argument reduces the theorem to a finite list of inequalities, each about an explicit function on an explicit compact set, plus a separately proved tail (large parameter, small neighbourhood of a degenerate point, infinite-dimensional remainder). The reduction is where referees spend their time; state it as a lemma with every constant named.
2. **Validation step.** Either direct enclosure (each inequality checked on a subdivision with interval/ball arithmetic) or a posteriori validation: compute an approximate object x̄ non-rigorously, then prove a true object within r of it by a contraction or Newton–Kantorovich argument whose bounds Y, Z(r) are enclosed (radii polynomial; van den Berg–Lessard, [Notices AMS 2015](https://doi.org/10.1090/noti1276)). Only the bounds need rigour; x̄ can come from any solver, including a neural network.
3. **Truncation and tails.** In a sequence space (Fourier, Chebyshev, Taylor coefficients) the finite part is enclosed by computation and the tail by an analytic estimate using decay weights; the weight choice decides whether Z(r) < 1.
4. **Artifacts.** Released source, pinned library versions, input data, the list of boxes or certificates, logs with run times, and a statement of the arithmetic (IEEE 754 binary64 with directed rounding, or Arb at p bits).
5. **Independent checking.** A second implementation (other language, other interval library), a formal proof of the numerical lemmas, or re-running by referees. Prefer certificates that are cheaper to check than to find.

## Templates

| Result | What was computed | Machinery | Source |
|---|---|---|---|
| Lorenz attractor exists and is robust, with a unique SRB measure (Smale's 14th problem) | Rigorous ODE solutions between sections; normal form near the origin | Partitioning plus interval arithmetic with directed rounding, combined with normal form theory | Tucker, [FoCM 2 (2002)](https://doi.org/10.1007/s002080010018) |
| Feigenbaum conjectures | Fixed point of the period-doubling renormalization operator and its spectrum | Rigorous floating-point bounds; cited by Hass–Schlafly (§1) as a precedent for proofs by real-number computation | Lanford, [Bull. AMS 6 (1982)](https://doi.org/10.1090/S0273-0979-1982-15008-X) |
| Kepler conjecture | The computations of the original computer-assisted proof | Re-done as a formal proof in HOL Light and Isabelle (Flyspeck; official account 2015) | Hales et al., [arXiv:1501.02155](https://arxiv.org/abs/1501.02155) |
| Equal-volume double bubble is area-minimizing | Parameter rectangle split into 15,016 rectangles, 51,256 numerical integrals | Strict error bounds in IEEE 754 arithmetic | Hass–Schlafly, [Ann. Math. 151 (2000)](https://arxiv.org/abs/math/0003157), §1 |
| Ternary Goldbach | Odd n verified up to 8.875·10³⁰ numerically; analytic estimates beyond | Explicit circle method with large sieve; separate numerical verification | Helfgott, [arXiv:1312.7748](https://arxiv.org/abs/1312.7748); Helfgott–Platt, [arXiv:1305.3062](https://arxiv.org/abs/1305.3062) |
| E₈ sphere packing | Positivity of the modular-form "magic function" on (0, 1] and [1, ∞) | Truncated q-expansions with explicit tail, checked "using interval arithmetic" | Viazovska, [Ann. Math. 185 (2017)](https://arxiv.org/abs/1603.04246), §6 |
| De Bruijn–Newman constant Λ ≤ 0.22 | Effective estimates of H_t plus numerical zero-free region checks | Explicit analytic bounds combined with numerics; Λ ≥ 0 is Rodgers–Tao | Polymath15, [arXiv:1904.12438](https://arxiv.org/abs/1904.12438), Res. Math. Sci. 2019. As of 2026-12 the last peer-reviewed bound; a preprint of 2026-11 ([Planat–Raymond, arXiv:2611.06245](https://arxiv.org/abs/2611.06245)) claims Λ < 0.156821 by computer-assisted collision exclusion, self-described as not yet refereed: a lead, not a record |
| RH verified to height 3·10¹² | All zeros with 0 < γ ≤ 3·10¹² on the line | Interval arithmetic, Platt's method | Platt–Trudgian, [arXiv:2004.09765](https://arxiv.org/abs/2004.09765) |
| Finite-time blowup, 2D Boussinesq and 3D axisymmetric Euler with smooth data and boundary | Approximate self-similar profile, stability constants of the linearized operator | Weighted L^∞/C^{1/2} energy estimates (Part I) whose constants are verified by rigorous numerics (Part II) | Chen–Hou, Part I [arXiv:2210.07191](https://arxiv.org/abs/2210.07191) (v4); Part II [Multiscale Model. Simul. (2025)](https://doi.org/10.1137/23M1580395) |

Viazovska's proof is often quoted as computation-free; it is not: the final positivity checks are interval computations on truncated q-series, a model for "exact tail bound + finite interval check". For Chen–Hou, Part II's journal record is from January 2025; check the publication status of Part I before writing "published". Fluid computer-assisted proofs survey: Gómez-Serrano, [arXiv:1810.00745](https://arxiv.org/abs/1810.00745) (2018). Hou's related blowup for generalized axisymmetric Navier–Stokes appeared in FoCM (2026, [doi:10.1007/s10208-026-09748-8](https://doi.org/10.1007/s10208-026-09748-8)); read its hypotheses before citing it as Navier–Stokes blowup.

## What referees check

- Every constant that enters a decisive inequality is either exact or an enclosure produced by the code; no constant is copied from a float printout into the paper and back.
- The reduction lemma's hypotheses match what the code checks: same domain (closed vs open boxes, endpoints included), same norm and weights, same truncation order.
- Tails and the neighbourhoods excluded from subdivision are covered by a stated analytic lemma.
- Uniqueness is claimed only in the verified ball or box.
- The code runs from the released archive with the named versions; run time and hardware are stated so the check can be repeated.
- Non-rigorous steps (approximate solution, preconditioner, choice of weights, neural or optimizer output) are labelled as such and do not appear in the logical chain.

## Formal verification of the numerical part

| System | Tool | Call | Status as of 2026-12 |
|---|---|---|---|
| Rocq (Coq) | Interval package, G. Melquiond | `interval with (i_prec 60, i_bisect x, i_taylor x).`; `integral` for goals with `RInt`; `opam install coq-interval`, release 4.11.5 for Coq ≥ 8.13 | Mature; proves real inequalities by interval arithmetic inside the kernel ([CoqInterval](https://coqinterval.gitlabpages.inria.fr/)) |
| Isabelle/HOL | `HOL-Decision_Procs.Approximation` | `by (approximation 30 splitting: x=4 taylor: x=3)`: precision, bisection depth per variable, Taylor degree | In the distribution ([theory source](https://isabelle.in.tum.de/library/HOL/HOL-Decision_Procs/Approximation.html)) |
| HOL Light | Flyspeck | Formal Kepler proof | Completed; official account 2015 |
| Lean 4 / mathlib | No interval-arithmetic tactic for real inequalities in mathlib (lab checkout, Lean 4.37.0-rc2: only `Order/Interval` files mention the phrase) | Community repository [girving/interval](https://github.com/girving/interval), "Conservative floating point interval arithmetic in Lean" | Experimental; check its current coverage before relying on it (`math-lean-formalization`) |

For a large computation, formalize the checker of a certificate (list of boxes and their enclosures, rational SOS certificate, LP dual) rather than the search that produced it.

## Wording a computer-assisted result

Name the reduction lemma, the program and archive, the arithmetic and precision, the library versions, the size of the computation (boxes, integrals, hours) and the independent check performed. "Verified numerically" without these is read as heuristic.
