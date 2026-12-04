data = open("day03.txt").read().strip()

# data = """#######
# #######
# #######
# #######
# #######
# #######
# #######"""

data = [i for i in data.split("\n")]

# ----------------------------------------------------------------------------------------------------------------------
# Part 1
l = len(data)

trees = [{x for x, c in enumerate(line) if c == "#"} for line in data]

res = 0
for y, row in enumerate(trees):
    rowsorted = sorted(row)
    for i, xa in enumerate(rowsorted):
        # check rightwards
        for xb in rowsorted[i + 1 :]:
            diff = xb - xa
            # check squares
            if y + diff < l and {xa, xb} <= trees[y + diff]:
                res += 1

print("Part one: ")
print(res)
# ----------------------------------------------------------------------------------------------------------------------
# Part 2

trees = {(x, y) for x in range(l) for y in range(l) if data[x][y] == "#"}
res = 0

for xa, ya in trees:
    for xb, yb in trees:
        if (xa, ya) == (xb, yb):
            continue
        # only check right and down
        if xb >= xa and yb > ya:
            xdiff, ydiff = xb - xa, yb - ya
            xc, yc = (xb - ydiff, yb + xdiff)
            xd, yd = (xc - xdiff, yc - ydiff)
            #
            if (xc, yc) in trees and (xd, yd) in trees:
                res += 1

print("Part two: ")
print(res)
