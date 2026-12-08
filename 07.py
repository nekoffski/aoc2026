import numpy as np
import fileinput

equations = []


def add_equation(coeff, result=(0, 0)):
    equations.append((coeff, result))


for l in "".join(fileinput.input()).splitlines():
    lhs, rhs = l.split(" is ")
    if "at " in rhs:
        coeff = {lhs: 1}
        add_equation(coeff, list(map(int, rhs[3:].split(","))))
    elif "between" in rhs:
        a, b = list(rhs[8:].split(" and "))
        coeff = {lhs: 1, a: -0.5, b: -0.5}
        add_equation(coeff)
    else:
        coords, fr = rhs.replace("+", "").split(" from ")
        coeff = {
            lhs: 1,
            fr: -1,
        }
        add_equation(coeff, list(map(int, coords.split(","))))


variables = sorted({var for coefficients, _ in equations for var in coefficients})
indices = {var: i for i, var in enumerate(variables)}

A = np.zeros((len(equations), len(variables)))
B = np.zeros((len(equations), 2))

for i, (coefficients, result) in enumerate(equations):
    for var, coefficient in coefficients.items():
        A[i, indices[var]] = coefficient
    B[i] = result

X, residuals, rank, _ = np.linalg.lstsq(A, B, rcond=None)
solution = dict(zip(variables, X))


def parse_solution(key):
    return ",".join(map(lambda x: str(int(x)), solution.get(key, [0])))


print(parse_solution("SHOVEL"))
print(parse_solution("X"))
