import fileinput
from collections import Counter

seq = "roygbvroygbv"
d1 = 0
s = "r"

program = list(fileinput.input())[0]
c = Counter(program)

for l in program:
    ir = seq.index(s)
    il = seq[ir + 1 :].index(l) + ir
    d1 += il - ir + 1
    s = l

d2 = 0
for l in seq[:6]:
    d2 += c[l] * 6 - 1
d2 += 1

print(d1, d2)
