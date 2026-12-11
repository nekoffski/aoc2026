import fileinput as fi

data = list(map(list, "".join(fi.input()).splitlines()))
n, m = len(data), len(data[0])

pipes = {
    "|": {"U", "D"},
    "-": {"L", "R"},
    "L": {"U", "R"},
    "J": {"U", "L"},
    "F": {"D", "R"},
    "7": {"D", "L"},
    "#": set(),
}

times = {"|": 2, "-": 3, "F": 5, "7": 7, "L": 11, "J": 13}
directions = {"U": "D", "D": "U", "L": "R", "R": "L"}


def process(i, j):
    c = set(pipes) - {"#"}

    for d, opp in directions.items():
        di, dj = i, j
        if d == "U":
            di -= 1
        elif d == "D":
            di += 1
        elif d == "L":
            dj -= 1
        elif d == "R":
            dj += 1

        if not (0 <= di < n and 0 <= dj < m):
            connected = False
        elif data[di][dj] == ".":
            continue
        else:
            connected = opp in pipes[data[di][dj]]

        c = {p for p in c if (d in pipes[p]) == connected}

    return c.pop() if len(c) == 1 else None


changed = True
while changed:
    changed = False

    for i in range(n):
        for j in range(m):
            if data[i][j] != ".":
                continue
            if (target := process(i, j)) is not None:
                data[i][j] = target
                changed = True


print("\n".join("".join(row) for row in data))


cost = 0

for i in range(n):
    for j in range(m):
        if data[i][j] in times:
            cost += times[data[i][j]] * (1 + i + j * 1000)


print(cost)
