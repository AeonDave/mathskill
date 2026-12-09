# Automated geometry proving: algebraic, area, synthetic and neural provers

Runs: SymPy 1.14 and z3 5.0 (Windows Python), Singular 4.4 (lab), 2026-12-09. GeoGebra Discovery, JGEX, GCLC and AlphaGeometry were not run: doc-verified only.

## Choose the prover by what the statement says

| Statement | Method | Output | Stops at |
|---|---|---|---|
| Hypotheses and conclusion are polynomial equalities (incidence, parallel, perpendicular, equal length, concyclic) | Wu's characteristic sets; Groebner with Rabinowitsch or saturation | Generic truth over C plus NDG polynomials | Order, sign, "inside", internal vs external |
| Constructive statement (each point built from earlier ones by a fixed construction list), conclusion a ratio/area/Pythagoras equality | Area method | Short proof by eliminating constructed points with signed-area lemmas, NDG emitted | Non-constructive hypotheses, inequalities |
| Olympiad problem, readable proof wanted | Deductive database + algebraic chasing (JGEX full-angle and DD; AlphaGeometry DD+AR) with auxiliary-point search | Proof in the rule language | Problems the language cannot express |
| Any statement with inequalities or order | Real QE/CAD, nlsat (z3), SOS certificates (`math-algebraic-geometry`) | Decision or checkable identity | Doubly exponential CAD; SOS may not exist at a given degree |

## Algebraic methods: what a proof proves

Encode: choose independent coordinates u (free points, after fixing A=(0,0), B=(u1,0)) and dependent ones x; hypotheses H(u,x)=0, conclusion g(u,x)=0.

- **Wu (Ritt–Wu)**: triangularize H into a characteristic set, pseudo-divide g successively. Zero final pseudo-remainder proves g=0 wherever all initials (leading coefficients) are nonzero; the initials are the nondegeneracy conditions. If the characteristic set is reducible, a zero remainder holds only on the components you kept; Wu's method then proves "generically true" in the component sense.
- **Groebner, refutational**: g holds on {H=0, ndg≠0} over C iff 1 ∈ (H, 1 − t·ndg·g). Equivalently g ∈ √(H : ndg^∞). In Singular, `sat(H, ndg)` returns the ideal (H : ndg^∞) (Singular 4.4: an `ideal`, not a list; `[1]` picks the first generator and silently proves nothing) and `reduce(g, std(S))==0` proves g ∈ that ideal, which is stronger than radical membership; use Rabinowitsch when g may vanish only to higher multiplicity.
- **Generic truth**: treat u as parameters, i.e. compute over Q(u)[x]. The denominators met are the NDG. "True generically" means true on a Zariski-dense open subset of every component where u stays independent; it says nothing about the excluded set.
- **The NDG list is part of the theorem.** Over C it must also exclude isotropic lines (direction (1, ±i)), along which "perpendicular foot" and "circle through three points" degenerate. Every real nondegenerate configuration avoids them automatically, so a complex counterexample can sit inside "u1·u3 ≠ 0".
- **Reducible hypotheses**: the polynomial condition "XI bisects angle BXC" cannot tell the internal from the external bisector, so the equations for "intersection of angle bisectors" are satisfied by the incenter and the three excenters. A statement true for the incenter only fails generically; split the variety (Singular `minAssGTZ`) or encode the real choice with a half-angle parameter or a sign condition and move to real methods.

### Certified example: the Simson line with its exact NDG

```python
from sympy import symbols, groebner, Matrix, I, expand
u1,u2,u3,y0,x,y,a1,b1,a2,b2,t = symbols('u1 u2 u3 y0 x y a1 b1 a2 b2 t')
x0 = u1/2                      # A=(0,0), B=(u1,0), C=(u2,u3); circumcentre O=(u1/2, y0)
H = [(u2-x0)**2 + (u3-y0)**2 - x0**2 - y0**2,      # C on circle
     (x-x0)**2 + (y-y0)**2 - x0**2 - y0**2,        # P=(x,y) on circle
     (a1-u1)*u3 - b1*(u2-u1), (x-a1)*(u2-u1) + (y-b1)*u3,   # D: foot on BC
     a2*u3 - b2*u2, (x-a2)*u2 + (y-b2)*u3]                   # E: foot on CA; F=(x,0) is the foot on AB
concl = Matrix([[a1, b1, 1], [a2, b2, 1], [x, 0, 1]]).det()  # D, E, F collinear
# "Nondegenerate triangle" (u1*u3 != 0) is not enough over C: CA below is isotropic, radius is 0
w = {u1: 2, u2: 2, u3: 2*I, y0: I, x: -I, y: 1, a1: 2, b1: 1, a2: 2, b2: 2*I}
assert all(expand(h.subs(w)) == 0 for h in H) and expand((u1*u3).subs(w)) != 0
assert expand(concl.subs(w)) == 3*I - 4
# With both isotropy conditions added, GB = {1} certifies the theorem off ndg = 0
ndg = u1*u3*(u2**2 + u3**2)*((u2-u1)**2 + u3**2)
G = groebner(H + [1 - t*ndg*concl], t, a1, b1, a2, b2, x, y, y0, u1, u2, u3, order='grevlex')
assert G.exprs == [1]
```

The same in Singular (lab run, output `0` then `0`: the first is the remainder, the second is the boolean `0` = false, i.e. with only u1·u3 the conclusion is not in the saturation):

