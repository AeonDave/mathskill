# Primality, factoring and discrete logarithms

## What each claim needs

| Claim | Certificate | How to check it |
|---|---|---|
| n is composite | A nontrivial factor, or a Miller–Rabin witness base | One multiplication or one modular exponentiation |
| n = p₁^{e₁}⋯ | The factors, plus a primality proof for each one | Multiply, then check each proof |
| p is prime, p < 2^64 | A positive result from the **specific** BPSW variant checked on that range ([PARI §3.8, `ispseudoprime`](https://pari.math.u-bordeaux.fr/pub/pari/manuals/2.17.4/users.pdf)) | Rerun the specified test; do not transfer the bound to an arbitrary Lucas variant |
| p is prime, larger | ECPP (Atkin–Morain) chain; N−1 certificate (PARI's BLS variant needs witnesses for the proved primes of F, F > N^{1/3}, and the final discriminant test); Pratt needs N−1 fully factored | PARI `primecertisvalid`, Primo verifier |
| p is prime by APRCL | A proof, but **no certificate**; independent confirmation means rerunning it or producing ECPP | — |
| log_g h = e | Any e with g^e = h proves it is a log. The exact order is needed to specify the entire residue class, not to check a witness | Modular exponentiation |

Outside its proved range, a probable-prime test proves only compositeness. Label its other answer "probable prime" (PRP).

**Miller–Rabin bases with proved ranges.** The seven bases {2, 325, 9375, 28178, 450775, 9780504, 1795265022} are correct for every n < 2^64 (Sinclair, [miller-rabin.appspot.com](https://miller-rabin.appspot.com/)). Reduce each base modulo n; a zero residue supplies no witness, not a reason to reject a prime divisor of a base. The first 12 primes (2…37) are correct for n < ψ₁₂ = 318665857834031151167461, and the first 13 for n < ψ₁₃ = 3317044064679887385961981 ([Sorenson–Webster, Thm 1.1](https://arxiv.org/abs/1509.00864)). ψ₁₂ = 399165290221 · 798330580441 itself passes all 12 bases. Random bases give a probabilistic answer, not a proof.

## Library defaults (checked in source or documentation)

- **PARI 2.17.4** (see [pari-gp.md](pari-gp.md)): `isprime` proves. `ispseudoprime` is a test, `nextprime` finds the next PRP **including** its input. `factor_proven` upgrades full integer factorizations, not those tests. `primecert` produces ECPP certificates or N−1 certificates with flag 1. `primecertexport(c,1)` returns a Primo-format string for **ECPP**.
- **SymPy 1.14** [`isprime`, steps 1–3](https://raw.githubusercontent.com/sympy/sympy/1.14.0/sympy/ntheory/primetest.py): after cheap checks, the pure-Python path uses deterministic base sets up to (not including) ψ₁₃, then strong BPSW. With the gmpy backend it takes the BPSW shortcut instead, exact below 2^64. Beyond the verified range a positive BPSW answer is a probable prime, not a randomized error bound. Check large factors from `factorint` accordingly.
- **python-flint 0.9**: [`fmpz.is_prime()` and `is_probable_prime()`](https://raw.githubusercontent.com/flintlib/python-flint/0.9.0/src/flint/types/fmpz.pyx) call FLINT's proved and probable-prime routines respectively. The latter uses BPSW beyond its exact small-integer path (about 81 bits on 64-bit builds; [FLINT guarantees](https://flintlib.org/doc/guide/correctness/guarantees.html)). Full `fmpz.factor()` proves every prime factor; `factor(trial_limit=...)` can return a composite cofactor.
- **GMP-ECM 7.0.5**: “prime factor” and “prime cofactor” mean probable prime. [Exit status](https://manpages.debian.org/bookworm/gmp-ecm/ecm.1.en.html) describes the last attempt: masks 2/4/8 mean proper factor found / factor PRP / cofactor PRP; 14 is a successful split into two PRPs, 0 means no factor found, 8 can mean the input itself was found.
- **factordb** ([API example](https://factordb.com/api?query=1000036000099), JSON with `status` and `factors`): the database reported `FF` for 1000003·1000033 and `P` for 2^127−1. Treat every status as a database claim and prove factors locally.

## Choosing a factoring method

The L-notation running times below are **heuristic expected costs**, not worst-case guarantees or hard crossover sizes.

| Shape or size | Method and cost | Tool |
|---|---|---|
| Small factor p | ECM in time L_p[1/2, √2] · (log n)², depending on p rather than n ([Lenstra 1987](https://annals.math.princeton.edu/1987/126-3/p09)) | `echo N \| ecm -c CURVES B1` |
| p−1 or p+1 smooth | Pollard p−1 or Williams p+1 | `ecm -pm1`, `ecm -pp1` |
| General n up to about 100 digits | SIQS, L_n[1/2, 1] | YAFU, msieve, PARI `factorint` (MPQS) |
| General n beyond that | GNFS, L_n[1/3, (64/9)^{1/3}] (constant ≈ 1.923) | CADO-NFS |
| n = r^e − s with small r, s | SNFS, L_n[1/3, (32/9)^{1/3}] (constant ≈ 1.526), regardless of factor sizes ([Lenstra–Lenstra eds., 1993](https://www.cs.umd.edu/~gasarch/TOPICS/factoring/1993_Book_TheDevelopmentOfTheNumberField.pdf)) | CADO-NFS with a polynomial supplied by hand |

[GMP-ECM README, Table 1](https://gitlab.inria.fr/zimmerma/ecm/-/raw/master/README) (B1 / expected curves at default B2): factor digits 30 → 25e4 / 430; 35 → 1e6 / 904; 40 → 3e6 / 2350; 45 → 11e6 / 4480; 50 → 43e6 / 7553; 55 → 11e7 / 17769; 60 → 26e7 / 42017. Even if a factor of the target size exists, the model miss probability after that many curves is about exp(−1), not zero. Report "ECM to t40" and similar, never "no factor below 10^40".

Example (GMP-ECM 7.0.5):
```sh
echo "2^128+1" | ecm -sigma 1234 1e5   # step 1: 59649589127497217; two PRPs, exit 14
```
From the [CADO-NFS README, Quick Start](https://raw.githubusercontent.com/cado-nfs/cado-nfs/master/README.md): `./cado-nfs.py <N> -t 2`.

**Records, checked 2026-12-09**. Recheck them before you cite a feasibility limit or claim a record.
- ECM: the largest factor found has 83 digits, from 7^337+1 (R. Propper, 2013) ([Zimmermann, top 50](https://members.loria.fr/PZimmermann/records/top50.html)).
- General RSA challenge: [Weis, RSA-896](https://saweis.net/posts/rsa-896.html), 896 bits (270 digits), factored 2026-09-19. Do not use the [2020 RSA-250 computation](https://arxiv.org/abs/2006.06197) as the current limit.
- SNFS: 2^1277−1 (385 digits), September 2026 ([Lu, Appendix 3, C385](https://cognition.com/blog/factoring-rsa-260)); this exploits the polynomial shape, unlike the RSA challenge.
- ECPP: the largest in the cited ECPP table is R(109297), with 109297 digits (May 2025) ([Prime Pages top 20](https://t5k.org/top20/page.php?id=27)).

Tables and databases: the Cunningham project tables of b^n ± 1 (Wagstaff, [homes.cerias.purdue.edu/~ssw/cun](https://homes.cerias.purdue.edu/~ssw/cun/)) and factordb. Before you start a large job, check whether the number is already factored.

## Discrete logarithms

- **Generic**: Pohlig–Hellman reduces to the prime factors q of the group order, then BSGS or rho in O(√q). The PARI manual's q > 10^30 is a practical warning for its generic implementation, not a mathematical cutoff. Factor the order and prove the factors first; a wrong order makes PARI's answer undefined.
- **(Z/pZ)\***: index calculus. PARI 2.17.4 uses quadratic-sieve index calculus (“N < 10^60, say”); for larger generic prime fields consider NFS-DL, with heuristic cost L_p[1/3, (64/9)^{1/3}]. CADO-NFS runs `./cado-nfs.py -dlp -ell <ell> target=<t> <p>` and returns the log **modulo the prime ell | p−1, in an arbitrary unknown base**: compute the log of g as well and divide only if it is nonzero modulo ell. This gives a congruence, not necessarily a full log. For the invocation see [README.dlp](https://gitlab.inria.fr/cado-nfs/cado-nfs/-/raw/master/README.dlp); inspect [parameters/dlp](https://api.github.com/repos/cado-nfs/cado-nfs/contents/parameters/dlp) in the installed revision rather than treating the README's four examples as its inventory. Generic-prime benchmark: a 795-bit prime field (reported 2020); the measured log cost about three times the factorization cost at the same size ([Boudot et al.](https://arxiv.org/abs/2006.06197)). Do not compare this directly to a specially constructed prime: [Fried et al., §5](https://arxiv.org/pdf/1610.02874) used SNFS for a 1024-bit example.
- **F_q with small characteristic**: distinguish the practical record from the theorem: for F_{p^n} with n>p, [Lido, Thm 1.1](https://arxiv.org/pdf/2206.10327) proves a probabilistic algorithm with expected quasi-polynomial time. Binary-field benchmark: F_{2^30750} (reported 2020) ([GKLWZ](https://arxiv.org/abs/2008.02717)). Never transfer security or hardness intuition from prime fields to these fields. PARI `fflog` uses a cubic sieve for large fields of degree ≥ 5 and Coppersmith's algorithm in characteristic ≤ 5.
- ECDLP, pairings and cryptographic parameter choices belong to `math-elliptic-curve-cryptography` and `math-public-key-cryptanalysis`.
