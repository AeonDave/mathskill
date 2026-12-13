# Count simple modules and assign weights without a Brauer table

Use an ordinary character table with class sizes and orders, a prime p and splitting coefficients. For the local side use a concrete group with explicit normalizers and class fusion. The [2026 manuscript, main theorem](https://github.com/openai/math/blob/0a7d702ba75d/preprints/The-Blockwise-Alperin-Weight-Conjecture-September-23-2026/build/sections/intro.tex#L24-L54) claims equality of these two counts for each block. Neither calculation below assumes that claim. Equality gives no preferred bijection or equivariance.

## Get the global count from a projection

Take R to be the p-regular classes, those with order prime to p. For ordinary irreducibles form

    Pχψ = Σ_{C∈R} |C| χ(C) conjugate(ψ(C)) / |G|.

- P is an orthogonal projector by column orthogonality. Its **connected components** for nonzero entries are precisely the p-blocks. A zero entry can lie inside a component. In fact |G|Pχψ is integral. It is an algebraic integer fixed by every cyclotomic automorphism since each coprime power map permutes the regular elements. Test for exact zero.
- For rows B of one block, ℓ(B) is the rank in characteristic zero of the table restricted to B×R. Ordinary rows restricted to R span all class functions there. Each uses only the Brauer basis elements of its block, so each block spans its part. See [Martínez, Thms 1.9 and 2.2](https://www.uv.es/jomimar8/pdfs/course%20notes.pdf#page=13).
- With known block labels use just the diagonal. **ℓ(B)=Σ_{χ∈B}Pχχ** since P restricted to the block is an orthogonal projection of that rank. This streams one row at a time with no modular field or decomposition matrix. It gives the number of simple modules, leaving their degrees and decomposition numbers undetermined.

**Why the components work.** Put UχC=χ(C)√(|C|/|G|), a unitary matrix, so P=U 1_R U†. For a row subset A, its diagonal projection commutes with P iff U†1_A U has no entries between regular and singular classes. A block has this property by [weak block orthogonality, Cor. 2.4](https://www.uv.es/jomimar8/pdfs/course%20notes.pdf#page=19). Conversely suppose the mixed entries vanish. The central idempotent selecting A has coefficient

    e_A(g) = Σ_{χ∈A} χ(1) χ(g⁻¹) / |G|.

It vanishes at singular g by taking the identity as the regular class. At regular g replace χ(1) in this sum by Σ_{u∈S}χ(u) for a Sylow p-subgroup S. Every extra summand cancels by the same mixed-entry condition. Each new multiplier is |S| times a fixed-space dimension. This cancels the entire p-part of the denominator, so the idempotent is p-integral. Hence A is a union of blocks by [Thm 2.6](https://www.uv.es/jomimar8/pdfs/course%20notes.pdf#page=21). Taking minimal nonempty commuting row sets proves the criterion.

GAP 4.15.1 with CTblLib 1.3.11. The second and eighth ordinary rows of M₁₁ have degrees 10 and 44. Their direct entry vanishes. Both connect to the trivial row. Compare with [`PrimeBlocks`, GAP §71.11](https://docs.gap-system.org/doc/ref/chap71.html).

```gap
gap> t := CharacterTable("M11");;
gap> reg := PositionsProperty(OrdersClassRepresentatives(t),IsOddInt);;
gap> g := function(i,j)
>     return Sum(reg,a->SizesConjugacyClasses(t)[a]*Irr(t)[i][a]
>                *ComplexConjugate(Irr(t)[j][a]))/Size(t);
> end;;
gap> P := List([1..10],i->List([1..10],j->g(i,j)));;
gap> [P[2][8], P[2][1], P[1][8], P*P=P];
[ 0, -1/8, -1/4, true ]
gap> B := Positions(PrimeBlocks(t,2).block,1);;
gap> [B, Sum(B,i->P[i][i]), RankMat(P{B}{B})];
[ [ 1, 2, 3, 4, 5, 8, 9, 10 ], 3, 3 ]
```

## Recover the local block from class sums

1. Enumerate subgroups Q of a Sylow subgroup up to Sylow conjugacy, **then fuse in G**. Include Q=1. Put H=N_G(Q). Only Q=O_p(H) can contribute. A defect-zero irreducible of H/Q vanishes on p-singular elements. For a nontrivial normal p-subgroup K of that quotient the fixed-space dimension would then be the degree divided by |K|, strictly between zero and the degree, contradicting irreducibility. See [Brauer–Nesbitt, Thm 2.8](https://www.uv.es/jomimar8/pdfs/course%20notes.pdf#page=22).
2. In Irr(H) retain ψ trivial on Q with |H/Q|/ψ(1) prime to p, in that order. The quotient index need not even be integral before the kernel test. There is no further orbit division for fixed Q. The remaining conjugations act by inner automorphisms of H/Q.
3. Compute a signature per global block on R using any ordinary row χ in it. For C use |C|χ(C)/χ(1) reduced at a single prime over p. For a candidate ψ compare this with the reduction of

       Σ_{D an H-class inside C} |D| ψ(D)/ψ(1).

   These are the evaluations on a class sum and its coefficient restriction, respectively. See [normalizer projection and its consequence](https://github.com/openai/math/blob/0a7d702ba75d/preprints/The-Blockwise-Alperin-Weight-Conjecture-September-23-2026/build/sections/group.tex#L66-L146). Sum over **every** fused class, use zero for an empty preimage, and divide in characteristic zero before reduction. A degree divisible by p can make termwise division in the residue field meaningless. Local and global block numbers are unrelated.

The code uses [`CentralCharacter` and `FrobeniusCharacterValue`, GAP §§72.8-17, 72.15-1](https://docs.gap-system.org/doc/ref/chap72.html). Regular classes keep the cyclotomic conductors prime to p. Their signatures separate blocks since the block idempotents above are supported on R. If field reduction fails, use the rational calculation below. Use tables of the actual groups, with their conjugacy classes in table order.

```gap
gap> checkWeights := function(G,p)
>     local t,reg,residue,bl,sig,deg,wt,seen,P,C,Q,H,u,f,n,psi,s,b;
>     t := CharacterTable(G);
>     reg := PositionsProperty(OrdersClassRepresentatives(t), x->x mod p<>0);
>     residue := function(v)
>         local r;
>         r := List(v,x->FrobeniusCharacterValue(x,p));
>         if fail in r then Error("unavailable reduction"); fi;
>         return r;
>     end;
>     b := PrimeBlocks(t,p).block;
>     bl := List(Set(b),i->Positions(b,i));
>     sig := List(bl,B->residue(CentralCharacter(Irr(t)[B[1]]){reg}));
>     if Length(Set(sig))<>Length(bl) then Error("ambiguous blocks"); fi;
>     deg := List(bl,B->RankMat(List(Irr(t){B},chi->chi{reg})));
>     for s in [1..Length(bl)] do
>         if Size(G)*deg[s]<>Sum(bl[s],i->Sum(reg,j->
>             SizesConjugacyClasses(t)[j]*Irr(t)[i][j]*ComplexConjugate(Irr(t)[i][j])))
>         then Error("block trace mismatch"); fi;
>     od;
>     wt := List(bl,B->[]);
>     seen := [];
>     P := SylowSubgroup(G,p);
>     for C in ConjugacyClassesSubgroups(P) do
>         Q := Representative(C);
>         if ForAny(seen,R->IsConjugate(G,Q,R)) then continue; fi;
>         Add(seen,Q);
>         H := Normalizer(G,Q);
>         if PCore(H,p)<>Q then continue; fi;
>         u := CharacterTable(H);
>         f := List(ConjugacyClasses(u),D->PositionProperty(ConjugacyClasses(t),
>             cl->Representative(D) in cl));
>         n := Size(H)/Size(Q);
>         for psi in Irr(u) do
>             if not IsSubgroup(KernelOfCharacter(psi),Q) or (n/psi[1]) mod p=0
>                then continue; fi;
>             s := List(reg,j->Sum(CentralCharacter(psi){Positions(f,j)}));
>             b := Position(sig,residue(s));
>             if b=fail then Error("unmatched weight"); fi;
>             Add(wt[b],[Q,psi]);
>         od;
>     od;
>     return rec(rows:=bl,keys:=sig,counts:=deg,weights:=wt);
> end;;
gap> profile := function(w)
>     return SortedList(List([1..Length(w.rows)],i->[w.counts[i],
>         SortedList(List(w.weights[i],v->[Size(v[1]),v[2][1]]))]));
> end;;
gap> profile(checkWeights(SymmetricGroup(5),2));
[ [ 1, [ [ 2, 2 ] ] ], [ 2, [ [ 4, 2 ], [ 8, 1 ] ] ] ]
gap> profile(checkWeights(AlternatingGroup(5),2));
[ [ 1, [ [ 1, 4 ] ] ], [ 3, [ [ 4, 1 ], [ 4, 1 ], [ 4, 1 ] ] ] ]
```

Read each pair as `[ℓ(B), list of [|Q|,ψ(1)]]`. In S₅ a Sylow-only search misses two weights, including an entire block. In A₅ dropping Q=1 loses the degree-four character. The three equal size/degree pairs stand for distinct weights. Preserve `rows`, `keys` and `weights` for an audit. The display loses their identities. For large Sylow groups the subgroup census dominates. Substitute a certified list of radical classes with their embeddings, or report only the local contributions found.

## Bypass a missing residue field with rational multiplicities

For a fixed Q and inflated ψ, induce θ=Ind_H^G ψ with [`InducedClassFunction`, GAP §72.9-3](https://docs.gap-system.org/doc/ref/chap72.html). For each block compute

    m_B = Σ_{χ∈B} χ(1) ⟨χ,θ⟩ / θ(1).

The assigned block has **m_B ≡ 1 mod p**, all others have residue zero. Expand the idempotent e_B above, retain just its H coefficients and take the normalized trace against ψ. Frobenius reciprocity gives exactly m_B, since θ(1)=[G:H]ψ(1). The coefficient restriction acts by an integral scalar in the splitting p-modular system. Thus this rational number has denominator prime to p after cancellation. Reducing the scalar gives the block test of step 3. This works even when the ordinary character values are nonrational. For a table-only calculation induction requires the actual embedding's fusion.

A case that benefits is C₂₁₄ at p=2 with a character of order 107. A class of order 107 can require a Conway polynomial of degree 106, unavailable in the tested GAP 4.15.1 setup. Here H=G for the Sylow subgroup. Induction is the identity, so just locate ψ among the ordinary rows and read its block.

At p=2 in A₅ the trivial weight of a Sylow normalizer induces to the permutation character on five points. Choosing the largest mass picks the **wrong** block.

```gap
gap> G := AlternatingGroup(5);; t := CharacterTable(G);;
gap> [(t mod 2)=fail,(CharacterTable("A5") mod 2)=fail];
[ true, false ]
gap> H := Normalizer(G,SylowSubgroup(G,2));;
gap> ind := InducedClassFunction(TrivialCharacter(H),G);;
gap> b := PrimeBlocks(t,2).block;;
gap> mass := List(Set(b),k->Sum(Positions(b,k),i->
>     Irr(t)[i][1]*ScalarProduct(Irr(t)[i],ind))/ind[1]);;
gap> [mass,List(mass,m->m mod 2)];
[ [ 1/5, 4/5 ], [ 1, 0 ] ]
```
