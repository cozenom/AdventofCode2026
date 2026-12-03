data = open("day02.txt").read().strip()

# data = "vvvvvv"
# data = "roygbv"
# ----------------------------------------------------------------------------------------------------------------------
# Part 1
road = "roygbv"
rlen = len(road) - 1
pos = 0
res = 0
for command in data:
    cpos = road.index(command)
    if cpos > rlen + 1 or cpos <= pos:
        res += rlen + 1 - (pos - cpos)
        pos = cpos % (rlen + 1)
    else:
        res += cpos - pos
        pos = cpos

print("Part one: ")
print(res)
# ----------------------------------------------------------------------------------------------------------------------
# Part 2

d = {i: data.count(i) for i in road}
order = "rvbgyo"
res = 1
for i in order:
    res += 6 * d[i] - 1
print("Part two: ")
print(res)
