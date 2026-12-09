#!/usr/bin/env python3
"""Evaluate a named mathematical operation and return one JSON object."""

import ast
import io
import json
import keyword
import math
import operator
import sys
import tokenize
from functools import reduce

try:
    import sympy as sp
except ImportError:
    sys.exit('{"success":false,"error":"Install SymPy in this Python environment"}')


FUNCTIONS = {name: getattr(sp, name) for name in (
    "sqrt Abs sin cos tan sec csc cot asin acos atan atan2 sinh cosh tanh exp log "
    "sign factorial binomial floor ceiling gamma erf conjugate re im Rational"
).split()}
FUNCTIONS.update(abs=sp.Abs, ln=sp.log)
CONSTANTS = {"pi": sp.pi, "I": sp.I, "E": sp.E, "oo": sp.oo, "inf": sp.oo,
             "zoo": sp.zoo, "nan": sp.nan}
BINARY = {ast.Add: operator.add, ast.Sub: operator.sub, ast.Mult: operator.mul,
          ast.Div: operator.truediv, ast.Pow: operator.pow, ast.Mod: sp.Mod}


def symbol(name):
    if (not isinstance(name, str) or not name.isidentifier() or name.startswith("_")
            or keyword.iskeyword(name) or name in FUNCTIONS or name in CONSTANTS):
        raise ValueError(f"Expected a variable name, got {name!r}")
    return sp.Symbol(name)


def expression(value, denominators=None):
    """Interpret scalar arithmetic only; record explicit poles before cancellation."""
    if type(value) not in (str, int, float):
        raise ValueError("Expected a scalar expression")
    tokens = tokenize.generate_tokens(io.StringIO(str(value).strip()).readline)
    pieces = []
    previous = None
    for token in tokens:
        kind, word = token.type, token.string
        if kind in (tokenize.ENDMARKER, tokenize.NEWLINE, tokenize.NL):
            continue
        if kind not in (tokenize.NAME, tokenize.NUMBER, tokenize.OP):
            raise ValueError("Unexpected token in expression")
        if previous:
            prev_kind, prev_word = previous
            if (prev_kind in (tokenize.NUMBER, tokenize.NAME) or prev_word == ")") and (
                kind == tokenize.NAME or word == "("
            ) and not (prev_kind == tokenize.NAME and word == "("):
                pieces.append((tokenize.OP, "*"))
        pieces.append((kind, word))
        previous = kind, word

    source = tokenize.untokenize(pieces).strip()
    root = ast.parse(source, mode="eval").body

    def visit(node):
        if isinstance(node, ast.Name):
            return CONSTANTS[node.id] if node.id in CONSTANTS else symbol(node.id)
        if isinstance(node, ast.Constant):
            if type(node.value) is int:
                return sp.Integer(node.value)
            if type(node.value) is float:
                return sp.Float(ast.get_source_segment(source, node).replace("_", ""))
        if isinstance(node, ast.UnaryOp) and isinstance(node.op, (ast.UAdd, ast.USub)):
            operand = visit(node.operand)
            return -operand if isinstance(node.op, ast.USub) else operand
        if isinstance(node, ast.BinOp) and type(node.op) in BINARY:
            left, right = visit(node.left), visit(node.right)
            if isinstance(node.op, ast.Div) or (isinstance(node.op, ast.Pow) and right.is_negative):
                divisor = right if isinstance(node.op, ast.Div) else left
                if divisor.is_zero is True:
                    raise ValueError("Division by zero")
                if denominators is not None:
                    denominators.append(divisor)
            return BINARY[type(node.op)](left, right)
        if (isinstance(node, ast.Call) and isinstance(node.func, ast.Name)
                and node.func.id in FUNCTIONS and not node.keywords):
            args = [visit(arg) for arg in node.args]
            name = node.func.id
            result = FUNCTIONS[name](*args)
            if denominators is not None:
                if name in ("log", "ln"):
                    denominators.append(args[0])
                    if len(args) == 2:
                        denominators.extend((args[1], sp.log(args[1])))
                elif name in ("tan", "sec"):
                    denominators.append(sp.cos(args[0]))
                elif name in ("cot", "csc"):
                    denominators.append(sp.sin(args[0]))
            return result
        raise ValueError("Use scalar arithmetic, named math functions and ** for powers")

    return visit(root)


def integer(value, minimum=None):
    result = expression(value)
    if not isinstance(result, sp.Integer) or (minimum is not None and result < minimum):
        raise ValueError("Expected an integer" + (f" >= {minimum}" if minimum is not None else ""))
    return int(result)


def numeric(value):
    approx = value.evalf()
    if approx.is_real and approx.is_finite and approx.is_number:
        rounded = float(approx)
        if math.isfinite(rounded):
            return rounded
    return str(approx)


def matrix(rows):
    if not isinstance(rows, list) or not rows or any(not isinstance(row, list) or not row for row in rows):
        raise ValueError("Expected a nonempty array of nonempty matrix rows")
    return sp.Matrix([[expression(entry) for entry in row] for row in rows])


