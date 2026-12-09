---
name: math-tools
description: "Check an exact calculation, symbolic identity, finite instance or numerical estimate with a JSON-returning SymPy CLI. Use for algebra, calculus, matrices, integer arithmetic or summary statistics."
license: MIT
metadata:
  author: AeonDave
compatibility: "Python 3 with SymPy. Use the Mathskill checkout or export this skill with its calculator."
---

# Math tools

Write down the domain, assumptions and expected type of answer before computing. Use integers or fractions for exact input. A decimal literal introduces a floating approximation. Symbols have no assumed positivity or reality.

Run these from the checkout root or the exported skill directory. For an instructions-only install, get the [calculator from the matching Mathskill revision](https://github.com/AeonDave/mathskill/blob/main/script/math_calculator.py).

```sh
python script/math_calculator.py factor "x**4-1"
python script/math_calculator.py solve "(x**2-1)/(x-1)=2" x
python script/math_calculator.py det '[["1/3",1],[1,3]]'
```

The equation above has no solution: its only candidate is a pole. Keep excluded points when simplifying rational expressions. Check any roots or parameter families in the original equation. For a real limit at a finite point, check both sides when the statement needs them. For large primes record the primality method used.

Read [the operation reference](references/api_reference.md) for positional and JSON arguments, exact and approximate output, solver families and inconclusive results. For evidence about an infinite family, supply a mathematical argument connecting the calculation to the claim.
