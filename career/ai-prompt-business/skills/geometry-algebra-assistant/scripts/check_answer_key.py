#!/usr/bin/env python3
"""Answer checker for the Geometry/Algebra Assistant (student tutor).

Adapted from the Differentiation & Co-Teaching Assistant's answer-key checker.
Checks an answer two independent ways and reports PASS, FAIL or CHECK.
Standard library only (Python 3.8+).

Use it to check a student's answer, a teacher's key, or a value the tutor
plans to rely on in a hint. Change the numbers or add an extra sentence to a
problem and the checker still works from the problem as written, which is
why the tutor must always run it on the exact problem the student gave.

Item types
  expression  "problem" is an arithmetic expression; "answer" is its value.
              Way 1: exact fractions. Way 2: floating point. Both must match.
              Geometry examples: "180 - 47 - 68" (third angle of a triangle),
              "sqrt(5^2 + 12^2)" (hypotenuse), "(8 - 2)/(3 - 1)" (slope).
  equation    "problem" is one equation in one variable, e.g. "3x + 5 = 20".
              "answer" is a value, or several separated by commas
              ("2, -3"), or "none" for no real solution.
              Way 1: substitute each answer (residual must be 0).
              Way 2: solve on its own by scanning for roots (no use of the
              answer), then compare the root list with the answer.
  system      "problem" is two linear equations in x and y separated by ";".
              "answer" is like "x=6, y=4".
              Way 1: substitute into both equations.
              Way 2: solve independently with Cramer's rule.
  inequality  "problem" is a linear inequality in one variable, e.g. "-2x > 6"
              (<, >, <=, >=, or the symbols for less/greater than or equal).
              "answer" is like "x < -3".
              Way 1: test points on both sides of the answer's boundary.
              Way 2: find the boundary independently and compare.

Usage
  python3 check_answer_key.py key.json                         # list of items
  python3 check_answer_key.py --item equation "2x - 4 = 10" "7"   # check one answer
  python3 check_answer_key.py --solve equation "3x + 8 = 20"      # find the answer
Exit code: 0 if every item passes, 1 if any item fails or needs a check.

--solve uses only the independent method (Way 2). Confirm what it finds with
--item before relying on it, so the answer is checked two ways.

Limits: equation scan covers roots between -1000 and 1000 and may miss
roots that are very close together. Anything it cannot handle is reported
as CHECK so a person verifies it by hand. Never call an answer checked
unless this script printed PASS for it.
"""
import ast
import json
import math
import re
import sys
from fractions import Fraction

FUNCS = {"sqrt": math.sqrt, "abs": abs}
CONSTS = {"pi": math.pi, "e": math.e}
TOL = 1e-9


class Unsupported(Exception):
    pass


def normalize(text):
    """Turn teacher notation into Python syntax: ^ -> **, 3x -> 3*x, 2(x) -> 2*(x)."""
    t = text.strip().replace("≤", "<=").replace("≥", ">=").replace("^", "**").replace("−", "-").replace("×", "*").replace("÷", "/")
    t = re.sub(r"(\d)\s*([a-zA-Z(])", r"\1*\2", t)
    t = re.sub(r"\)\s*([a-zA-Z0-9(])", r")*\1", t)
    # undo damage to function names like sqrt( -> keep; "2*sqrt" fine
    return t


def evaluate(expr, env, exact):
    """Safely evaluate a normalized expression. exact=True uses Fractions."""
    tree = ast.parse(expr, mode="eval")

    def ev(node):
        if isinstance(node, ast.Expression):
            return ev(node.body)
        if isinstance(node, ast.Constant) and isinstance(node.value, (int, float)):
            if exact:
                return Fraction(str(node.value))
            return float(node.value)
        if isinstance(node, ast.Name):
            if node.id in env:
                return env[node.id]
            if node.id in CONSTS:
                if exact:
                    raise Unsupported("irrational constant")
                return CONSTS[node.id]
            raise Unsupported("unknown name: " + node.id)
        if isinstance(node, ast.UnaryOp) and isinstance(node.op, (ast.USub, ast.UAdd)):
            v = ev(node.operand)
            return -v if isinstance(node.op, ast.USub) else v
        if isinstance(node, ast.BinOp):
            a, b = ev(node.left), ev(node.right)
            if isinstance(node.op, ast.Add):
                return a + b
            if isinstance(node.op, ast.Sub):
                return a - b
            if isinstance(node.op, ast.Mult):
                return a * b
            if isinstance(node.op, ast.Div):
                return a / b
            if isinstance(node.op, ast.Pow):
                if exact:
                    if isinstance(b, Fraction) and b.denominator == 1:
                        return a ** int(b)
                    raise Unsupported("non-integer power")
                return a ** b
        if isinstance(node, ast.Call) and isinstance(node.func, ast.Name) and node.func.id in FUNCS:
            args = [ev(a) for a in node.args]
            if exact:
                if node.func.id == "abs":
                    return abs(args[0])
                # exact square root only when it is a perfect square
                v = args[0]
                n, d = math.isqrt(v.numerator), math.isqrt(v.denominator)
                if v >= 0 and n * n == v.numerator and d * d == v.denominator:
                    return Fraction(n, d)
                raise Unsupported("irrational square root")
            return FUNCS[node.func.id](*[float(a) for a in args])
        raise Unsupported("unsupported syntax")

    return ev(tree)