def equation(text, denominators=None):
    parts = str(text).split("=")
    if len(parts) > 2:
        raise ValueError("Expected one equation")
    left = expression(parts[0], denominators)
    return left if len(parts) == 1 else left - expression(parts[1], denominators)


def solve(equation_str, variable_str="x"):
    var = symbol(variable_str)
    denominators = []
    residual = equation(equation_str, denominators)
    roots = sp.solveset(residual, var, domain=sp.S.Complexes)
    for divisor in set(denominators):
        roots -= sp.solveset(divisor, var, domain=sp.S.Complexes)
    finite = isinstance(roots, sp.FiniteSet) or roots == sp.S.EmptySet
    candidates = sorted(roots, key=sp.default_sort_key) if finite else []
    parameters = set().union(residual.free_symbols, *(d.free_symbols for d in denominators)) - {var}
    return {"solution_set": str(roots), "solutions": list(map(str, candidates)),
            "solutions_latex": list(map(sp.latex, candidates)),
            "solutions_numeric": list(map(numeric, candidates)),
            "parameters": sorted(map(str, parameters)),
            "scope": "generic parameters; check exceptional values" if parameters else "check original function domains",
            "count": len(candidates) if finite and not parameters else None}


def solve_system(equations, variables):
    if not isinstance(equations, list) or not isinstance(variables, list) or not equations or not variables:
        raise ValueError("Supply arrays of equations and unknowns")
    divisors = []
    residuals = [equation(eq, divisors) for eq in equations]
    proposed = sp.solve(residuals, [symbol(v) for v in variables], dict=True)
    candidates = []
    for candidate in proposed:
        if any(d.subs(candidate, simultaneous=True).is_zero is True for d in divisors):
            continue
        candidates.append(candidate)
    return {"solutions": str(candidates), "type": "list",
            "required_nonzero": sorted({str(d) for d in divisors if d.is_zero is not False}),
            "scope": "candidates; check original equations, domains and exceptional parameters"}


def integrate(expr_str, var_str="x", lower=None, upper=None):
    if (lower is None) != (upper is None):
        raise ValueError("Supply both integration bounds")
    var = symbol(var_str)
    bounds = var if lower is None else (var, expression(lower), expression(upper))
    return sp.integrate(expression(expr_str), bounds)


def limit(expr_str, var_str, point, direction=None):
    point = expression(point)
    if direction is None:
        direction = "-" if point == sp.oo else "+"
    if direction not in ("+", "-", "+-"):
        raise ValueError("Direction must be +, - or +-")
    expr, var = expression(expr_str), symbol(var_str)
    if direction == "+-":
        if point in (sp.oo, -sp.oo):
            raise ValueError("Use the inward direction at infinity")
        left, right = sp.limit(expr, var, point, dir="-"), sp.limit(expr, var, point, dir="+")
        if left != right:
            raise ValueError(f"Two-sided limit not established: left={left}, right={right}")
        return left
    return sp.limit(expr, var, point, dir=direction)


def samples(numbers):
    if not isinstance(numbers, list) or not numbers:
        raise ValueError("Expected a nonempty array of observations")
    return [expression(n) for n in numbers]


def mean(numbers):
    data = samples(numbers)
    return sum(data) / len(data)


def variance(numbers, population=True):
    data = samples(numbers)
    if type(population) is not bool:
        raise ValueError("population must be a JSON boolean")
    divisor = len(data) if population else len(data) - 1
    if not divisor:
        raise ValueError("Sample variance requires two observations")
    center = sum(data) / len(data)
    return sp.simplify(sum(sp.Abs(item - center)**2 for item in data) / divisor)


def factorization(n):
    n = integer(n)
    if n == 0:
        raise ValueError("Zero has no prime factorization")
    factors = sp.factorint(n)
    terms = [str(p) if e == 1 else f"{p}^{e}" for p, e in factors.items()]
    return {"factors": {str(p): int(e) for p, e in factors.items()}, "factorization": " × ".join(terms) or "1"}


def primality(n):
    n = integer(n)
    passed = sp.isprime(n)
    status = "probable prime" if passed and n >= 2**64 else "prime" if passed else "not prime"
    return {"number": n, "is_prime": passed, "status": status}


def compare(a, b):
    residual = sp.simplify(expression(a) - expression(b))
    return {"equal": residual.is_zero, "difference": str(residual)}


def eigenvalues(rows):
    values = matrix(rows).eigenvals()
    return {"eigenvalues": {str(k): int(v) for k, v in values.items()},
            "latex": {sp.latex(k): int(v) for k, v in values.items()}}


def eigenvectors(rows):
    return {"eigenvectors": [
        {"eigenvalue": str(v), "multiplicity": int(count), "eigenvectors": list(map(str, basis))}
        for v, count, basis in matrix(rows).eigenvects()
    ]}


def rref(rows):
    reduced, pivots = matrix(rows).rref()
    return {"rref": str(reduced), "pivot_columns": list(pivots), "latex": sp.latex(reduced)}


def divide(a, b):
    divisor = expression(b)
    if divisor.is_zero is True:
        raise ValueError("Division by zero")
    return sp.simplify(expression(a) / divisor)