```singular
ring r = 0, (a1,b1,a2,b2,x,y,y0,u1,u2,u3), dp;
poly x0 = u1/2;
ideal H = (u2-x0)^2+(u3-y0)^2-x0^2-y0^2, (x-x0)^2+(y-y0)^2-x0^2-y0^2,
          (a1-u1)*u3-b1*(u2-u1), (x-a1)*(u2-u1)+(y-b1)*u3, a2*u3-b2*u2, (x-a2)*u2+(y-b2)*u3;
poly g = a1*b2 - a2*b1 - x*(b2 - b1);
LIB "elim.lib";
ideal S = sat(H, u1*u3*(u2^2+u3^2)*((u2-u1)^2+u3^2));
reduce(g, std(S));                         // 0
reduce(g, std(sat(H, u1*u3))) == 0;        // 0 (false)
quit;
```

Scaling: Groebner cost grows fast with the number of dependent variables; fix coordinates to kill symmetry (one point at the origin, one on an axis), substitute linear hypotheses, and prefer Wu or the area method for long construction sequences. `math-algebraic-geometry` owns orders, `modStd` trust and elimination.

## Real versus complex validity

Universal truth over C with an NDG implies truth over R with the same NDG. The converse fails, and statements with order cannot be phrased as ideals at all. For those, decide the real formula: z3's nlsat decides quantifier-free nonlinear real arithmetic; QEPCAD B, Tarski and Mathematica `Reduce`/`Resolve` do full CAD-based quantifier elimination (doc-verified; GeoGebra Discovery 5 downloads Tarski 1.37 for its real computations, per its [README](https://github.com/kovzol/geogebra-discovery)).

```python
from z3 import Reals, Solver, Not, unsat, sat
x, y, s = Reals('x y s')
# Weitzenboeck: a^2+b^2+c^2 >= 4*sqrt(3)*Area for A=(0,0), B=(1,0), C=(x,y), y>0 (Area = y/2)
lhs = (x-1)**2 + y**2 + x**2 + y**2 + 1
S = Solver(); S.add(s*s == 3, s > 0, y > 0, Not(lhs >= 2*s*y))
assert S.check() == unsat                       # no real counterexample
S = Solver(); S.add(s*s == 3, s > 0, y > 0, Not(lhs > 2*s*y))
assert S.check() == sat and S.model()[x].as_fraction() == 1/2   # equality only at the equilateral triangle
```

`unsat` here is trusted to z3 (nlsat: Jovanović and de Moura, IJCAR 2012, [doi:10.1007/978-3-642-31365-3_27](https://doi.org/10.1007/978-3-642-31365-3_27)). The checkable proof is the SOS identity lhs − 2√3·y = 2(x − 1/2)² + 2(y − √3/2)², verified by expansion.

## Area method

Invariants: signed area S_ABC, Pythagoras difference P_ABC = AB² + CB² − AC², ratio of directed collinear segments. Each constructed point is eliminated from the conclusion by a lemma for its construction type, so proofs stay short and readable and NDG conditions (lines not parallel, points distinct) are generated at each step. It decides constructive statements whose conclusion is a polynomial equality in these invariants; it does not handle inequalities. Reference: Janičić, Narboux, Quaresma, "The Area Method", J. Automated Reasoning 48 (2012) 489–532, [doi:10.1007/s10817-010-9209-7](https://doi.org/10.1007/s10817-010-9209-7) (originated with Chou, Gao and Zhang).

## Synthetic and neural provers

- **JGEX** (Java Geometry Expert): implements Wu's method, the full-angle method and a full-angle deductive database, with visual proof presentation ([README](https://github.com/kovzol/Java-Geometry-Expert)).
- **GeoGebra Discovery / GeoGebra `ProveDetails`**: symbolic; returns `{true}` (true whenever the diagram is constructible), `{false}`, `{}` (undecided) or `{true, {"AreCollinear(A,B,C)", ...}}` meaning true unless one listed degeneracy holds; the list need not be minimal (the manual's example returns two spurious conditions for a = b + c on a line) ([manual](https://geogebra.github.io/docs/manual/en/commands/ProveDetails/)). A boolean typed in the algebra view is checked numerically.
- **AlphaGeometry** (Trinh et al., [Nature 625, 476–482, 2024](https://www.nature.com/articles/s41586-023-06747-5)): language model proposes auxiliary points, symbolic engine (deductive database + algebraic reasoning) closes the proof. Benchmark IMO-AG-30: IMO geometry problems since 2000 that its language can express (75% of the non-combinatorial geometry problems; geometric inequalities and combinatorial geometry cannot be translated). Solved 25; Wu's method baseline 10 (success = decided within the time limit; the paper notes Groebner/Wu decide all 30 in principle); DD+AR with human heuristics 18.
- **Baseline caveat**: Sinha et al. ([arXiv:2404.06405](https://arxiv.org/abs/2404.06405), 2024) report Wu's method alone solving 15 of IMO-AG-30, Wu + DD + AR 21 on a CPU laptop in 5 min/problem, and AlphaGeometry + Wu 27. Baselines depend heavily on configuration; quote the run conditions.
- **AlphaGeometry2** (Chervonyi et al., [arXiv:2502.03544](https://arxiv.org/abs/2502.03544) v3, 2025): language extended to movement and linear equations of angles, ratios and distances; coverage of IMO 2000–2024 geometry problems 66% → 88%; solve rate 84% of those problems versus 54% for AG1; code at github.com/google-deepmind/alphageometry2. Rates are on formalized statements; natural-language input was reported as work in progress.
- Newer systems appear quickly (Nature listed "Proposing and solving olympiad geometry with guided tree search", 26 January 2026); check current benchmarks before claiming a state of the art.

## Pitfalls

- Fixing coordinates (A at origin, B on the x-axis) silently assumes A ≠ B; it is an NDG.
- "Proved" by a numeric check at random points is probabilistic (Schwartz–Zippel style); it becomes a proof only with a degree bound and enough points, or by an exact GB.
- A GB computed in characteristic p (fast modular runs) is not a proof over Q.
