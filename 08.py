# 0 -> 5
# 1 -> 7
# 2 -> 10
# 3 -> 14
# 4 -> 19
# 5 -> 25
# 6 -> 32
# 7 -> 40
# 8 -> 49
# 9 -> 59

# a_0 = 5
# a_n = a_{n-1} + n + 1
# a_n = 5 + 2 + 3 + ... + (n + 1) =  5 + sum(k)_n + sum(1)_n = 5 + (n * (n + 3) // 2)
# x = 5 + (n * (n + 3) // 2)


import fileinput
import math

lines = "".join(fileinput.input()).splitlines()
seed, start, length = (
    lines[0][len("Seed: ") :],
    int(lines[1][len("Password start: ") :]),
    int(lines[2][len("Password length: ") :]),
)

bias = 100000000000000


def sequence(n):
    return 5 + (n * (n + 3) // 2)


def sequence_num(x):
    return (math.sqrt(8 * x - 31) - 3) / 2


print(sequence_num(59))
print(sequence_num(60))
print(sequence_num(61))
print(sequence_num(62))


print(sequence_num(bias + 60))
print(bias + 60 - sequence(int(sequence_num(bias + 60))))

# initial_seed = seed
# i = 1
# index = 0


# def generation():
#     global seed, index, i
#     seed = seed + (seed[index : index + i])[::-1]
#     index += 1
#     i += 1


# # pt 1

# while len(seed) < start + length:
#     generation()

# print(seed[start - 1 : start + length - 1])


# # pt 2

# while len(seed) < 10000000:
#     generation()

# m = {}
# patterns = {}

# for i in range(len(seed)):
#     c = seed[i]
#     if c in m:
#         m[c].append(i)
#     else:
#         m[c] = [i]

# for c, v in m.items():
#     xx = []
#     for i in range(len(v) - 1):
#         xx.append(v[i + 1] - v[i])
#     sequence = " -> ".join(str(x) for x in xx)
#     res = bool(re.fullmatch(r"(.+)\1+", sequence))
#     print(res)