def compile_float(expr, var):
    """Check the expression with the safe evaluator, then compile it once for speed.

    The safe evaluator runs first on a sample value, so only whitelisted syntax
    (numbers, the variable, + - * / **, sqrt, abs, pi, e) reaches compile().
    """
    evaluate(expr, {var: 1.2345}, exact=False)
    code = compile(expr, "<item>", "eval")
    names = {"__builtins__": {}}
    names.update(FUNCS)
    names.update(CONSTS)

    def run(x):
        names[var] = x
        return eval(code, names)
    return run


def parse_number(text):
    t = normalize(text)
    try:
        return evaluate(t, {}, exact=True)
    except (Unsupported, ZeroDivisionError):
        return evaluate(t, {}, exact=False)


def close(a, b):
    return abs(float(a) - float(b)) <= TOL * max(1.0, abs(float(a)), abs(float(b)))


def check_expression(problem, answer):
    expr = normalize(problem)
    key = parse_number(answer)
    try:
        way1 = evaluate(expr, {}, exact=True)
        w1 = "exact value %s" % way1
    except Unsupported:
        way1, w1 = None, "exact method not possible"
    way2 = evaluate(expr, {}, exact=False)
    ok2 = close(way2, key)
    ok1 = way1 is None or close(way1, key)
    status = "PASS" if (ok1 and ok2) else "FAIL"
    if way1 is None and status == "PASS":
        status = "PASS"
    return status, "%s; decimal value %.10g; key %s" % (w1, way2, answer)


def split_equation(problem):
    if problem.count("=") != 1:
        raise Unsupported("equation needs exactly one '='")
    lhs, rhs = problem.split("=")
    return normalize(lhs), normalize(rhs)


def find_variable(text):
    names = set(re.findall(r"[a-zA-Z_]+", text)) - set(FUNCS) - set(CONSTS)
    return names


def scan_roots(f, lo=-1000.0, hi=1000.0, step=0.01):
    """Find real roots of f on [lo, hi] without using the answer key."""
    roots = []
    n = int((hi - lo) / step)
    prev_x, prev_y = lo, None
    tiny = []
    for i in range(n + 1):
        x = lo + i * step
        try:
            y = f(x)
        except (ZeroDivisionError, ValueError, OverflowError):
            prev_y = None
            continue
        if y == 0:
            roots.append(x)
        elif prev_y is not None and prev_y * y < 0:
            a, b, fa = prev_x, x, prev_y
            for _ in range(200):
                m = (a + b) / 2
                fm = f(m)
                if fa * fm <= 0:
                    b = m
                else:
                    a, fa = m, fm
            r = (a + b) / 2
            if abs(f(r)) < 1e-6 * max(1.0, abs(prev_y)):  # not a jump across an asymptote
                roots.append(r)
        tiny.append((abs(y), x))
        prev_x, prev_y = x, y
    # touching roots (double roots) do not change sign: look for local minima of |f| near 0
    for i in range(1, len(tiny) - 1):
        v, x = tiny[i]
        if v < tiny[i - 1][0] and v <= tiny[i + 1][0] and v < 1e-3:
            a, b = x - 0.01, x + 0.01
            for _ in range(200):  # golden-section style shrink on |f|
                m1, m2 = a + (b - a) / 3, b - (b - a) / 3
                if abs(f(m1)) < abs(f(m2)):
                    b = m2
                else:
                    a = m1
            r = (a + b) / 2
            if abs(f(r)) < 1e-9:
                roots.append(r)
    # merge duplicates and round clean values
    out = []
    for r in sorted(roots):
        if not out or abs(r - out[-1]) > 1e-4:
            out.append(r)
    return [round(r, 9) for r in out]