def power(base, exp):
    base, exponent = expression(base), expression(exp)
    if base.is_zero is True and exponent.is_negative is True:
        raise ValueError("Division by zero")
    return base ** exponent


def partial(expr_str, *variables):
    if not variables:
        raise ValueError("Specify the differentiation variables")
    return sp.diff(expression(expr_str), *(symbol(v) for v in variables))


def substitute(expr_str, substitutions):
    if not isinstance(substitutions, dict):
        raise ValueError("Supply a map from variable names to values")
    replacements = {symbol(k): expression(v) for k, v in substitutions.items()}
    denominators = []
    expr = expression(expr_str, denominators)
    for divisor in denominators:
        if divisor.subs(replacements, simultaneous=True).is_zero is True:
            raise ValueError("Substitution lies outside the original domain")
    return sp.simplify(expr.subs(replacements, simultaneous=True))


OPERATIONS = {
    "add": lambda *args: sp.simplify(sum(map(expression, args))),
    "subtract": lambda a, b: sp.simplify(expression(a) - expression(b)),
    "multiply": lambda *args: sp.simplify(sp.prod(map(expression, args))),
    "divide": divide,
    "mod": lambda a, b: sp.Mod(expression(a), expression(b)),
    "power": power,
    "sqrt": lambda x: sp.sqrt(expression(x)),
    "abs": lambda x: sp.Abs(expression(x)),
    "factorial": lambda n: sp.factorial(integer(n, 0)),
    "simplify": lambda expr_str: sp.simplify(expression(expr_str)),
    "expand": lambda expr_str: sp.expand(expression(expr_str)),
    "factor": lambda expr_str: sp.factor(expression(expr_str)),
    "solve": solve, "solve_system": solve_system, "substitute": substitute,
    "derivative": lambda expr_str, var_str="x", order=1: sp.diff(expression(expr_str), symbol(var_str), integer(order, 0)),
    "partial": partial, "integrate": integrate, "limit": limit,
    "series": lambda expr_str, var_str="x", point=0, order=6: sp.series(expression(expr_str), symbol(var_str), expression(point), integer(order)),
    "sum": lambda expr_str, var_str, start, end: sp.summation(expression(expr_str), (symbol(var_str), expression(start), expression(end))),
    "trig_simplify": lambda expr_str: sp.trigsimp(expression(expr_str)),
    "trig_expand": lambda expr_str: sp.expand_trig(expression(expr_str)),
    "to_radians": lambda degrees: sp.pi * expression(degrees) / 180,
    "to_degrees": lambda radians: 180 * expression(radians) / sp.pi,
    "matrix": matrix, "det": lambda rows: matrix(rows).det(), "inverse": lambda rows: matrix(rows).inv(),
    "matrix_mult": lambda matrix_a, matrix_b: matrix(matrix_a) * matrix(matrix_b),
    "eigenvalues": eigenvalues, "eigenvectors": eigenvectors, "rref": rref,
    "gcd": lambda *numbers: abs(reduce(math.gcd, map(integer, numbers))),
    "lcm": lambda *numbers: abs(reduce(sp.ilcm, map(integer, numbers))),
    "prime_factors": factorization, "is_prime": primality, "nth_prime": lambda n: sp.prime(integer(n, 1)),
    "binomial": lambda n, k: sp.binomial(integer(n), integer(k)),
    "mean": mean, "variance": variance, "std_dev": lambda numbers, population=True: sp.sqrt(variance(numbers, population)),
    "evaluate": lambda expr_str, precision=15: expression(expr_str).evalf(integer(precision, 1)),
    "latex": lambda expr_str: {"latex": sp.latex(expression(expr_str))}, "compare": compare,
}
for alias, name in {"diff": "derivative", "integral": "integrate", "taylor": "series",
                    "determinant": "det", "eval": "evaluate"}.items():
    OPERATIONS[alias] = OPERATIONS[name]


def calculate(name, args):
    if name not in OPERATIONS:
        raise ValueError(f"Unknown operation {name!r}")
    operation = OPERATIONS[name]
    if len(args) == 1 and args[0].lstrip().startswith("{"):
        result = operation(**json.loads(args[0], parse_float=str))
    else:
        values = [json.loads(arg, parse_float=str) if arg.lstrip().startswith(("[", "{")) else arg for arg in args]
        result = operation(*values)
    if isinstance(result, sp.MatrixBase):
        return {"matrix": str(result), "latex": sp.latex(result), "shape": list(result.shape)}
    if isinstance(result, dict):
        return result
    if isinstance(result, int):
        result = sp.Integer(result)
    return {"result": str(result), "latex": sp.latex(result), "numeric": numeric(result), "type": type(result).__name__}


def main(argv):
    if not argv or argv[0] in ("help", "-h", "--help"):
        print("math_calculator.py OPERATION [ARG ...]\n" + ", ".join(sorted(OPERATIONS)))
        return 0
    try:
        payload = {"success": True, **calculate(argv[0].lower(), argv[1:])}
        print(json.dumps(payload, allow_nan=False))
        return 0
    except Exception as error:
        print(json.dumps({"success": False, "error": str(error)}))
        return 1


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
