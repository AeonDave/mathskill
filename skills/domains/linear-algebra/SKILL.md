---
name: linear-algebra
description: "Derive or verify linear-algebra claims with the appropriate field, matrix factorization and numerical or exact certificate."
license: MIT
metadata:
  author: AeonDave
  topic-source: "https://skilldb.dev/skills/mathematics-skills/linear-algebra"
---

# Linear Algebra

## Select the algebra and the certificate

- Fix the scalar field and inner product. A rational matrix has the same rank over the rationals and reals. For an integer matrix, reduction modulo a prime may lower its rank. Distinguish coordinates from the linear map and record both bases in a matrix representation. To prove inclusion of images or kernels, exhibit preimages or generators. Verify a basis spans and is independent. Check rank–nullity against the input dimension.
- Use elimination with field-appropriate pivots for exact rank and determinant. For Ax=b distinguish inconsistency, uniqueness and affine families via the augmented rank and kernel. For a change of basis or diagonalization, check the intertwining identity AP=PΛ and invertibility of P. A repeated eigenvalue can have too few eigenvectors. Use invariant subspaces, Jordan chains where defined, or a Schur form for numerical work.
- Pick a factorization for the question. Pivoted LU solves repeated square systems; Cholesky needs a Hermitian positive-definite matrix. QR avoids squaring the condition number in least squares; SVD exposes numerical rank, null directions and best low-rank approximations in the usual spectral or Frobenius norm. State the singular-value cutoff and compare the smallest retained value to perturbation scale.
- For a projection onto U along W, solve x=u+w with u in U and w in W, using the specified direct sum. The projection returns u. Require the residual to be orthogonal to U only for an orthogonal projection. A numerical residual may be small for a poor solution of an ill-conditioned system. Check Ax−b and conditioning separately. PCA on centered data follows from its SVD. Changing scaling changes what variation is retained. For homogeneous graphics coordinates compare points only after accounting for scale and distinguish vectors from translated points.
- For complex matrices take the conjugate transpose when forming orthogonal complements. The nullspace of A is the orthogonal complement of the range of A*, and the nullspace of A* complements the range of A. A normal complex matrix is unitarily diagonalizable. The real symmetric case has an orthonormal real eigenbasis. Set the field before using either statement.

Load [worked checks](references/worked-checks.md) when checking rank, a nullspace witness or numerical conditioning.