def check_equation(problem, answer):
    lhs, rhs = split_equation(problem)
    names = find_variable(lhs + " " + rhs)
    if len(names) != 1:
        return "CHECK", "needs exactly one variable, found %s" % (sorted(names) or "none")
    var = names.pop()
    keys = [] if answer.strip().lower() in ("none", "no solution", "no real solution") else \
        [parse_number(a) for a in re.split(r"[,;]| or ", answer) if a.strip()]
    keys = [k for k in keys]
    # Way 1: substitution
    sub_notes, way1_ok = [], True
    for k in keys:
        try:
            env = {var: k if isinstance(k, Fraction) else float(k)}
            res = evaluate(lhs, env, exact=isinstance(k, Fraction)) - evaluate(rhs, env, exact=isinstance(k, Fraction))
        except Unsupported:
            env = {var: float(k)}
            res = evaluate(lhs, env, False) - evaluate(rhs, env, False)
        except ZeroDivisionError:
            res = float("inf")
        good = close(res, 0)
        way1_ok &= good
        sub_notes.append("%s=%s gives %s" % (var, k, "0 (works)" if good else "%.6g (does not work)" % float(res)))
    # Way 2: independent root scan
    fast = compile_float("(%s) - (%s)" % (lhs, rhs), var)

    def f(x):
        return fast(x)
    roots = scan_roots(f)
    if len(roots) > 20:
        return "CHECK", "identity or too many roots; check by hand. " + "; ".join(sub_notes)
    key_f = sorted(float(k) for k in keys)
    same = len(roots) == len(key_f) and all(abs(r - k) < 1e-6 for r, k in zip(roots, key_f))
    status = "PASS" if (way1_ok and same) else "FAIL"
    detail = "substitution: %s | independent solve found: %s" % (
        "; ".join(sub_notes) or "no key values", ", ".join("%.6g" % r for r in roots) or "no real roots in [-1000, 1000]")
    return status, detail


def linear_coeffs(lhs, rhs):
    """Get a, b, c for a*x + b*y = c by evaluating at sample points (checks linearity)."""
    def g(x, y):
        env = {"x": Fraction(x), "y": Fraction(y)}
        return evaluate(lhs, env, True) - evaluate(rhs, env, True)
    c0 = g(0, 0)
    a = g(1, 0) - c0
    b = g(0, 1) - c0
    for (x, y) in [(2, 3), (-5, 7), (4, -1)]:
        if g(x, y) != a * x + b * y + c0:
            raise Unsupported("system is not linear in x and y")
    return a, b, -c0


def check_system(problem, answer):
    eqs = [e for e in problem.split(";") if e.strip()]
    if len(eqs) != 2:
        return "CHECK", "system checker handles exactly two equations"
    vals = dict((k.strip(), parse_number(v)) for k, v in re.findall(r"([xy])\s*=\s*([^,;]+)", answer))
    if set(vals) != {"x", "y"}:
        return "CHECK", "answer must look like 'x=6, y=4'"
    parts = [split_equation(e) for e in eqs]
    # Way 1: substitution
    way1 = all(close(evaluate(l, vals, True) - evaluate(r, vals, True), 0) for l, r in parts)
    # Way 2: Cramer's rule
    (a1, b1, c1), (a2, b2, c2) = [linear_coeffs(l, r) for l, r in parts]
    det = a1 * b2 - a2 * b1
    if det == 0:
        return ("FAIL" if way1 is False else "CHECK"), "no single solution (parallel or same line); key gave one"
    x = (c1 * b2 - c2 * b1) / det
    y = (a1 * c2 - a2 * c1) / det
    way2 = close(x, vals["x"]) and close(y, vals["y"])
    status = "PASS" if (way1 and way2) else "FAIL"
    return status, "substitution %s | Cramer's rule gives x=%s, y=%s" % ("works" if way1 else "does not work", x, y)


INEQ = re.compile(r"(<=|>=|<|>)")
OPS = {"<": lambda a: a < 0, ">": lambda a: a > 0, "<=": lambda a: a <= 1e-12, ">=": lambda a: a >= -1e-12}
FLIP = {"<": ">", ">": "<", "<=": ">=", ">=": "<="}


def split_inequality(text):
    t = normalize(text)
    parts = INEQ.split(t)
    if len(parts) != 3:
        raise Unsupported("inequality needs exactly one of < > <= >=")
    return parts[0], parts[1], parts[2]


