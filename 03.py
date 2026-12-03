import fileinput
import dataclasses as dc

grid = list(map(str.strip, fileinput.input()))
n, m = len(grid), len(grid[0])


points = set()
for i in range(n):
    for j in range(m):
        if grid[i][j] == "#":
            points.add((i, j))

c1 = 0
c2 = 0


def ddist(p1, p2):
    return abs(p1[0] - p2[0]) + abs(p1[1] - p2[1])


for p1 in points:
    for p2 in points:
        if p1 == p2:
            continue

        dist = ddist(p1, p2)
        perp = (-(p2[1] - p1[1]), p2[0] - p1[0])

        p3 = (p1[0] + perp[0], p1[1] + perp[1])
        p4 = (p2[0] + perp[0], p2[1] + perp[1])

        if p3 in points and p4 in points:
            if p1[0] == p2[0] or p1[1] == p2[1]:
                c1 += 1
            c2 += 1

print(int(c1 / 4))
print(int(c2 / 4))
