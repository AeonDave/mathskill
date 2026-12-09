# Point-set arguments, continua, dimension and fixed points

Counterexample facts below were checked against the π-Base data blob (commit `3e5220e`, fetched 2026-12-09) unless another source is linked.

## π-Base: query it, with deduction

[π-Base](https://topology.pi-base.org) is a database of spaces, properties and implications (Clontz–Dabbs). Space pages are `https://topology.pi-base.org/spaces/S000205`, properties `.../properties/P000016`. The site is a JavaScript app; for scripted queries download the compiled blob linked from the [pi-base/data README](https://github.com/pi-base/data): `https://pub-65041ca69d744da88ade13abd31ad834.r2.dev/refs/heads/main.json` (1.4 MB). Keys: `properties` (251), `spaces` (227), `theorems` (948), `traits` (2146) on 2026-12-09.

- `traits` holds only asserted values. Only 51 spaces carry an asserted `Compact` (P000016); after forward-chaining the theorems (with contrapositives) compactness is decided for 224. Query after deduction or through the website search, never on raw traits.
- `counterexamples_id` is the number in Steen–Seebach, *Counterexamples in Topology* (zbMATH 0386.54001): Sorgenfrey line #51, Sorgenfrey plane #84, βω #111.
- Absence of a space with a property combination proves nothing: the website reports when the combination is refuted by a theorem; otherwise the question is open in the database, not in mathematics.

```python fragment
# needs network: curl -sL -m 30 -o pb.json <blob URL above>
import json, collections
d = json.load(open('pb.json', encoding='utf8'))
def atoms(f):                                   # 'when'/'then' are atoms or conjunctions of atoms
    if f['kind'] == 'atom': return {f['property']: f['value']}
    out = {}
    for g in f['subs']: out.update(atoms(g))
    return out
rules = []
for t in d['theorems']:
    w, th = atoms(t['when']), atoms(t['then']); rules.append((w, th))
    (q, v), = th.items()                        # all 'then' are single atoms in this release
    for p in w:                                 # contrapositive
        rest = {k: x for k, x in w.items() if k != p}; rest[q] = not v
        rules.append((rest, {p: not w[p]}))
known = collections.defaultdict(dict)
for t in d['traits']: known[t['space']][t['property']] = t['value']
for k in known.values():
    changed = True
    while changed:
        changed = False
        for w, th in rules:
            if all(k.get(p) == v for p, v in w.items()):
                for q, v in th.items():
                    if q not in k: k[q] = v; changed = True
name = {s['uid']: s['name'] for s in d['spaces']}
print([name[s] for s in known if known[s].get('P000016') is True and known[s].get('P000020') is False])
# ['Continuum power of $[0,1]$', 'Stone-Čech compactification $\\beta\\omega$ of the integers']  (compact, not sequentially compact)
```

## Counterexamples that break common steps

| Step that fails | Witness | Checked facts |
|---|---|---|
| Locally Euclidean + Hausdorff ⇒ metrizable/paracompact | Long line (S000149), long ray | Locally metrizable, path connected, countably compact, not compact, not paracompact, not metrizable, not contractible |
| Products preserve normality / Lindelöf | Sorgenfrey plane (S000076) | Sorgenfrey line: Lindelöf, separable, first countable, paracompact, not second countable, not metrizable. Its square: separable, regular, not normal, not Lindelöf |
| Compact ⇒ sequentially compact | βω (S000108), [0,1]^𝔠 | Compact, not sequentially compact |
| Connected ⇒ path connected | Topologist's sine curve (S000113), cofinite topology on ω (S000015), closed long ray (S000039) | Connected, not path connected (blob, 2026-12-09) |
| Trivial π₁ (or all πₙ) ⇒ contractible | Warsaw circle (S000205) | Compact, path connected, simply connected, not contractible, not locally connected; still has the fixed point property |
| π₁ of a compact planar 1-dim set is free / covering theory applies | Infinite earring (S000201; not the countable bouquet of circles S000139, the CW wedge with a finer topology) | Not semilocally simply connected, π₁ uncountable, H₁ contains the Baer–Specker group ∏Z ([Wikipedia summary with sources](https://en.wikipedia.org/wiki/Hawaiian_earring)) |
| Singular homology vanishes above the dimension | k-dimensional earring, k ≥ 2 (Barratt–Milnor) | H_q(ℍ_k; Q) uncountable for q > 1, q ≡ 1 mod (k−1): a compact 2-dimensional set in R³ with rational homology in every degree ≥ 2 |
| Schoenflies in dimension 3 | Alexander horned sphere | Inside is a 3-ball, exterior not simply connected ([Wikipedia](https://en.wikipedia.org/wiki/Alexander_horned_sphere)); tameness (locally flat, PL) is the needed hypothesis |

- For non-CW spaces singular, Čech and shape invariants differ; Čech cohomology sees the Warsaw circle as a circle. State which theory a claim uses before invoking a theorem proved for CW complexes (Whitehead, cellular approximation: `homotopy-theory-tools`).
- Covering-space classification needs path connected, locally path connected and semilocally simply connected; the earring fails the last.

## When the standard theorems apply

- Compact ⇔ sequentially compact holds for metrizable spaces; countably compact = sequentially compact for first countable spaces. Tychonoff for arbitrary products needs choice (it is equivalent to AC); for compact Hausdorff factors the ultrafilter lemma suffices.
- Urysohn metrization: regular + T₁ + second countable. Paracompact Hausdorff locally metrizable ⇒ metrizable (Smirnov); the long line shows paracompactness cannot be dropped.
- Invariance of domain and Brouwer's theorem need finite dimension; in Hilbert space the unit sphere is a retract of the ball.

## Dimension theory

- ind, Ind and covering dimension dim coincide on separable metrizable spaces; on metrizable spaces ind ≤ Ind = dim (Katětov); on compact Hausdorff spaces dim ≤ ind ≤ Ind and both inequalities can be strict (Filippov) ([Wikipedia, inductive dimension](https://en.wikipedia.org/wiki/Inductive_dimension)). Name the dimension function before quoting a theorem.
- A compact metrizable space of dimension n embeds in R^{2n+1} (Menger–Nöbeling, 1932; Nöbeling–Pontryagin extends this to separable metrizable spaces); covering dimension, not homological degree, controls this (the earring above).

## Fixed point theorems with exact hypotheses

| Theorem | Exact hypotheses | Fails without |
|---|---|---|
| Brouwer | f continuous, X homeomorphic to a closed n-ball (or compact convex ⊂ R^n) | Compactness (translation of R^n); finite dimension (shift on the Hilbert ball) |
| Schauder | Compact convex subset of a Banach (or locally convex) space; or f(C) relatively compact | Compactness of the image |
| Lefschetz | X compact triangulable, more generally a compact ENR/ANR; L(f) = Σ(−1)^k tr(f_* on H_k(X; Q)) ≠ 0 ⇒ fixed point ([statement](https://en.wikipedia.org/wiki/Lefschetz_fixed-point_theorem)) | L(f) = 0 gives no conclusion (a rotation of the torus is fixed-point free; so is an irrational rotation of S¹ with L = 0) |
| Kakutani | S ⊂ R^n nonempty compact convex; φ: S → 2^S with closed graph and φ(x) nonempty convex ([statement](https://en.wikipedia.org/wiki/Kakutani_fixed-point_theorem)) | Convex values (the standard counterexample jumps between two points) |

- Lefschetz is homotopy invariant: L(f) = χ(X) for f ≃ id, so every self-map homotopic to the identity on a compact ENR with χ ≠ 0 has a fixed point. Nielsen numbers give the lower bound on the number of fixed points in the homotopy class; L(f) only detects existence.
- The fixed point property is not a homotopy invariant and does not need contractibility: the Warsaw circle and the two-sided long line both have it (π-Base).