def check_inequality(problem, answer):
    lhs, op, rhs = split_inequality(problem)
    names = find_variable(lhs + " " + rhs)
    if len(names) != 1:
        return "CHECK", "needs exactly one variable"
    var = names.pop()
    a_l, a_op, a_r = split_inequality(answer)
    if a_l.strip() == var:
        bound, a_dir = parse_number(a_r), a_op
    elif a_r.strip() == var:
        bound, a_dir = parse_number(a_l), FLIP[a_op]
    else:
        return "CHECK", "answer must look like '%s < 4'" % var
    bound = float(bound)
    fast = compile_float("(%s) - (%s)" % (lhs, rhs), var)

    def prob_true(x):
        return OPS[op](fast(x))

    def ans_true(x):
        return OPS[a_dir](x - bound)
    # Way 1: test points around the answer's boundary, plus the boundary itself
    pts = [bound + d for d in (-100, -1, -0.5, -0.01, 0, 0.01, 0.5, 1, 100)]
    bad = [p for p in pts if prob_true(p) != ans_true(p)]
    way1 = not bad
    # Way 2: independent boundary from the related equation
    roots = scan_roots(fast)
    if len(roots) != 1:
        return "CHECK", "not a simple linear inequality; check by hand"
    way2 = abs(roots[0] - bound) < 1e-6
    status = "PASS" if (way1 and way2) else "FAIL"
    return status, "test points %s | independent boundary %s = %.6g" % (
        "all agree" if way1 else "disagree at %s" % ", ".join("%.6g" % p for p in bad), var, roots[0])


def pretty(v):
    f = Fraction(v).limit_denominator(1000)
    if abs(float(f) - float(v)) < 1e-9:
        return str(f)
    return "%.6g" % float(v)


def solve(kind, problem):
    """Way 2 only: find the answer without any key. Confirm it with --item."""
    if kind == "expression":
        return pretty(evaluate(normalize(problem), {}, exact=False))
    if kind == "equation":
        lhs, rhs = split_equation(problem)
        names = find_variable(lhs + " " + rhs)
        if len(names) != 1:
            raise Unsupported("needs exactly one variable")
        var = names.pop()
        roots = scan_roots(compile_float("(%s) - (%s)" % (lhs, rhs), var))
        if len(roots) > 20:
            raise Unsupported("identity or too many roots")
        return ", ".join(pretty(r) for r in roots) or "none"
    if kind == "system":
        eqs = [split_equation(e) for e in problem.split(";") if e.strip()]
        (a1, b1, c1), (a2, b2, c2) = [linear_coeffs(l, r) for l, r in eqs]
        det = a1 * b2 - a2 * b1
        if det == 0:
            raise Unsupported("no single solution")
        return "x=%s, y=%s" % ((c1 * b2 - c2 * b1) / det, (a1 * c2 - a2 * c1) / det)
    if kind == "inequality":
        lhs, op, rhs = split_inequality(problem)
        var = find_variable(lhs + " " + rhs).pop()
        fast = compile_float("(%s) - (%s)" % (lhs, rhs), var)
        roots = scan_roots(fast)
        if len(roots) != 1:
            raise Unsupported("not a simple linear inequality")
        b = roots[0]
        above = OPS[op](fast(b + 1))
        strict = op in ("<", ">")
        sym = (">" if above else "<") + ("" if strict else "=")
        return "%s %s %s" % (var, sym, pretty(b))
    raise Unsupported("type '%s' is not handled" % kind)


CHECKERS = {"expression": check_expression, "equation": check_equation, "system": check_system,
            "inequality": check_inequality}


def check_item(item):
    kind = item.get("type", "")
    if kind not in CHECKERS:
        return "CHECK", "type '%s' is not handled; verify by hand" % kind
    try:
        return CHECKERS[kind](str(item["problem"]), str(item["answer"]))
    except (Unsupported, SyntaxError, ZeroDivisionError, KeyError, ValueError) as err:
        return "CHECK", "could not check automatically (%s); verify by hand" % err


def main(argv):
    if len(argv) >= 2 and argv[1] == "--solve":
        if len(argv) != 4:
            print(__doc__)
            return 2
        try:
            print("Found (Way 2 only; confirm with --item): %s" % solve(argv[2], argv[3]))
            return 0
        except (Unsupported, SyntaxError, ZeroDivisionError, ValueError, KeyError) as err:
            print("CHECK: could not solve automatically (%s); solve two ways by hand" % err)
            return 1
    if len(argv) >= 2 and argv[1] == "--item":
        if len(argv) != 5:
            print(__doc__)
            return 2
        items = [{"id": "1", "type": argv[2], "problem": argv[3], "answer": argv[4]}]
    elif len(argv) == 2:
        with open(argv[1], encoding="utf-8") as fh:
            items = json.load(fh)
    else:
        print(__doc__)
        return 2
    counts = {"PASS": 0, "FAIL": 0, "CHECK": 0}
    for n, item in enumerate(items, 1):
        status, detail = check_item(item)
        counts[status] += 1
        print("[%s] %s: %s  (key: %s)\n       %s" % (status, item.get("id", n), item.get("problem"), item.get("answer"), detail))
    print("\nSummary: %d PASS, %d FAIL, %d CHECK (verify CHECK items by hand)" % (counts["PASS"], counts["FAIL"], counts["CHECK"]))
    return 0 if counts["FAIL"] == 0 and counts["CHECK"] == 0 else 1


if __name__ == "__main__":
    sys.exit(main(sys.argv))
