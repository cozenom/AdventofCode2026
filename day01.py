data = open("day01.txt").read().strip()

# data = """57
# 57
# 55
# 57
# 76
# 78
# 57
# 45
# 43
# 78
# 43
# 76
# 43
# 78
# 57
# 45
# 57
# 76
# 43
# 43
# 76"""

data = [int(i) for i in data.split("\n")]

# ----------------------------------------------------------------------------------------------------------------------
# Part 1
datadict = sorted(
    {i: data.count(i) for i in set(data)}.items(),
    key=lambda item: item[1],
    reverse=True,
)
res = datadict[0][0] * datadict[1][0] * datadict[2][0]
print("Part one: ", str(res))
print()
# ----------------------------------------------------------------------------------------------------------------------
# Part 2
res = datadict[-1][0] * datadict[-2][0] * datadict[-3][0]
print("Part two: ", str(res))
print()
