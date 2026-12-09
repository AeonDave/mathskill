# Galois groups: computation, certification, realization

## Which tool certifies what

| Tool call | Domain and degree | Default status | Upgrade or cross-check |
|---|---|---|---|
| PARI `polgalois(T)` | irreducible T ∈ Q[x], deg ≤ 7; 8–11 only with the `galdata` package | Resolvent method on complex roots; the [manual (2.19)](https://pari.math.u-bordeaux.fr/dochtml/html/General_number_fields.html) warns that a wrong result is possible "in very rare cases" of insufficient precision | Frobenius witnesses (below), or a second system |
| PARI `galoisinit(T)` | T defines a Galois extension of Q (else the integer 0; [manual](https://pari.math.u-bordeaux.fr/dochtml/html/Galois_theory_and_class_field_theory.html)); a weakly super-solvable group is a prerequisite for most `galoisxxx` routines, not for `galoisinit` itself | Explicit automorphisms, checkable by substitution | `galoissubfields`, `galoisfixedfield`, `galoisidentify` give `[order, SmallGroup id]` |
| PARI `nfgaloisconj(T)` | any T | Flag 0 is complete: all Q-automorphisms of Q[x]/(T) | number of automorphisms = degree iff Galois |
| Sage `K.galois_group()`, `f.galois_group()` | `algorithm='pari'` up to 11, then `'gap'`; `'magma'` | Inherits the backend; Sage's docstring notes GAP documents degrees up to 15 | `G.transitive_number()`, `G.is_solvable()` |
| GAP `GaloisType(f)` | Q[x], documented to degree 15 | Transitive-group number only | needs TransGrp data for the degree |
| Magma `GaloisGroup(f)` | Q, number fields, any degree (p-adic Stauduhar, [Fieker–Klüners 2014](https://arxiv.org/abs/1211.3588)) | The [handbook](https://magma.maths.usyd.edu.au/magma/handbook/text/428) says the result is not proven | `GaloisProof(f, S)` with the returned `GaloisData` |
| SymPy `galois_group(f)` | Z or Q, degree ≤ 6 | Returns `(G, alt)`; raises `ValueError` above 6 | — |

Pitfalls observed in the lab (PARI from the Sage 10.10 env, 2026-12-09):

- `default(new_galois_format)` is `0`: for degree ≤ 7 the third entry is then the old index, not the transitive number. `polgalois(x^6-2)` returns `[12, -1, 1, "D(6) = S(3)[x]2"]`, but D6 is 6T3. Set `default(new_galois_format,1)` before reading k as nTk; for 8 ≤ d ≤ 11, k is the Butler–McKay number (`polgalois(x^8-2)` gives `[16,-1,8,...]`, Sage says 8T8).
- `galoisinit(x^5-x-1)` returned the integer 0, not an error: the field is not Galois. Test `type(G)=="t_VEC"` before using it.
- `polgalois(x^12-x-1)`: `error("sorry, galois of degree higher than 11 is not yet implemented.")`.
- GAP's TransGrp covers degrees up to 48 (degree 48 has 195,826,352 classes: [Holt–Royle–Tracey 2021](https://arxiv.org/abs/2102.07183)), but degrees 32 and 48 are separate downloads: in the lab `NrTransitiveGroups(32)` returns `fail`.

Over a number field K, PARI has no relative `polgalois`. Use Magma, or factor resolvents over K with `nffactor`, or compute the Galois group over Q of the absolute polynomial (`rnfequation`) and of the compositum, then compare orders: [K(roots of f):K] = |Gal(f/K)|.

## Resolvents versus Frobenius sampling

- **Stauduhar descent** walks down the subgroup lattice of S_n with G-relative H-invariants evaluated at approximate roots; it determines the group once the root precision is provably sufficient (p-adic in Magma, complex in PARI). This is the only route that identifies the group in general.
- **Dedekind**: for a prime p not dividing disc(f) and the leading coefficient, the degrees of the irreducible factors of f mod p form the cycle type of a Frobenius element. Each pattern proves an element of that cycle type exists in G. Chebotarev density makes the pattern frequencies converge to the class proportions; frequencies alone are a heuristic identification.
- **Cycle types cannot always separate groups.** A GAP run (`CycleStructurePerm` per conjugacy class, 2026-12-09) over all transitive groups of degrees 8–12: degrees 8–11 have no pair with identical cycle-type *distributions*, but 25 pairs in degree 8 (among them 8T10/8T11, 8T18/8T22, 8T32/8T33) and 9T12/9T13 share the *set* of occurring cycle types with different class sizes; degrees 10 and 11 have none. For those pairs no sample rules either group out by absence of a cycle type, and the frequencies separate them only heuristically (Chebotarev convergence). Degree 12 has pairs with identical distributions, 12T6/12T7 and 12T75/12T76: no sample distinguishes those at any size. Use resolvents.
- **Closing S_n or A_n by witnesses** ([Conrad, Recognizing Galois groups S_n and A_n](https://kconrad.math.uconn.edu/blurbs/galoistheory/galoisSnAn.pdf), Thms 2.1, 2.2, 3.1): a transitive subgroup of S_n containing a transposition and a p-cycle with prime p > n/2 is S_n; with a 3-cycle instead of the transposition it is A_n or S_n; a transposition and an (n−1)-cycle force S_n. Transitivity follows from irreducibility over Q (e.g. irreducible mod one good prime). A factor pattern (2, odd, odd, ...) yields a transposition by taking an odd power. A_n versus S_n: disc(f) is a square in Q iff G ⊆ A_n.
- **Proving a group is small** (not S_n) needs a factor of a resolvent or an explicit automorphism (`nfgaloisconj`), never the absence of a cycle type in a sample.

```python
from sympy import Poly, symbols, discriminant, primerange
from sympy.polys.numberfields.galoisgroups import galois_group
x = symbols('x'); f = x**5 - x - 1
D = discriminant(f, x)                      # 2869 = 19*151, not a square: G is not in A5
def cycle_type(p):                          # Dedekind: factor degrees mod p = cycle type of Frob_p (p not dividing D)
    return sorted(Poly(g, x).degree() for g, e in Poly(f, x, modulus=p).factor_list()[1])
types = {p: cycle_type(p) for p in primerange(2, 60) if D % p}
assert types[2] == [2, 3]                   # (2,3)-element; its cube is a transposition
assert any(t == [5] for t in types.values())  # a 5-cycle, 5 > 5/2 prime; irreducible mod p gives transitivity
# Conrad Thm 2.1: transitive + transposition + p-cycle (p > n/2) => S_5; cross-check with SymPy (degree <= 6 only)
G, in_alt = galois_group(f, by_name=True)
assert G.get_perm_group().order() == 120 and not in_alt
```

## Databases and labels

- **LMFDB number fields**: label `d.r.D.i` (degree, real places, |disc|, index). The API answers `https://www.lmfdb.org/api/nf_fields/?degree=5&galois_label=5T5&_format=json&_fields=label,coeffs,disc_abs`; `coeffs` lists the constant term first (5.1.1609.1 has coeffs `[1,1,-1,-1,0,1]`, i.e. x^5−x^3−x^2+x+1). Checked live 2026-12-09. Group pages: `https://www.lmfdb.org/GaloisGroup/8T8`. Use the LMFDB to find minimal-discriminant fields with a given nTk and to test a claimed "new" field.
- **Klüners–Malle database** of polynomials by transitive group (`galoisdb.math.upb.de`): unreachable on 2026-12-09; check the LMFDB first.
- **Transitive group labels** nTk follow the GAP/Magma numbering (Butler–McKay up to degree 11). Convert names through `TransitiveGroup(n,k)` in GAP or the LMFDB page, never by name strings: PARI names like `"2D_8(8)=[D(4)]2"` are not standard.

## Inverse Galois problem (status as of 2026-12-09; recheck)

- Every finite **solvable** group is a Galois group over Q (Shafarevich 1958; for the corrected proof see [Schmidt–Wingberg](https://web.archive.org/web/20050830000818/http://www.math.uiuc.edu/Algebraic-Number-Theory/0136/)). S_n and A_n are realized (Hilbert).
- PSL₂(F_p) for all primes p > 3 ([Zywina 2013](https://arxiv.org/abs/1303.3646)); PSL₂(F_{p³}) for odd p ≡ ±2, ±3, ±4, ±6 mod 13 ([Zywina 2015](https://arxiv.org/abs/1508.07916)); Ω_{2n+1}(p) and PΩ⁺_{4n}(p) for n > 1, p > 3 ([Zywina 2014](https://arxiv.org/abs/1409.1151)). PSL₂(F_q) for a general prime power q is not covered by these results.
- **Sporadic groups**: 25 of 26 realized during 1984–1989; the last, M23, by an explicit degree-23 polynomial in [Huang–Jackson–Lee–Poonen–Pries–Zhang, arXiv 2608.08538 (Aug 2026)](https://arxiv.org/abs/2608.08538). It is a 2026 preprint: check its refereeing status before citing M23 as settled, and do not cite older surveys that list M23 as open ([Häfner 2022](https://arxiv.org/abs/2202.08222)).
- The general problem is open. Method map: rigidity and braid orbits give regular realizations over Q(t), then Hilbert irreducibility specializes; Galois representations of modular forms or étale cohomology give groups of Lie type (Zywina); embedding problems give solvable groups.

## Solvability by radicals in practice

- In characteristic 0, f is solvable by radicals iff its Galois group is solvable: compute the group, then `G.is_solvable()` in Sage. Lab check: x^5−5x+12 is 5T2 (D5), solvable; x^5−x−1 is 5T5, not solvable. A quintic is solvable iff its group lies in 5T3 (F20).
- A solvable group does not mean a usable formula: radical expressions grow fast. Prefer the exact field description (`galoissubfields`, a tower of cyclic extensions) to explicit radicals.

## Hilbert irreducibility and generic polynomials

- For an irreducible F(t, x) ∈ Q(t)[x] with group G over Q(t), the specializations t₀ ∈ Q with smaller group form a thin set. Thin sets can still contain every value you test in a structured family; recompute the group of each specialization you use.
- Generic polynomials over Q are known for every transitive group of degree ≤ 5; for S5, x^5 + s x^3 − t(x+1) has generic dimension 2 ([table of generic polynomials](https://en.wikipedia.org/wiki/Generic_polynomial)). Use them to produce many fields with a fixed group, then filter by discriminant against the LMFDB.
