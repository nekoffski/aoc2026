import fileinput
import math
import copy

buttons = []
for button in "".join(fileinput.input()).split(" "):
    b = button[1:-1]
    if b[0] == "/":
        buttons.append(lambda x, b=b: math.floor(x / int(b[1:])))
    elif b[0] == "*":
        buttons.append(lambda x, b=b: x * int(b[1:]))
    elif len(b) == 1:
        buttons.append(lambda x, b=b: int(b) if x == 0 else int(str(x) + str(b)))
    elif b[1] == "-":
        buttons.append(lambda x, b=b: int(str(x).replace(b[0], b[3])))
    elif b == "oct":
        buttons.append(lambda x, b=b: 0 if x == 0 else int(oct(x)[2:]))
    elif b == "bksp":
        buttons.append(lambda x, b=b: 0 if x <= 9 else int(str(x)[:-1]))


n = len(buttons)
c = {9}
depth = 1

while True:
    old_set = list(c)

    for v in old_set:
        for i in range(n):
            if (ns := buttons[i](v)) <= 9999:
                c.add(ns)

    if len(old_set) == len(c):
        break

    if depth == 2:
        print(sum(c))
    depth += 1

print(sum(c))
