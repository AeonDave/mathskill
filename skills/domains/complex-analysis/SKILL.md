---
name: complex-analysis
description: "Choose a branch, contour, expansion or invariant for a complex function, and certify residues, zero counts or conformal-map claims on the stated region."
license: MIT
metadata:
  author: AeonDave
  topic-source: "https://skilldb.dev/skills/mathematics-skills/complex-analysis"
---

# Complex Analysis

## Trace the domain before choosing the contour

- Mark poles, cut endpoints, holes, and zeros on or inside the proposed path. A logarithm branch requires a consistent argument on the domain. Powers defined from different branches need not continue to the same value. Use the annulus of a Laurent expansion to distinguish coefficients from different expansions of the same function.
- To infer holomorphy from the Cauchy–Riemann equations, verify sufficient regularity, for example continuous first partial derivatives satisfying the equations throughout an open neighborhood. Agreement at an isolated point does not give analyticity. For harmonic real part u, a local conjugate may fail to extend globally on a punctured domain.
- Classify an isolated singularity by the principal part. A bounded punctured neighborhood makes it removable. Finitely many negative coefficients give a pole. An infinite principal part gives an essential singularity. For a simple zero of h with g holomorphic there, the residue of g/h is g(a)/h'(a). A higher-order pole needs the coefficient of degree −1, or the corresponding derivative.
- Weight residues by winding number. A holomorphic integrand has zero integral on a null-homologous closed contour in its domain. Simple connectivity is a sufficient global condition. For real integrals justify both the limit on the closing arc and any indentations at real poles. An indentation or symmetric cut can change the quantity to a principal value.
- For counting zeros and poles apply the argument principle only when neither lies on the contour. For perturbation, Rouché compares terms on the entire boundary using a strict inequality. A point sample cannot certify this inequality between samples.
- For a conformal coordinate change verify a nonzero complex derivative for local invertibility. To claim a one-to-one global map, establish injectivity and the image of the boundary. Möbius transformations preserve generalized circles on the Riemann sphere. In harmonic-potential or signal calculations, track the coordinate and orientation conventions when returning to the original domain.
- For a holomorphic f on and inside a simple positively oriented contour and a in its interior, recover derivatives at a by integrating f(z)/(z−a)^(k+1) and multiplying by k!/(2πi). The disk-mapping theorem applies to a nonempty simply connected proper open subset of the complex plane. It gives existence of a conformal bijection. A proposed map still needs verification. For a DFT of N samples, regard the samples as polynomial coefficients and evaluate on Nth roots of unity. Reversing the exponent sign swaps the frequency convention.

Load [worked checks](references/worked-checks.md) when testing a contour calculation, singularity or zero count.
