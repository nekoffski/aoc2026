import fileinput
import functools as fp
from collections import Counter

c = Counter(map(str.strip, fileinput.input()))

o1 = fp.reduce(lambda x, y: x * y, [int(v) for v, _ in c.most_common(3)])
o2 = fp.reduce(lambda x, y: x * y, [int(v) for v, _ in c.most_common()[-3:]])

print(o1)
print(o2)
