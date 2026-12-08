import fileinput
from collections import deque
from itertools import product

inputs = []
m = 0

for line in "".join(fileinput.input()).splitlines():
    source, dest = line.split("-")
    dest = dest.split(",")
    inputs.append((source, dest))
    m = max(m, int(source))
    for d in dest:
        m = max(m, int(d))

graph = [[0 for x in range(m)] for y in range(m)]

for source, dest in inputs:
    for d in dest:
        graph[int(source) - 1][int(d) - 1] = 1
        graph[int(d) - 1][int(source) - 1] = 1

# -- 1
active = set(range(m))
while True:
    to_remove = {i for i in active if sum(graph[i][j] for j in active) < 4}

    if len(to_remove) == 1:
        break
    active -= to_remove


center = active.pop() + 1
print(center)


# -- 2
def bfs(graph, src, dst):
    queue = deque([(src, 0)])
    visited = {src}

    while queue:
        node, dist = queue.popleft()

        if node == dst:
            return dist

        for n, c in enumerate(graph[node]):
            if c and n not in visited:
                visited.add(n)
                queue.append((n, dist + 1))

    return -1


corners = [i for i in range(m) if sum(graph[i][j] for j in range(m)) == 2]
known = {0: (47, 30), 1: (29, 59), 2: (56, 35)}


# 0 -> (47, 30)
# 1 -> (29, 59)
# 2 -> (56, 35)


a = corners[0]
b = min(corners[1:], key=lambda c: bfs(graph, a, c))  # adjacent corner

width = bfs(graph, a, b)


def local_xy(node):
    da = bfs(graph, a, node)
    db = bfs(graph, b, node)
    x = (width + da - db) // 2
    return x, da - x


def rotate(point, swap, sx, sy):
    x, y = point[::-1] if swap else point
    return sx * x, sy * y


local = {node: local_xy(node) for node in known}

for swap, sx, sy in product((False, True), (1, -1), (1, -1)):
    oriented = {node: rotate(point, swap, sx, sy) for node, point in local.items()}
    shifts = {
        (x - oriented[node][0], y - oriented[node][1]) for node, (x, y) in known.items()
    }
    if len(shifts) == 1:
        dx, dy = shifts.pop()
        x, y = rotate(local_xy(2026 - 1), swap, sx, sy)
        print(x + dx, y + dy)
        break
