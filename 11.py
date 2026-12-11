import fileinput as fi

lines = "".join(fi.input()).splitlines()


acc = 2026

for line in lines:
    expr = line[len("acc = ") :]
    if "if" in expr:
        expr = expr + " else acc"
    acc = int(eval(expr))

print(acc)
