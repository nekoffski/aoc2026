import fileinput
import functools as fp

data = "".join(fileinput.input())


def barcode(line):
    mp = 0
    for l in range(1, len(line) + 1):
        pattern = line[0:l]
        good = True

        for i in range(l, len(line)):
            if line[i] == "?":
                continue

            pidx = i % l
            if pattern[pidx] == "?":
                pattern = pattern[:pidx] + line[i] + pattern[pidx + 1 :]
            elif line[i] != pattern[pidx]:
                good = False
                break

        if good:
            mp = l
            break
    return mp


c1 = fp.reduce(lambda x, y: x + y, [barcode(line) for line in data.split("\n")])
c2 = barcode(data.replace("\n", ""))

print(c1, c2)
